"""
Compare the helpers with the specification of the Proxmox VE API.

Calls every method of every helper, without any network, records the requests that they
would send and checks each one against the specification. Used by the tests, to find the
requests that Proxmox would refuse, and to write the coverage report.
"""

from __future__ import annotations

import asyncio
import contextlib
import dataclasses
import enum
import importlib
import inspect
import io
import json
import pkgutil
import re
import typing
from collections import Counter, defaultdict
from collections.abc import Callable
from pathlib import Path
from typing import Any, NamedTuple

import proxmoxer.helpers
from proxmoxer.core import ProxmoxResource
from proxmoxer.serializers import get_serializer

SPEC_PATH = Path(__file__).parent / "proxmox_api_complete.json"
UPID = "UPID:n1:00001234:00005678:65A1B2C3:qmstart:100:root@pam:"

# Values given to the parameters of the helpers, the others being made from their type
ARGUMENTS: dict[str, Any] = {
    "cidr": "10.0.0.0/24",
    "newid": 101,
    "node": "n1",
    "pid": 5,
    "storage": "local",
    "upid": UPID,
    "upids": [UPID],
    "userid": "user@pve",
    "vmid": 100,
    "volid": "local:iso/x.iso",
    "volume": "local:iso/x.iso",
}

# Answers given to the helpers: some send other requests that depend on them
ANSWERS = [
    [],
    {},
    {"status": "stopped", "exitstatus": "OK"},
    UPID,
    [{"vmid": 100, "type": "qemu", "node": "n1", "name": "x", "id": "x", "storage": "local"}],
]


# Fields that Proxmox returns, but forgets in its documentation
UNDOCUMENTED: dict[str, dict[str, Any]] = {
    "/access/domains/{realm}": {"type": "pam"},
    "/cluster/firewall/aliases/{name}": {"name": "xname", "cidr": "10.0.0.1"},
    "/cluster/ha/groups": {"nodes": "n1"},
    "/cluster/ha/groups/{group}": {"group": "xgroup", "nodes": "n1"},
    "/cluster/sdn/dns": {"url": "https://dns"},
    "/cluster/sdn/dns/{dns}": {"dns": "xdns", "type": "powerdns", "url": "https://dns"},
    "/cluster/sdn/ipams/{ipam}": {"ipam": "xipam", "type": "pve"},
    "/cluster/sdn/vnets": {"zone": "xzone"},
    "/cluster/sdn/vnets/{vnet}": {"zone": "xzone"},
    "/nodes/{node}/lxc/{vmid}/firewall/aliases/{name}": {"name": "xname", "cidr": "10.0.0.1"},
    "/nodes/{node}/qemu/{vmid}/agent/get-osinfo": {"result": {"id": "debian"}},
    "/nodes/{node}/qemu/{vmid}/agent/info": {"result": {"version": "8.2.2"}},
    "/nodes/{node}/qemu/{vmid}/firewall/aliases/{name}": {"name": "xname", "cidr": "10.0.0.1"},
    "/storage": {"type": "dir"},
    "/storage/{storage}": {"type": "dir"},
}


class Operation(NamedTuple):
    """Operation of the API."""

    method: str
    path: str
    parameters: dict[str, dict[str, Any]]
    required: set[str]
    answer: dict[str, Any]


class Call(NamedTuple):
    """Request sent by a helper."""

    helper: str
    method: str
    path: str
    parameters: dict[str, Any]
    all_arguments: bool
    """Whether the helper was given all its arguments, or only the required ones"""


class Schema:
    """Operations of the API, found from the path of a request."""

    def __init__(self, spec: dict[str, Any]) -> None:
        """
        Read the operations of a specification.

        Args:
            spec: OpenAPI specification
        """
        self.operations: list[Operation] = []
        for path, methods in spec["paths"].items():
            for method, info in methods.items():
                body = (
                    info.get("requestBody", {})
                    .get("content", {})
                    .get("application/x-www-form-urlencoded", {})
                    .get("schema", {})
                )
                query = [p for p in info["parameters"] if p["in"] == "query"]
                self.operations.append(
                    Operation(
                        method.upper(),
                        path,
                        {**{p["name"]: p["schema"] for p in query}, **body.get("properties", {})},
                        {*body.get("required", []), *(p["name"] for p in query if p["required"])},
                        info["responses"]["200"]["content"]["application/json"]["schema"][
                            "properties"
                        ]["data"],
                    )
                )

    @classmethod
    def load(cls) -> Schema:
        """Read the specification of the repository."""
        return cls(json.loads(SPEC_PATH.read_text(encoding="utf-8")))

    def find(self, method: str, path: str) -> Operation | None:
        """
        Find the operation that a request is for.

        Args:
            method: HTTP method
            path: Path of the request

        Returns:
            Operation, or None if the API has none
        """
        segments = path.strip("/").split("/")
        found = []

        for operation in self.operations:
            template = operation.path.strip("/").split("/")
            given = segments
            if template[-1] in ("{volume}", "{cidr}"):
                # Proxmox reads the rest of the path, slashes included
                given = [*segments[: len(template) - 1], "/".join(segments[len(template) - 1 :])]
            if operation.method != method or len(template) != len(given) or not given[-1]:
                continue
            if all(t in (g, "{" + t[1:-1] + "}") for t, g in zip(template, given, strict=True)):
                # A fixed segment is preferred to a variable one
                found.append((sum(t == g for t, g in zip(template, given, strict=True)), operation))

        return max(found, key=lambda f: f[0])[1] if found else None


class Recording(NamedTuple):
    """What happened when the helpers were called."""

    calls: list[Call]
    crashes: dict[str, set[str]]
    """Errors of each helper on an answer that follows the specification"""


class _RecordingSession:
    """Session that records the requests and answers without any network."""

    status_code = 200
    reason = "OK"

    def __init__(self, get_answer: Callable[[str, str], Any]) -> None:
        self.requests: list[tuple[str, str, dict[str, Any]]] = []
        self.get_answer = get_answer
        self.text = ""

    async def request(
        self, method: str, url: str, *, params: Any = None, data: Any = None
    ) -> _RecordingSession:
        if len(self.requests) >= 6:
            await asyncio.sleep(60)  # the helper waits for another answer
        self.requests.append((method, url, {**(params or {}), **(data or {})}))
        self.text = json.dumps({"data": self.get_answer(method, url)})
        return self

    @property
    def content(self) -> bytes:
        return self.text.encode()


def create_answer(schema: dict[str, Any], *, all_fields: bool, name: str = "") -> Any:
    """
    Create an answer of the API.

    Args:
        schema: Schema of the answer
        all_fields: Whether to fill the optional fields too
        name: Name of the field

    Returns:
        Decoded JSON
    """
    if "enum" in schema:
        return schema["enum"][0]
    if "properties" in schema:
        return {
            key: create_answer(value, all_fields=all_fields, name=key)
            for key, value in schema["properties"].items()
            if all_fields or key in schema.get("required", [])
        }
    if schema.get("type") == "array":
        return [create_answer(schema["items"], all_fields=all_fields)]
    return {"boolean": 1, "integer": 7, "number": 0.5, "string": f"x{name}", "object": {}}.get(
        schema.get("type", "")
    )


def create_argument(name: str, hint: Any, choice: int) -> Any:
    """
    Create a value for a parameter of a helper.

    Args:
        name: Name of the parameter
        hint: Type of the parameter
        choice: Which of the possible values to use, when there are several

    Returns:
        Value of this type
    """
    origin, arguments = typing.get_origin(hint), typing.get_args(hint)
    is_class = isinstance(hint, type) and origin is None

    if is_class and issubclass(hint, enum.Enum):
        values = list(hint)
        return values[choice % len(values)]
    if name in ARGUMENTS and (origin is list) == isinstance(ARGUMENTS[name], list):
        return ARGUMENTS[name]
    if is_class and dataclasses.is_dataclass(hint):
        hints = typing.get_type_hints(hint)
        return typing.cast("type[Any]", hint)(
            **{
                f.name: create_argument(f.name, hints[f.name], choice)
                for f in dataclasses.fields(hint)
                if f.init
            }
        )
    if is_class and hint.__module__.startswith("proxmoxer"):
        return hint(**create_arguments(hint.__init__, choice, all_arguments=True))
    if origin is Callable:
        return lambda *args: None
    if origin is typing.Literal:
        return arguments[choice % len(arguments)]
    if origin in (list, tuple, set):
        return [create_argument(name, arguments[0], c) for c in (choice, choice + 1)]
    if origin is dict or hint is dict:
        return {}
    if arguments:
        types = [a for a in arguments if a is not type(None)]
        return create_argument(name, types[choice % len(types)], choice)
    return {bool: True, int: 7, float: 0.5, bytes: b"x"}.get(hint, f"x{name}")


def create_arguments(function: Any, choice: int, *, all_arguments: bool) -> dict[str, Any]:
    """
    Create the arguments of a method.

    Args:
        function: Method to call
        choice: Which of the possible values to use, when there are several
        all_arguments: Whether to give the optional ones too

    Returns:
        Value of each parameter
    """
    hints = typing.get_type_hints(function)
    return {
        name: create_argument(name, hints.get(name, str), choice)
        for name, parameter in inspect.signature(function).parameters.items()
        if name not in ("self", "proxmox")
        and parameter.kind not in (parameter.VAR_KEYWORD, parameter.VAR_POSITIONAL)
        and (all_arguments or parameter.default is parameter.empty)
    }


def get_helpers() -> list[tuple[str, type, str]]:
    """
    List the methods of the helpers.

    Returns:
        (full name, class, method name) of each one
    """
    helpers = []
    for info in pkgutil.iter_modules(proxmoxer.helpers.__path__):
        module = importlib.import_module(f"proxmoxer.helpers.{info.name}")
        for class_name, cls in inspect.getmembers(module, inspect.isclass):
            if (
                class_name.startswith("_")
                or cls.__module__ != module.__name__
                or "proxmox" not in inspect.signature(cls.__init__).parameters
            ):
                continue
            helpers += [
                (f"{info.name}.{class_name}.{name}", cls, name)
                for name, _ in inspect.getmembers(cls, inspect.iscoroutinefunction)
                if not name.startswith("_")
            ]
    return helpers


async def _record(schema: Schema, helper: tuple[str, type, str]) -> Recording:
    """Call a helper in several ways."""
    full_name, cls, name = helper
    calls: dict[str, Call] = {}
    crashes: set[str] = set()

    def answer_from_schema(all_fields: bool) -> Callable[[str, str], Any]:
        def get_answer(method: str, path: str) -> Any:
            operation = schema.find(method, path)
            if operation is None:
                return None
            answer = create_answer(operation.answer, all_fields=all_fields)
            more = UNDOCUMENTED.get(operation.path, {}) if method == "GET" else {}
            if isinstance(answer, list):
                return [{**item, **more} if isinstance(item, dict) else item for item in answer]
            return {**(answer or {}), **more} if more else answer

        return get_answer

    # The specification does not say everything (such as the possible values of a string)
    fixed = [lambda *_, answer=answer: answer for answer in ANSWERS]
    realistic = [answer_from_schema(True), answer_from_schema(False)]

    for choice in range(4):
        for all_arguments in (True, False):
            for get_answer in [*realistic, *fixed]:
                session = _RecordingSession(get_answer)
                resource = ProxmoxResource(
                    base_url="", session=session, serializer=get_serializer("https")
                )
                instance = cls(
                    resource, **create_arguments(vars(cls)["__init__"], choice, all_arguments=True)
                )
                method = getattr(instance, name)
                arguments = create_arguments(method, choice, all_arguments=all_arguments)

                try:
                    await asyncio.wait_for(method(**arguments), 0.05)
                except asyncio.TimeoutError:
                    pass
                except Exception as e:
                    if get_answer in realistic and session.requests:
                        crashes.add(f"{type(e).__name__}: {e} on {session.text[:300]}")

                for http_method, path, parameters in session.requests:
                    call = Call(full_name, http_method, path, parameters, all_arguments)
                    calls[repr(call)] = call

    return Recording(list(calls.values()), {full_name: crashes} if crashes else {})


async def record(schema: Schema) -> Recording:
    """
    Call every helper and record the requests.

    Args:
        schema: Operations of the API

    Returns:
        Distinct requests that the helpers send, and their errors
    """
    with contextlib.redirect_stdout(io.StringIO()):  # some helpers print by default
        results = await asyncio.gather(*(_record(schema, helper) for helper in get_helpers()))
    return Recording(
        [call for result in results for call in result.calls],
        {name: errors for result in results for name, errors in result.crashes.items()},
    )


def find_value_problem(parameter: dict[str, Any], value: Any) -> str | None:
    """
    Tell what is wrong with the value of a parameter.

    Args:
        parameter: Schema of the parameter
        value: Value given by a helper

    Returns:
        Description of the problem, or None. The text made by create_argument() is not a
        problem: it only stands for a value that the user would choose
    """
    if parameter.get("type") == "array":
        return "needs a list" if isinstance(value, str) and "," in value else None
    if isinstance(value, str) and not value.startswith("x"):
        if "enum" in parameter and value not in parameter["enum"]:
            return "does not accept this value"
        if re.match(r"[A-Z]\w+\.[A-Z_0-9]+$", value):
            return "gets the name of an enum"
    return None


def find_problems(schema: Schema, calls: list[Call]) -> dict[str, set[str]]:
    """
    Find the requests that Proxmox would refuse.

    Args:
        schema: Operations of the API
        calls: Requests of the helpers

    Returns:
        Problems of each helper
    """
    problems: dict[str, set[str]] = defaultdict(set)

    for call in calls:
        operation = schema.find(call.method, call.path)
        if operation is None:
            problems[call.helper].add(f"{call.method} {call.path} does not exist")
            continue

        where = f"{operation.method} {operation.path}"
        for name, value in call.parameters.items():
            # Such as net0 for net[n]
            schema_name = name if name in operation.parameters else re.sub(r"\d+$", "[n]", name)
            parameter = operation.parameters.get(schema_name)
            if parameter is None:
                problems[call.helper].add(f"{where} has no parameter {name}")
            elif problem := find_value_problem(parameter, value):
                problems[call.helper].add(f"{where} {problem} for {name}: {value!r}")

        for name in operation.required - call.parameters.keys():
            when = "" if call.all_arguments else ", which the helper presents as optional"
            problems[call.helper].add(f"{where} requires {name}{when}")

    return dict(problems)


def create_report(spec: dict[str, Any]) -> str:
    """
    Write the report of what the helpers cover.

    Args:
        spec: OpenAPI specification

    Returns:
        Markdown document
    """
    schema = Schema(spec)
    calls, crashes = asyncio.run(record(schema))
    covered: set[tuple[str, str]] = set()  # method and path
    used: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for call in calls:
        if operation := schema.find(call.method, call.path):
            covered.add(operation[:2])
            used[call.helper.split(".")[0]].add(operation[:2])
    problems = find_problems(schema, calls)

    def get_area(path: str) -> str:
        parts = path.split("/")
        if parts[1] == "nodes" and len(parts) > 3:
            return "/".join(parts[:4])
        return "/".join(parts[:3]) if parts[1] in ("cluster", "access") else f"/{parts[1]}"

    total = Counter(get_area(o.path) for o in schema.operations)
    done = Counter(get_area(path) for _, path in covered)
    methods = Counter(name.split(".")[0] for name, _, _ in get_helpers())

    lines = [
        "# Proxmox API coverage",
        "",
        "Written by `extract_and_combine.py`, which calls every helper and compares the requests",
        f"that they send with the API of Proxmox VE {spec['info']['version']}. Do not edit.",
        "",
        "Everything can be called without a helper: `proxmox.nodes(node).qemu(vmid).config.get()`.",
        "",
        f"- **Operations of the API:** {len(schema.operations)}",
        f"- **Operations used by a helper:** {len(covered)} "
        f"({len(covered) / len(schema.operations):.0%})",
        f"- **Methods of the helpers:** {sum(methods.values())}",
        f"- **Methods that send a request the API does not accept:** {len(problems)}",
        f"- **Methods that cannot read the answer of the API:** {len(crashes)}",
        "",
        "## Helpers",
        "",
        "| Module | Methods | Operations |",
        "|--------|---------|------------|",
        *(f"| {name} | {count} | {len(used[name])} |" for name, count in sorted(methods.items())),
        "",
        "## Coverage by area",
        "",
        "| Area | Operations | Covered | |",
        "|------|------------|---------|---|",
        *(
            f"| {area} | {count} | {done[area]} | {done[area] / count:.0%} |"
            for area, count in sorted(total.items(), key=lambda item: (-item[1], item[0]))
        ),
        "",
    ]
    return "\n".join(lines)
