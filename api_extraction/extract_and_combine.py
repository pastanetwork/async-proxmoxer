#!/usr/bin/env python3
"""
Convert the documentation of the Proxmox VE API to OpenAPI.

Reads apidoc.js, the data behind https://pve.proxmox.com/pve-docs/api-viewer/, and
writes next to this script:

- proxmox_api_complete.json: OpenAPI 3.0 specification
- API_COVERAGE_ANALYSIS.md: which part of the API the helpers cover

and in proxmoxer, for the class PVE: pve.pyi and _pve_names.py.

Usage, from the root of the repository:
    python api_extraction/extract_and_combine.py                 # latest version
    python api_extraction/extract_and_combine.py apidoc.js 9.3.1  # local copy
"""

from __future__ import annotations

import json
import re
import sys
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any

DOCS_URL = "https://pve.proxmox.com/pve-docs/"
OUTPUT_DIR = Path(__file__).parent
SPEC_PATH = OUTPUT_DIR / "proxmox_api_complete.json"
REPORT_PATH = OUTPUT_DIR / "API_COVERAGE_ANALYSIS.md"

# Keywords that have the same meaning for Proxmox and OpenAPI
SCHEMA_KEYWORDS = (
    "title",
    "description",
    "format",
    "enum",
    "default",
    "minimum",
    "maximum",
    "minLength",
    "maxLength",
    "pattern",
)
SCHEMA_TYPES = ("array", "boolean", "integer", "number", "object", "string")

# (tag, description, pattern of the paths)
TAGS = [
    ("backup", "Backup and restore operations", r"/backup(-info)?(/|$)|/vzdump"),
    ("ceph-storage", "Ceph distributed storage", r"/ceph(/|$)"),
    ("certificates", "SSL/TLS certificate management", r"/certificates(/|$)|/acme(/|$)"),
    ("containers", "LXC container operations", r"/lxc(/|$)"),
    ("disk-management", "Physical disk operations", r"/disks(/|$)"),
    ("firewall", "Firewall rules and security", r"/firewall(/|$)"),
    ("groups", "Group management", r"^/access/groups"),
    ("high-availability", "High availability management", r"/ha(/|$)"),
    ("networking", "Network interface management", r"^/nodes/{node}/network"),
    ("package-management", "APT package management", r"/apt(/|$)"),
    ("permissions", "ACL and permissions", r"^/access/(acl|permissions)"),
    ("qemu-agent", "QEMU Guest Agent operations", r"/agent(/|$)"),
    ("replication", "VM/CT replication", r"/replication(/|$)"),
    ("roles", "Role management", r"^/access/roles"),
    ("services", "System service control", r"/services(/|$)"),
    ("snapshots", "Snapshot management", r"/snapshot(/|$)"),
    ("software-defined-networking", "SDN configuration", r"/sdn(/|$)"),
    ("storage", "Storage configuration and content", r"/storage(/|$)"),
    ("users", "User management", r"^/access/users"),
    ("virtual-machines", "QEMU virtual machine operations", r"/qemu(/|$)"),
    ("vm-control", "VM power and status control", r"/(qemu|lxc)/{vmid}/status(/|$)"),
]
SECTIONS = {
    "access": "Authentication and access control",
    "cluster": "Cluster management and configuration",
    "nodes": "Node management and monitoring",
    "pools": "Resource pool management",
    "storage": "Storage configuration and content",
    "version": "API version",
}


def parse_apidoc(source: str) -> list[dict[str, Any]]:
    """
    Read the API tree from the content of apidoc.js.

    Args:
        source: Content of apidoc.js

    Returns:
        Top level nodes of the API
    """
    match = re.search(r"\b(?:const|var) (?:apiSchema|pveapi) = ", source)
    if not match:
        raise ValueError("No API schema in this file")
    return json.JSONDecoder().raw_decode(source, match.end())[0]


def merge_parameters(schema: dict[str, Any], method: str) -> dict[str, dict[str, Any]]:
    """
    Get all the parameters of an operation, whatever the way they are described.

    Some operations take different parameters depending on the value of one of them
    (the type of a storage for example). Their variants are merged: a parameter is then
    required if all the variants require it.

    Args:
        schema: "parameters" of the operation
        method: HTTP method

    Returns:
        Schema of each parameter, with "optional" set for the ones not required
    """
    parameters = {
        # A parameter limited to some types cannot be required for all of them
        name: {**value, "optional": 1} if "instance-types" in value else dict(value)
        for name, value in schema.get("properties", {}).items()
    }

    for part in schema.get("allOf", []):
        parameters.update(merge_parameters(part, method))

    variants = [merge_parameters(variant, method) for variant in schema.get("oneOf", [])]
    for variant in variants:
        for name, value in variant.items():
            known = parameters.setdefault(name, value)
            if any(name not in v or v[name].get("optional") for v in variants):
                known["optional"] = 1
            if "enum" in known and "enum" in value:
                known["enum"] = sorted({*known["enum"], *value["enum"]})

    if "type-property" in schema:
        name = schema["type-property"]
        type_schema = dict(schema.get("type-property-schema", {}))
        # Not said in the schema: Proxmox finds the type of an existing object by itself
        if method == "PUT" or "Automatically determined" in type_schema.get("description", ""):
            type_schema["optional"] = 1
        parameters[name] = type_schema

    return parameters


def convert_schema(schema: dict[str, Any]) -> dict[str, Any]:
    """
    Convert a schema of Proxmox to OpenAPI.

    Args:
        schema: Schema of a parameter or of an answer

    Returns:
        OpenAPI schema
    """
    if "oneOf" in schema and "type" not in schema and "properties" not in schema:
        schema = {**schema["oneOf"][0], **{k: v for k, v in schema.items() if k != "oneOf"}}

    result = {k: schema[k] for k in SCHEMA_KEYWORDS if schema.get(k) is not None}

    if isinstance(result.get("format"), dict):
        # Description of a string like "virtio,bridge=vmbr0", that OpenAPI has no word for
        del result["format"]
    if schema.get("type") in SCHEMA_TYPES:
        result["type"] = schema["type"]
    elif schema.get("type") == "null":
        result["nullable"] = True
    if isinstance(schema.get("items"), dict):
        result["items"] = convert_schema(schema["items"])
    elif result.get("type") == "array":
        result["items"] = {}

    if isinstance(schema.get("properties"), dict):
        properties = schema["properties"]
        result["properties"] = {k: convert_schema(v) for k, v in properties.items()}
        required = [k for k, v in properties.items() if not v.get("optional")]
        if required:
            result["required"] = required

    return result


def convert_operation(path: str, method: str, info: dict[str, Any]) -> dict[str, Any]:
    """
    Convert an operation of Proxmox to OpenAPI.

    Args:
        path: Path of the operation
        method: HTTP method
        info: Description of the operation by Proxmox

    Returns:
        OpenAPI operation
    """
    description = info.get("description", "")
    parameters = merge_parameters(info.get("parameters", {}), method)
    in_path = re.findall(r"{([^}]+)}", path)
    others = {k: v for k, v in parameters.items() if k not in in_path}

    operation: dict[str, Any] = {
        "tags": sorted(
            {path.split("/")[1], *(t for t, _, regex in TAGS if re.search(regex, path))}
        ),
        "summary": description.split(".")[0].split("\n")[0],
        "description": description,
        "operationId": f"{method.lower()}_{re.sub(r'[{}]', '', path).replace('/', '_')}",
        "parameters": [
            {
                "name": name,
                "in": "path",
                "required": True,
                "schema": convert_schema(parameters.get(name, {"type": "string"})),
            }
            for name in in_path
        ],
        "responses": {
            "200": {
                "description": "Successful response",
                "content": {
                    "application/json": {
                        "schema": {
                            "type": "object",
                            "properties": {"data": convert_schema(info.get("returns", {}))},
                        }
                    }
                },
            }
        },
    }

    if method in ("POST", "PUT"):
        if others:
            body = convert_schema({"type": "object", "properties": others})
            operation["requestBody"] = {
                "required": "required" in body,
                "content": {"application/x-www-form-urlencoded": {"schema": body}},
            }
    else:
        operation["parameters"] += [
            {
                "name": name,
                "in": "query",
                "required": not value.get("optional"),
                "schema": convert_schema(value),
            }
            for name, value in others.items()
        ]

    # Every operation needs a ticket or a token, except the ones open to the world
    if info.get("permissions", {}).get("user") == "world":
        operation["security"] = []

    return operation


def convert_api(tree: list[dict[str, Any]], version: str) -> dict[str, Any]:
    """
    Convert the API of Proxmox to an OpenAPI specification.

    Args:
        tree: Top level nodes of the API
        version: Version of Proxmox VE

    Returns:
        OpenAPI specification
    """
    paths: dict[str, dict[str, Any]] = {}

    def visit(node: dict[str, Any]) -> None:
        for method, info in node.get("info", {}).items():
            operation = convert_operation(node["path"], method, info)
            paths.setdefault(node["path"], {})[method.lower()] = operation
        for child in node.get("children", []):
            visit(child)

    for node in tree:
        visit(node)

    descriptions = {**{tag: text for tag, text, _ in TAGS}, **SECTIONS}
    operations = [(path, m, o) for path, methods in paths.items() for m, o in methods.items()]
    by_tag = Counter(tag for _, _, o in operations for tag in o["tags"])

    return {
        "openapi": "3.0.0",
        "info": {
            "title": "Proxmox VE API",
            "version": version,
            "description": "Proxmox Virtual Environment REST API, converted from apidoc.js",
            "contact": {"name": "Proxmox", "url": "https://www.proxmox.com"},
            "license": {
                "name": "AGPL-3.0",
                "url": "https://www.gnu.org/licenses/agpl-3.0.en.html",
            },
        },
        "servers": [
            {
                "url": "https://{host}:8006/api2/json",
                "variables": {"host": {"default": "localhost"}},
            }
        ],
        "security": [{"PVEAuth": []}],
        "tags": [{"name": t, "description": descriptions.get(t, t)} for t in sorted(by_tag)],
        "paths": paths,
        "components": {
            "securitySchemes": {
                "PVEAuth": {
                    "type": "apiKey",
                    "in": "header",
                    "name": "Authorization",
                    "description": "PVEAPIToken=user@realm!tokenid=secret",
                }
            }
        },
        "x-statistics": {
            "total_endpoints": len(operations),
            "total_paths": len(paths),
            "by_method": dict(Counter(m.upper() for _, m, _ in operations)),
            "by_section": dict(Counter(path.split("/")[1] for path, _, _ in operations)),
            "by_tag": dict(sorted(by_tag.items())),
        },
    }


def download(url: str) -> str:
    """
    Download a text file.

    Args:
        url: Address of the file

    Returns:
        Content of the file
    """
    with urllib.request.urlopen(url, timeout=60) as response:  # nosec B310
        return response.read().decode("utf-8")


def get_source(args: list[str]) -> tuple[str, str]:
    """
    Get the documentation to convert.

    Args:
        args: Arguments of the command line

    Returns:
        (content of apidoc.js, version of Proxmox VE)
    """
    if args:
        path, version = args
        return Path(path).read_text(encoding="utf-8"), version

    print(f"Downloading the documentation from {DOCS_URL}")
    found = re.search(r"^Version (\d[\d.]*)", download(DOCS_URL), re.MULTILINE)
    if not found:
        raise ValueError(f"No version found in {DOCS_URL}")
    return download(f"{DOCS_URL}api-viewer/apidoc.js"), found.group(1)


def main() -> None:
    """Convert the API, then write the types of proxmoxer.PVE and the coverage report."""
    source, version = get_source(sys.argv[1:])
    spec = convert_api(parse_apidoc(source), version)
    SPEC_PATH.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8", newline="\n")
    statistics = spec["x-statistics"]
    print(f"{SPEC_PATH.name}: Proxmox VE {version}, {statistics['total_endpoints']} operations")

    sys.path.insert(0, str(OUTPUT_DIR.parent))
    from api_extraction.create_stub import write_files

    write_files(spec)

    # After the files above: it imports proxmoxer, which needs them
    from api_extraction.conformity import create_report

    REPORT_PATH.write_text(create_report(spec), encoding="utf-8", newline="\n")
    print(f"{REPORT_PATH.name}: done")


if __name__ == "__main__":
    main()
