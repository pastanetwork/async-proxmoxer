import subprocess
import sys

import pytest

from proxmoxer import SerializationError
from proxmoxer.serializers import CommandJsonSerializer, ErrorSerializer, JsonSerializer


class Response:
    def __init__(self, content):
        self.content = content


INVALID_JSON = [
    b'{"data": NaN}',
    b'{"data": Infinity}',
    b'{"data": -Infinity}',
    b'{"data": 1e999}',
    b'{"data": -1e999}',
    b'{"data": "\xff"}',
    b'{"data": ',
    b"[" * 200_000,
    b'{"data": "\\ud800"}',
    b'{"data": ["\\uDC00\\ud83d"]}',
    b'{"data": {"\\ud83d": 1}}',
    b'{"data": "\xed\xa0\x80"}',
    '{"data": "\ud800"}',
]


def test_orjson_is_never_imported():
    code = "import sys, proxmoxer; sys.exit('orjson' in sys.modules)"
    assert subprocess.run([sys.executable, "-c", code], check=False).returncode == 0


@pytest.mark.parametrize("content", [b'{"data": {"a": 1.5}}', '{"data": {"a": 1.5}}'])
@pytest.mark.parametrize("serializer", [JsonSerializer(), CommandJsonSerializer()])
def test_loads_extracts_data(serializer, content):
    assert serializer.loads(Response(content)) == {"a": 1.5}


def test_loads_keeps_unicode_and_big_integers():
    content = '{"data": ["règle é", 123456789012345678901234567890]}'.encode()
    assert JsonSerializer().loads(Response(content)) == [
        "règle é",
        123456789012345678901234567890,
    ]


@pytest.mark.parametrize("serializer", [JsonSerializer(), CommandJsonSerializer()])
def test_loads_keeps_surrogate_pairs(serializer):
    """A pair is a character, and an escaped backslash is not the start of a surrogate."""
    content = rb'{"data": ["\ud83d\uDE00", "\\ud800"]}'
    assert serializer.loads(Response(content)) == ["\U0001f600", r"\ud800"]


def test_loads_empty():
    assert JsonSerializer().loads(Response(b"")) is None


@pytest.mark.parametrize("content", INVALID_JSON, ids=lambda c: repr(c[:20]))
@pytest.mark.parametrize("serializer", [JsonSerializer(), CommandJsonSerializer()])
def test_loads_rejects_invalid_json(serializer, content):
    with pytest.raises(SerializationError):
        serializer.loads(Response(content))


def test_command_loads_skips_leading_text():
    content = b'trying to acquire lock...\n OK\n{"data": [1, 2]}'
    assert CommandJsonSerializer().loads(Response(content)) == [1, 2]


def test_error_loads():
    serializer = ErrorSerializer()
    assert serializer.loads(Response(b'{"errors": {"vmid": "bad"}, "data": null}')) == {
        "vmid": "bad"
    }
    assert serializer.loads(Response(b"<html>")) == {"message": b"<html>"}


def test_dumps_is_compact_utf8():
    assert JsonSerializer().dumps({"a": ["é", 1]}) == '{"a":["é",1]}'.encode()


@pytest.mark.parametrize("data", [float("nan"), float("inf"), object(), "\ud800"])
def test_dumps_rejects_unserializable(data):
    with pytest.raises(SerializationError):
        JsonSerializer().dumps(data)
