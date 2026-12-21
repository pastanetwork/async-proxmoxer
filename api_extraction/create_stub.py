"""
Create the types of `proxmoxer.PVE` from the specification of the Proxmox VE API.

Writes `proxmoxer/pve.pyi`, that editors and type checkers read, and
`proxmoxer/_pve_names.py`, the names that contain a dash and so cannot be written in Python.
Only the names, the types and the paths are used, not the descriptions.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

PACKAGE = Path(__file__).parent.parent / "proxmoxer"
STUB_PATH = PACKAGE / "pve.pyi"
NAMES_PATH = PACKAGE / "_pve_names.py"

VIEWER_URL = "https://pve.proxmox.com/pve-docs/api-viewer/index.html#"
METHODS = {"get": "get", "post": "post", "put": "put", "delete": "delete"}
ALIASES = {"post": "create", "put": "set"}
TYPES = {"boolean": "_Bool", "integer": "int", "number": "float", "string": "str"}

# The specification describes the field of the form, not what it takes to fill it
UPLOADED_FILES = {("/nodes/{node}/storage/{storage}/upload", "filename"): "_File"}

HEADER = """\
# Created by api_extraction/create_stub.py from the API of Proxmox VE {version}. Do not edit.
#
# The classes below, other than PVE, only exist for editors and type checkers: import them
# under `if TYPE_CHECKING:`.

import builtins
from typing import IO, Any, Literal, TypeAlias

from .core import ProxmoxAPI

_Bool: TypeAlias = bool | Literal[0, 1]
_File: TypeAlias = IO[bytes] | tuple[str, IO[bytes]]

"""


def get_parameters(operation: dict[str, Any]) -> tuple[dict[str, Any], set[str]]:
    """
    Get the parameters of an operation, without the ones of its path.

    Args:
        operation: OpenAPI operation

    Returns:
        (schema of each parameter, names of the required ones)
    """
    query = [p for p in operation["parameters"] if p["in"] == "query"]
    content = operation.get("requestBody", {}).get("content", {})
    body = content.get("application/x-www-form-urlencoded", {}).get("schema", {})
    return (
        {**{p["name"]: p["schema"] for p in query}, **body.get("properties", {})},
        {p["name"] for p in query if p["required"]} | set(body.get("required", [])),
    )


def create_names(paths: dict[str, Any]) -> tuple[dict[str, str], dict[str, str]]:
    """
    List the names that Python cannot write, with the one to use instead.

    Args:
        paths: Paths of the specification

    Returns:
        (segments of the paths, parameters): Python name to name in the API
    """
    segments = {s for path in paths for s in path.strip("/").split("/") if s[0] != "{"}
    parameters = {
        name
        for operations in paths.values()
        for operation in operations.values()
        for name in get_parameters(operation)[0]
    }

    def rename(names: set[str]) -> dict[str, str]:
        renamed = {to_identifier(name): name for name in sorted(names)}
        # A few parameters have both spellings, depending on the operation: they are kept
        return {k: v for k, v in renamed.items() if k != v and k not in names and "[" not in v}

    return rename(segments), rename(parameters)


def to_identifier(name: str) -> str:
    """Convert a name of the API to a Python name."""
    name = name.replace("-", "_")
    return f"{name}_" if name == "in" else name


def to_class_name(path: str) -> str:
    """Create the name of the class of a path, such as NodesNodeQemuVmid."""
    return "".join(word[0].upper() + word[1:] for word in re.findall(r"[A-Za-z0-9]+", path))


def create_type(schema: dict[str, Any]) -> str:
    """Write the type of a parameter."""
    if "enum" in schema and all(isinstance(value, (str, int)) for value in schema["enum"]):
        return f"Literal[{', '.join(quote(value) for value in schema['enum'])}]"
    if schema.get("type") == "array":
        return f"list[{create_type(schema.get('items', {}))}]"
    if schema.get("type") == "string" and str(schema.get("format", "")).endswith("vmid-list"):
        return "str | int"
    return TYPES.get(schema.get("type", ""), "Any")


def create_answer_type(schema: dict[str, Any]) -> str:
    """
    Write the type of an answer.

    The fields are not listed: Proxmox forgets some of them in its documentation, and using
    them would then be an error.
    """
    if schema.get("nullable"):
        return "None"
    if schema.get("type") == "array":
        items = schema.get("items", {}).get("type")
        return f"list[{ {'object': 'dict[str, Any]', 'string': 'str'}.get(items, 'Any') }]"
    # Booleans are 0 or 1 in the answers
    return {
        "boolean": "int",
        "integer": "int",
        "number": "float",
        "object": "dict[str, Any]",
        "string": "str",
    }.get(schema.get("type", ""), "Any")


def quote(value: str | int) -> str:
    """Write a literal value, with double quotes."""
    return json.dumps(value, ensure_ascii=False)


def create_method(
    path: str, method: str, operation: dict[str, Any], names: dict[str, str]
) -> list[str]:
    """
    Write a method of a class.

    Args:
        path: Path of the operation
        method: HTTP method
        operation: OpenAPI operation
        names: Python name of the parameters, for the ones that differ

    Returns:
        Lines of code
    """
    parameters, required = get_parameters(operation)
    renamed = {v: k for k, v in names.items()}
    arguments, others = [], []

    for name in sorted(parameters, key=lambda name: name not in required):
        python_name = renamed.get(name, name)
        if not python_name.isidentifier():
            others.append(name)
            continue
        hint = UPLOADED_FILES.get((path, name)) or create_type(parameters[name])
        optional = "" if name in required else " | None = ..."
        arguments.append(f"        {python_name}: {hint}{optional},")

    answer = operation["responses"]["200"]["content"]["application/json"]["schema"]
    returns = create_answer_type(answer["properties"]["data"])
    if others:
        arguments.append(f"        **kwargs: Any,  # {', '.join(sorted(others))}")
    if not arguments:
        lines = [f"    async def {method}(self) -> {returns}: ..."]
    else:
        star = [] if arguments[0].lstrip().startswith("**") else ["        *,"]
        lines = [
            f"    async def {method}(",
            "        self,",
            *star,
            *arguments,
            f"    ) -> {returns}: ...",
        ]
    return [*lines, f"    {ALIASES[method]} = {method}"] if method in ALIASES else lines


def create_stub(spec: dict[str, Any]) -> str:
    """
    Write the stub of the module.

    Args:
        spec: OpenAPI specification

    Returns:
        Content of pve.pyi
    """
    paths = spec["paths"]
    segments, parameters = create_names(paths)
    python_segments = {v: k for k, v in segments.items()}

    # Some paths have no operation, but others under them
    children: dict[str, set[str]] = {"": set()}
    for path in paths:
        parent = ""
        for segment in path.strip("/").split("/"):
            children[parent].add(segment)
            parent = f"{parent}/{segment}"
            children.setdefault(parent, set())

    names = {path: to_class_name(path) or "PVE" for path in children}
    if len(set(names.values())) != len(names):
        raise ValueError("Two paths have the same class name")

    def create_class(path: str) -> list[str]:
        lines, methods = [], []
        for segment in sorted(children[path]):
            child = names[f"{path}/{segment}"]
            if segment[0] == "{":
                lines.append(
                    f"    def __call__(self, {to_identifier(segment[1:-1])}: str | int) -> {child}: ..."
                )
            else:
                lines.append(f"    {python_segments.get(segment, segment)}: {child}")
        for method in METHODS:
            if method in paths.get(path, {}):
                methods += create_method(path, method, paths[path][method], parameters)
        if "list" in children[path]:
            # The attribute hides the type of the same name
            methods = [re.sub(r"\blist\[", "builtins.list[", line) for line in methods]
        return lines + methods

    blocks = [["class PVE(ProxmoxAPI):", *create_class("")]]
    for path in sorted(set(children) - {""}):
        docstring = f'    """[{path}]({VIEWER_URL}{path})"""'
        blocks.append([f"class {names[path]}:", docstring, "", *create_class(path)])

    header = HEADER.format(version=spec["info"]["version"])
    return header + "\n\n".join("\n".join(block) for block in blocks) + "\n"


def create_names_module(spec: dict[str, Any]) -> str:
    """
    Write the module with the names that contain a dash.

    Args:
        spec: OpenAPI specification

    Returns:
        Content of _pve_names.py
    """

    def write(name: str, values: dict[str, str]) -> str:
        items = "".join(f"    {quote(k)}: {quote(v)},\n" for k, v in sorted(values.items()))
        return f"{name} = {{\n{items}}}\n"

    segments, parameters = create_names(spec["paths"])
    return (
        '"""Names of the Proxmox VE API that Python cannot write.\n\n'
        f"Created by api_extraction/create_stub.py from the API of Proxmox VE "
        f'{spec["info"]["version"]}. Do not edit.\n"""\n\n'
        f"{write('SEGMENTS', segments)}\n{write('PARAMETERS', parameters)}"
    )


def write_files(spec: dict[str, Any]) -> None:
    """
    Write the stub and the names.

    Args:
        spec: OpenAPI specification
    """
    for path, content in (
        (STUB_PATH, create_stub(spec)),
        (NAMES_PATH, create_names_module(spec)),
    ):
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"{path.name}: done")
