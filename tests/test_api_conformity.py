"""Check every helper against the specification of the Proxmox VE API."""

import pytest

from api_extraction import conformity
from api_extraction.extract_and_combine import convert_api, merge_parameters, parse_apidoc


@pytest.fixture(scope="module")
def schema():
    return conformity.Schema.load()


@pytest.fixture(scope="module")
async def recording(schema):
    return await conformity.record(schema)


class TestHelpers:
    async def test_requests(self, schema, recording):
        """Proxmox accepts the path, the names and the values of every request."""
        assert conformity.find_problems(schema, recording.calls) == {}

    async def test_answers(self, recording):
        """The helpers read the answers described by Proxmox, with or without optional fields."""
        assert recording.crashes == {}

    async def test_every_helper_is_checked(self, recording):
        helpers = {name for name, _, _ in conformity.get_helpers()}
        assert len(helpers) > 300
        assert helpers == {call.helper for call in recording.calls}


class TestFindProblems:
    """The check itself finds the errors."""

    @pytest.mark.parametrize(
        ("method", "path", "parameters", "expected"),
        [
            ("GET", "/nodes/n1/ceph/flags", {}, "does not exist"),
            ("POST", "/nodes/n1/status/reboot", {}, "does not exist"),
            ("PUT", "/cluster/options", {"next_id": "x"}, "has no parameter next_id"),
            ("POST", "/pools", {}, "requires poolid"),
            ("GET", "/nodes/n1/disks/list", {"type": "hdd"}, "does not accept this value"),
            ("POST", "/cluster/firewall/ipset", {"name": "Name.VALUE"}, "name of an enum"),
            ("PUT", "/cluster/notifications/matchers/m", {"target": "a,b"}, "needs a list"),
            ("PUT", "/nodes/n1/qemu/100/config", {"net12": "x", "scsi0": "x"}, None),
            ("DELETE", "/nodes/n1/storage/local/content/local:iso/a.iso", {}, None),
            ("PUT", "/cluster/firewall/ipset/s/10.0.0.0/24", {"comment": "c"}, None),
        ],
    )
    def test_problem(self, schema, method, path, parameters, expected):
        call = conformity.Call("helper", method, path, parameters, True)
        problems = conformity.find_problems(schema, [call])
        if expected is None:
            assert problems == {}
        else:
            assert expected in next(iter(problems["helper"]))


class TestExtraction:
    def test_parse(self):
        assert parse_apidoc('const apiSchema = [{"a": "]"}]\n;let x = [1];') == [{"a": "]"}]
        with pytest.raises(ValueError, match="No API schema"):
            parse_apidoc("let x = [];")

    def test_variants_are_merged(self):
        """Such as POST /storage, whose parameters depend on the type."""
        schema = {
            "allOf": [
                {"properties": {"storage": {"type": "string"}}},
                {
                    "type-property": "type",
                    "type-property-schema": {"type": "string", "enum": ["dir", "nfs"]},
                    "oneOf": [
                        {"properties": {"content": {}, "path": {}, "format": {"enum": ["raw"]}}},
                        {
                            "properties": {
                                "content": {},
                                "server": {},
                                "format": {"enum": ["qcow2"]},
                            }
                        },
                    ],
                },
            ]
        }
        parameters = merge_parameters(schema, "POST")
        assert {k for k, v in parameters.items() if not v.get("optional")} == {
            "storage",
            "type",
            "content",
            "format",
        }
        assert {"path", "server"} < parameters.keys()
        assert parameters["format"]["enum"] == ["qcow2", "raw"]
        assert merge_parameters(schema, "PUT")["type"]["optional"] == 1

    def test_convert(self):
        info = {
            "description": "Do it. Now",
            "parameters": {
                "properties": {
                    "node": {"type": "string"},
                    "name": {"type": "string"},
                    "force": {"type": "boolean", "optional": 1},
                }
            },
            "returns": {"type": "null"},
        }
        tree = [{"path": "/nodes/{node}/apt", "info": {"POST": info, "GET": info}}]
        paths = convert_api(tree, "9.9")["paths"]["/nodes/{node}/apt"]

        body = paths["post"]["requestBody"]["content"]["application/x-www-form-urlencoded"]
        assert body["schema"]["required"] == ["name"]
        assert set(body["schema"]["properties"]) == {"name", "force"}
        assert [(p["name"], p["in"], p["required"]) for p in paths["get"]["parameters"]] == [
            ("node", "path", True),
            ("name", "query", True),
            ("force", "query", False),
        ]
        assert paths["get"]["tags"] == ["nodes", "package-management"]
