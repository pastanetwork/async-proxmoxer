"""
Proxmox VE API with its paths, its parameters and their types.

The types are in pve.pyi, which is created from the documentation of Proxmox.
"""

from __future__ import annotations

from typing import Any

from ._pve_names import PARAMETERS, SEGMENTS
from .core import ProxmoxAPI


class PVE(ProxmoxAPI):
    """
    ProxmoxAPI for Proxmox VE, that editors can complete and type checkers can check.

    The names that contain a dash in the API are written with an underscore. Their original
    name works too: `vm.agent("get-osinfo")`, `**{"with-local-disks": True}`.

    Example:
        async with await PVE.create(host="10.0.0.1", user="root@pam", password="secret") as pve:
            vm = pve.nodes("pve1").qemu(100)
            await vm.migrate.post(target="pve2", with_local_disks=True)
            print(await vm.agent.get_osinfo.get())
    """

    def __init__(self, backend: Any, backend_name: str, **kwargs: Any) -> None:
        """
        Initialize PVE (internal use, prefer create() class method).

        Args:
            backend: Backend instance
            backend_name: Backend type name
            **kwargs: Additional configuration
        """
        super().__init__(backend, backend_name, **kwargs)
        self._store.update(segments=SEGMENTS, parameters=PARAMETERS)


__all__ = ["PVE"]
