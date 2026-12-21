import asyncio
import io
import sys
import time

import pytest

from proxmoxer.backends import local
from proxmoxer.exceptions import SSHError


def python(code):
    return [sys.executable, "-c", code]


class TestExec:
    async def test_result(self):
        code = "import sys; print('out é'.encode().decode(), end=''); sys.stderr.write('err'); sys.exit(3)"
        cmd = [sys.executable, "-X", "utf8", "-c", code]
        assert await local.LocalSession()._exec(cmd) == ("out é", "err", 3)

    async def test_arguments_are_not_interpreted(self):
        cmd = [*python("import sys; print(sys.argv[1], end='')"), "a; echo $HOME `id` 'b'"]
        assert (await local.LocalSession()._exec(cmd))[0] == "a; echo $HOME `id` 'b'"

    async def test_unknown_command(self):
        with pytest.raises(SSHError, match="only works on a Proxmox host"):
            await local.LocalSession()._exec(["pvesh-does-not-exist"])

    async def test_timeout_stops_the_command(self, tmp_path):
        mark = tmp_path / "mark"
        cmd = python(f"import time; time.sleep(1); open({str(mark)!r}, 'w')")
        start = time.monotonic()

        with pytest.raises(SSHError, match=r"0\.3s"):
            await local.LocalSession(timeout=0.3)._exec(cmd)

        assert time.monotonic() - start < 1
        await asyncio.sleep(1)
        assert not mark.exists()


class TestUpload:
    async def test_copy(self, tmp_path):
        dest = tmp_path / "file"
        await local.LocalSession().upload_file_obj(io.BytesIO(b"a\r\nb\n" * 1000), str(dest))
        assert dest.read_bytes() == b"a\r\nb\n" * 1000

    async def test_existing_file_is_refused(self, tmp_path):
        dest = tmp_path / "file"
        dest.write_bytes(b"other")
        with pytest.raises(SSHError):
            await local.LocalSession().upload_file_obj(io.BytesIO(b"x"), str(dest))
        assert dest.read_bytes() == b"other"
