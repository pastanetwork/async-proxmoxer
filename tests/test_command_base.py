import io

import pytest

from proxmoxer import ConfigurationError, ProxmoxAPI, ResourceException
from proxmoxer.backends import command_base, local, ssh
from proxmoxer.exceptions import SSHError


class RecordingSession(command_base.CommandBaseSession):
    """Session that records the commands instead of running them."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.commands = []
        self.files = {}
        self.result = ("null", "", 0)

    async def _exec(self, cmd, *, read_only=False):
        self.commands.append(cmd)
        return self.result

    async def upload_file_obj(self, file_obj, remote_path):
        self.files[remote_path] = file_obj.read()


class RecordingBackend(command_base.CommandBaseBackend):
    name = "local"


@pytest.fixture
async def recorder(monkeypatch):
    """ProxmoxAPI whose commands are recorded, and its session."""
    api = await ProxmoxAPI.create(backend="local")
    session = RecordingSession()
    monkeypatch.setattr(api._backend, "_session", session)
    api._store["session"] = session
    return api, session


class TestStatusCode:
    @pytest.mark.parametrize(
        ("stderr", "exit_code", "expected"),
        [
            ("", 0, 200),
            # A warning is not an error (issue #222 of proxmoxer)
            ("Warning: 500 things to know", 0, 200),
            ("500 things failed", 0, 200),
            ("403 Permission check failed (/vms/100, VM.Audit)\n", 255, 403),
            ("a warning\n596 Connection timed out", 255, 596),
            ("no such command", 1, 500),
            ("", 1, 500),
        ],
    )
    def test_status(self, stderr, exit_code, expected):
        assert command_base.get_status_code(stderr, exit_code) == expected


class TestCommands:
    async def test_paths_and_options(self, recorder):
        api, session = recorder
        await api.nodes("pve").qemu(100).status.current.get()
        await (
            api.nodes("pve")
            .qemu(100)
            .config.put(
                description="two words; reboot #", onboot=True, name=None, delete=["net0", "net1"]
            )
        )
        await api.storage("local").content("local:iso/my file.iso").delete()
        await api.pools.post(poolid="a")

        suffix = ["--output-format", "json"]
        assert session.commands == [
            ["pvesh", "get", "/nodes/pve/qemu/100/status/current", *suffix],
            [
                *["pvesh", "set", "/nodes/pve/qemu/100/config"],
                *["-description", "two words; reboot #", "-onboot", "1"],
                *["-delete", "net0", "-delete", "net1", *suffix],
            ],
            ["pvesh", "delete", "/storage/local/content/local:iso/my file.iso", *suffix],
            ["pvesh", "create", "/pools", "-poolid", "a", *suffix],
        ]

    @pytest.mark.parametrize("command", ["echo 'hello world'", ["echo", "hello world"]])
    async def test_agent_exec(self, recorder, command, monkeypatch):
        monkeypatch.setattr(command_base.platform, "platform", lambda: "Linux")
        api, session = recorder
        await api.nodes("n").qemu(1).agent.exec.post(command=command)
        assert session.commands[0][3:7] == ["-command", "echo", "-command", "hello world"]

    def test_sudo_and_service(self):
        session = RecordingSession("PMG", sudo=True)
        command = session.build_command("GET", "/version", {})
        assert command[:5] == ["sudo", "-n", "pmgsh", "get", "/version"]

    async def test_result(self, recorder):
        api, session = recorder
        # pvesh does not wrap the data, and a field can be called "data"
        session.result = ('{"data": 1, "other": 2}', "a warning", 0)
        assert await api.version.get() == {"data": 1, "other": 2}

    async def test_error(self, recorder):
        api, session = recorder
        session.result = ("", "400 Parameter verification failed.\nvmid: invalid format", 255)

        with pytest.raises(ResourceException, match="invalid format") as exc_info:
            await api.version.get()

        assert exc_info.value.status_code == 400
        assert exc_info.value.exit_code == 255

    async def test_closed(self, recorder):
        api, session = recorder
        await session.close()
        with pytest.raises(SSHError):
            await api.version.get()


class TestUpload:
    async def test_success(self, recorder):
        api, session = recorder
        await (
            api.nodes("n")
            .storage("local")
            .upload.post(content="iso", filename=("a.iso", io.BytesIO(b"data")))
        )

        ((path, content),) = session.files.items()
        assert content == b"data"
        # The only name that Proxmox accepts
        assert path.startswith("/var/tmp/pveupload-")
        assert int(path.removeprefix("/var/tmp/pveupload-"), 16)
        (command,) = session.commands
        assert command[2:9] == [
            *["/nodes/n/storage/local/upload", "-content", "iso"],
            *["-filename", "a.iso", "-tmpfilename", path],
        ]

    async def test_failure_removes_the_file(self, recorder):
        api, session = recorder
        session.result = ("", "500 no space", 255)

        with pytest.raises(ResourceException, match="no space"):
            await api.upload.post(filename=("a.iso", io.BytesIO(b"data")))

        assert session.commands[1] == ["rm", "-f", next(iter(session.files))]


class TestServices:
    @pytest.mark.parametrize("backend", [ssh.Backend, local.Backend])
    @pytest.mark.parametrize("service", ["PBS", "PDM", "NA"])
    def test_unsupported(self, backend, service):
        with pytest.raises(ConfigurationError):
            backend(**({"host": "h"} if backend is ssh.Backend else {}), service=service)
