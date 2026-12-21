import hashlib
import re

import pytest
from aiohttp import web

from proxmoxer import FileOperationError
from proxmoxer.tools import ChecksumInfo, Files, SupportedChecksums
from proxmoxer.tools.files import find_checksum, get_content_type

from ..fake_proxmox import error
from ..test_https import parse_multipart

UPID = "UPID:node1:000FF1FD:10F9374C:630D702C:download:file.iso:root@pam:"
STATUS = f"/nodes/node1/tasks/{UPID}/status"
UPLOAD = "/nodes/node1/storage/local/upload"
DOWNLOAD = "/nodes/node1/storage/local/download-url"
METADATA = "/nodes/node1/query-url-metadata"
DONE = {"status": "stopped", "exitstatus": "OK"}
SHA512 = "a1" * 64
SHA256 = "b2" * 32


@pytest.fixture
def files(server, proxmox):
    server.on("GET", STATUS, DONE)
    server.on("POST", UPLOAD, UPID)
    server.on("POST", DOWNLOAD, UPID)
    server.on("GET", METADATA, {"filename": "file.iso", "size": 123, "mimetype": "x/iso"})
    return Files(proxmox, "node1", "local")


@pytest.fixture
async def mirror():
    """HTTP server where the files to download are, and the paths asked to it."""
    pages, asked = {}, []

    async def handle(request):
        asked.append(request.path)
        if request.path not in pages:
            return web.Response(status=404)
        return web.Response(text=pages[request.path])

    app = web.Application()
    app.router.add_get("/{path:.*}", handle)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "127.0.0.1", 0)
    await site.start()
    yield f"http://127.0.0.1:{site._server.sockets[0].getsockname()[1]}", pages, asked
    await runner.cleanup()


def fields(request):
    return {
        re.search('name="(.+?)"', head).group(1): content.decode()
        for head, content in parse_multipart(request)
    }


class TestChecksumInfo:
    def test_values(self):
        info = ChecksumInfo("sha512", 128)
        assert (info.name, info.hex_size, str(info)) == ("sha512", 128, "sha512")
        assert SupportedChecksums.SHA256.value.hex_size == 64

    @pytest.mark.parametrize(
        ("content", "found"),
        [
            (f"{SHA256}  file.iso", True),
            (f"{SHA256} *file.iso\n", True),
            (f"{SHA256}  ./file.iso", True),
            (f"SHA256 (file.iso) = {SHA256.upper()}", True),
            (f"{SHA256}\n", True),
            (f"{SHA256}  extra-file.iso", False),
            (f"{SHA256}  file.iso.zsync", False),
            (f"{SHA512}  file.iso", False),
            ("<html>file.iso</html>", False),
        ],
    )
    def test_find(self, content, found):
        result = find_checksum(content, "file.iso", SupportedChecksums.SHA256.value)
        assert result == (SHA256 if found else None)

    def test_find_the_right_line(self):
        content = f"{'0' * 64}  other.iso\n{SHA256}  file.iso\n{'1' * 64}  last.iso"
        assert find_checksum(content, "file.iso", SupportedChecksums.SHA256.value) == SHA256


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("a.iso", "iso"),
        ("a.IMG", "iso"),
        ("a.qcow2", "import"),
        ("a.ova", "import"),
        ("debian-12.tar.zst", "vztmpl"),
        ("a.tar.gz", "vztmpl"),
    ],
)
def test_content_type(name, expected):
    assert get_content_type(name) == expected


class TestUpload:
    async def test_upload(self, server, files, tmp_path):
        path = tmp_path / "file.iso"
        path.write_bytes(b"content")

        assert await files.upload_local_file_to_storage(path) == DONE

        (request,) = server.received("POST")
        assert fields(request) == {
            "content": "iso",
            "checksum-algorithm": "sha512",
            "checksum": hashlib.sha512(b"content").hexdigest(),
            "filename": "content",
        }
        assert 'filename="file.iso"' in parse_multipart(request)[-1][0]

    async def test_options(self, server, files, tmp_path):
        path = tmp_path / "file.iso"
        path.write_bytes(b"")
        server.on("GET", STATUS, {"status": "running"})

        result = await files.upload_local_file_to_storage(
            str(path), content="vztmpl", do_checksum_check=False, wait_for_task=False
        )

        assert result == {"status": "running"}
        assert fields(server.received("POST")[0]) == {"content": "vztmpl", "filename": ""}

    async def test_missing_file(self, server, files, tmp_path):
        for path in (tmp_path, tmp_path / "missing"):
            with pytest.raises(FileOperationError, match="does not exist"):
                await files.upload_local_file_to_storage(path)
        assert server.requests == []

    async def test_error(self, server, files, tmp_path):
        path = tmp_path / "file.iso"
        path.write_bytes(b"content")
        server.on("POST", UPLOAD, error(500, "no space left"))

        with pytest.raises(FileOperationError, match="no space left"):
            await files.upload_local_file_to_storage(path)
        assert len(server.received()) == 1


class TestDownload:
    async def test_sibling_checksum(self, server, files, mirror):
        base, pages, _ = mirror
        pages["/dir/SHA512SUMS"] = f"{SHA512}  file.iso\n"

        assert await files.download_file_to_storage(f"{base}/dir/file.iso?a=b") == DONE

        assert server.received("GET")[0].query == {"url": [f"{base}/dir/file.iso?a=b"]}
        assert server.received("POST")[0].form == {
            "content": ["iso"],
            "filename": ["file.iso"],
            "url": [f"{base}/dir/file.iso?a=b"],
            "checksum-algorithm": ["sha512"],
            "checksum": [SHA512],
        }

    @pytest.mark.parametrize("extension", ["sha256", "SHA256"])
    async def test_extension_checksum(self, files, mirror, extension):
        base, pages, _ = mirror
        pages[f"/file.iso.{extension}"] = SHA256
        checksum, info = await files.get_checksums_from_file_url(f"{base}/file.iso")
        assert (checksum, info.name) == (SHA256, "sha256")

    async def test_no_checksum(self, server, files, mirror):
        base, _, asked = mirror
        await files.download_file_to_storage(f"{base}/file.iso")

        assert "checksum" not in server.received("POST")[0].form
        assert len(asked) == 3 * len(SupportedChecksums)

    async def test_unreachable_mirror(self, files):
        assert await files.get_checksums_from_file_url("http://127.0.0.1:1/a.iso") == (None, None)

    async def test_given_values(self, server, files, mirror):
        base, _, asked = mirror
        await files.download_file_to_storage(
            f"{base}/x", content="import", filename="a.raw", checksum="abc", checksum_type="md5"
        )
        form = server.received("POST")[0].form
        assert form["filename"] == ["a.raw"]
        assert form["content"] == ["import"]
        assert (form["checksum"], form["checksum-algorithm"]) == (["abc"], ["md5"])
        assert asked == []

    @pytest.mark.parametrize("option", ["checksum", "checksum_type"])
    async def test_incomplete_checksum(self, server, files, option):
        with pytest.raises(FileOperationError, match="both"):
            await files.download_file_to_storage("http://host/a.iso", **{option: "x"})
        assert server.requests == []

    async def test_name_without_metadata(self, server, files, mirror):
        """The node cannot read the URL, or its Proxmox VE is too old."""
        base, _, _ = mirror
        server.on("GET", METADATA, error(501, "Method not implemented"))

        assert await files.get_file_info(f"{base}/a") is None
        await files.download_file_to_storage(f"{base}/dir/my%20file.iso?x=/y")
        assert server.received("POST")[0].form["filename"] == ["my file.iso"]

    async def test_file_info(self, files):
        assert await files.get_file_info("http://host/file.iso") == {
            "filename": "file.iso",
            "content_type": "x/iso",
            "content_length": 123,
        }
