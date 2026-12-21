# Created by api_extraction/create_stub.py from the API of Proxmox VE 9.3.1. Do not edit.
#
# The classes below, other than PVE, only exist for editors and type checkers: import them
# under `if TYPE_CHECKING:`.

import builtins
from typing import IO, Any, Literal, TypeAlias

from .core import ProxmoxAPI

_Bool: TypeAlias = bool | Literal[0, 1]
_File: TypeAlias = IO[bytes] | tuple[str, IO[bytes]]

class PVE(ProxmoxAPI):
    access: Access
    cluster: Cluster
    nodes: Nodes
    plugins: Plugins
    pools: Pools
    storage: Storage
    version: Version

class Access:
    """[/access](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access)"""

    acl: AccessAcl
    domains: AccessDomains
    groups: AccessGroups
    openid: AccessOpenid
    password: AccessPassword
    permissions: AccessPermissions
    roles: AccessRoles
    tfa: AccessTfa
    ticket: AccessTicket
    users: AccessUsers
    vncticket: AccessVncticket
    async def get(self) -> list[dict[str, Any]]: ...

class AccessAcl:
    """[/access/acl](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/acl)"""

    async def get(self) -> list[dict[str, Any]]: ...
    async def put(
        self,
        *,
        path: str,
        roles: str,
        delete: _Bool | None = ...,
        groups: str | None = ...,
        propagate: _Bool | None = ...,
        tokens: str | None = ...,
        users: str | None = ...,
    ) -> None: ...
    set = put

class AccessDomains:
    """[/access/domains](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/domains)"""

    def __call__(self, realm: str | int) -> AccessDomainsRealm: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        realm: str,
        type: Literal["ad", "ldap", "openid", "pam", "pve"],
        acr_values: str | None = ...,
        audiences: str | None = ...,
        autocreate: _Bool | None = ...,
        base_dn: str | None = ...,
        bind_dn: str | None = ...,
        capath: str | None = ...,
        case_sensitive: _Bool | None = ...,
        cert: str | None = ...,
        certkey: str | None = ...,
        check_connection: _Bool | None = ...,
        client_id: str | None = ...,
        client_key: str | None = ...,
        comment: str | None = ...,
        default: _Bool | None = ...,
        domain: str | None = ...,
        filter: str | None = ...,
        group_classes: str | None = ...,
        group_dn: str | None = ...,
        group_filter: str | None = ...,
        group_name_attr: str | None = ...,
        groups_autocreate: _Bool | None = ...,
        groups_claim: str | None = ...,
        groups_overwrite: _Bool | None = ...,
        issuer_url: str | None = ...,
        mode: Literal["ldap", "ldaps", "ldap+starttls"] | None = ...,
        password: str | None = ...,
        port: int | None = ...,
        prompt: str | None = ...,
        query_userinfo: _Bool | None = ...,
        scopes: str | None = ...,
        secure: _Bool | None = ...,
        server1: str | None = ...,
        server2: str | None = ...,
        sslversion: Literal["tlsv1", "tlsv1_1", "tlsv1_2", "tlsv1_3"] | None = ...,
        sync_defaults_options: str | None = ...,
        sync_attributes: str | None = ...,
        tfa: str | None = ...,
        user_attr: str | None = ...,
        user_classes: str | None = ...,
        username_claim: str | None = ...,
        verify: _Bool | None = ...,
    ) -> None: ...
    create = post

class AccessDomainsRealm:
    """[/access/domains/{realm}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/domains/{realm})"""

    sync: AccessDomainsRealmSync
    async def get(self) -> Any: ...
    async def put(
        self,
        *,
        acr_values: str | None = ...,
        audiences: str | None = ...,
        autocreate: _Bool | None = ...,
        base_dn: str | None = ...,
        bind_dn: str | None = ...,
        capath: str | None = ...,
        case_sensitive: _Bool | None = ...,
        cert: str | None = ...,
        certkey: str | None = ...,
        check_connection: _Bool | None = ...,
        client_id: str | None = ...,
        client_key: str | None = ...,
        comment: str | None = ...,
        default: _Bool | None = ...,
        delete: str | None = ...,
        digest: str | None = ...,
        domain: str | None = ...,
        filter: str | None = ...,
        group_classes: str | None = ...,
        group_dn: str | None = ...,
        group_filter: str | None = ...,
        group_name_attr: str | None = ...,
        groups_autocreate: _Bool | None = ...,
        groups_claim: str | None = ...,
        groups_overwrite: _Bool | None = ...,
        issuer_url: str | None = ...,
        mode: Literal["ldap", "ldaps", "ldap+starttls"] | None = ...,
        password: str | None = ...,
        port: int | None = ...,
        prompt: str | None = ...,
        query_userinfo: _Bool | None = ...,
        scopes: str | None = ...,
        secure: _Bool | None = ...,
        server1: str | None = ...,
        server2: str | None = ...,
        sslversion: Literal["tlsv1", "tlsv1_1", "tlsv1_2", "tlsv1_3"] | None = ...,
        sync_defaults_options: str | None = ...,
        sync_attributes: str | None = ...,
        tfa: str | None = ...,
        user_attr: str | None = ...,
        user_classes: str | None = ...,
        verify: _Bool | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class AccessDomainsRealmSync:
    """[/access/domains/{realm}/sync](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/domains/{realm}/sync)"""

    async def post(
        self,
        *,
        dry_run: _Bool | None = ...,
        enable_new: _Bool | None = ...,
        full: _Bool | None = ...,
        purge: _Bool | None = ...,
        remove_vanished: str | None = ...,
        scope: Literal["users", "groups", "both"] | None = ...,
    ) -> str: ...
    create = post

class AccessGroups:
    """[/access/groups](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/groups)"""

    def __call__(self, groupid: str | int) -> AccessGroupsGroupid: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        groupid: str,
        comment: str | None = ...,
    ) -> None: ...
    create = post

class AccessGroupsGroupid:
    """[/access/groups/{groupid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/groups/{groupid})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        comment: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class AccessOpenid:
    """[/access/openid](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/openid)"""

    auth_url: AccessOpenidAuthUrl
    login: AccessOpenidLogin
    async def get(self) -> list[dict[str, Any]]: ...

class AccessOpenidAuthUrl:
    """[/access/openid/auth-url](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/openid/auth-url)"""

    async def post(
        self,
        *,
        realm: str,
        redirect_url: str,
    ) -> str: ...
    create = post

class AccessOpenidLogin:
    """[/access/openid/login](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/openid/login)"""

    async def post(
        self,
        *,
        code: str,
        redirect_url: str,
        state: str,
    ) -> Any: ...
    create = post

class AccessPassword:
    """[/access/password](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/password)"""

    async def put(
        self,
        *,
        password: str,
        userid: str,
        confirmation_password: str | None = ...,
    ) -> None: ...
    set = put

class AccessPermissions:
    """[/access/permissions](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/permissions)"""

    async def get(
        self,
        *,
        path: str | None = ...,
        userid: str | None = ...,
    ) -> dict[str, Any]: ...

class AccessRoles:
    """[/access/roles](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/roles)"""

    def __call__(self, roleid: str | int) -> AccessRolesRoleid: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        roleid: str,
        privs: str | None = ...,
    ) -> None: ...
    create = post

class AccessRolesRoleid:
    """[/access/roles/{roleid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/roles/{roleid})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        append: _Bool | None = ...,
        privs: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class AccessTfa:
    """[/access/tfa](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/tfa)"""

    def __call__(self, userid: str | int) -> AccessTfaUserid: ...
    async def get(self) -> list[dict[str, Any]]: ...

class AccessTfaUserid:
    """[/access/tfa/{userid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/tfa/{userid})"""

    def __call__(self, id: str | int) -> AccessTfaUseridId: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        type: Literal["totp", "u2f", "webauthn", "recovery", "yubico"],
        challenge: str | None = ...,
        description: str | None = ...,
        password: str | None = ...,
        totp: str | None = ...,
        value: str | None = ...,
    ) -> dict[str, Any]: ...
    create = post

class AccessTfaUseridId:
    """[/access/tfa/{userid}/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/tfa/{userid}/{id})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        description: str | None = ...,
        enable: _Bool | None = ...,
        password: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        password: str | None = ...,
    ) -> None: ...

class AccessTicket:
    """[/access/ticket](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/ticket)"""

    async def get(self) -> None: ...
    async def post(
        self,
        *,
        password: str,
        username: str,
        new_format: _Bool | None = ...,
        otp: str | None = ...,
        path: str | None = ...,
        privs: str | None = ...,
        realm: str | None = ...,
        tfa_challenge: str | None = ...,
    ) -> dict[str, Any]: ...
    create = post

class AccessUsers:
    """[/access/users](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/users)"""

    def __call__(self, userid: str | int) -> AccessUsersUserid: ...
    async def get(
        self,
        *,
        enabled: _Bool | None = ...,
        full: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        userid: str,
        comment: str | None = ...,
        email: str | None = ...,
        enable: _Bool | None = ...,
        expire: int | None = ...,
        firstname: str | None = ...,
        groups: str | None = ...,
        keys: str | None = ...,
        lastname: str | None = ...,
        password: str | None = ...,
    ) -> None: ...
    create = post

class AccessUsersUserid:
    """[/access/users/{userid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/users/{userid})"""

    tfa: AccessUsersUseridTfa
    token: AccessUsersUseridToken
    unlock_tfa: AccessUsersUseridUnlockTfa
    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        append: _Bool | None = ...,
        comment: str | None = ...,
        email: str | None = ...,
        enable: _Bool | None = ...,
        expire: int | None = ...,
        firstname: str | None = ...,
        groups: str | None = ...,
        keys: str | None = ...,
        lastname: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class AccessUsersUseridTfa:
    """[/access/users/{userid}/tfa](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/users/{userid}/tfa)"""

    async def get(
        self,
        *,
        multiple: _Bool | None = ...,
    ) -> dict[str, Any]: ...

class AccessUsersUseridToken:
    """[/access/users/{userid}/token](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/users/{userid}/token)"""

    def __call__(self, tokenid: str | int) -> AccessUsersUseridTokenTokenid: ...
    async def get(self) -> list[dict[str, Any]]: ...

class AccessUsersUseridTokenTokenid:
    """[/access/users/{userid}/token/{tokenid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/users/{userid}/token/{tokenid})"""

    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        comment: str | None = ...,
        expire: int | None = ...,
        privsep: _Bool | None = ...,
    ) -> dict[str, Any]: ...
    create = post
    async def put(
        self,
        *,
        comment: str | None = ...,
        delete: str | None = ...,
        expire: int | None = ...,
        privsep: _Bool | None = ...,
        regenerate: _Bool | None = ...,
    ) -> dict[str, Any]: ...
    set = put
    async def delete(self) -> None: ...

class AccessUsersUseridUnlockTfa:
    """[/access/users/{userid}/unlock-tfa](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/users/{userid}/unlock-tfa)"""

    async def put(self) -> int: ...
    set = put

class AccessVncticket:
    """[/access/vncticket](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/access/vncticket)"""

    async def post(
        self,
        *,
        authid: str,
        path: str,
        privs: str,
        vncticket: str,
        port: int | None = ...,
    ) -> None: ...
    create = post

class Cluster:
    """[/cluster](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster)"""

    acme: ClusterAcme
    backup: ClusterBackup
    backup_info: ClusterBackupInfo
    bulk_action: ClusterBulkAction
    ceph: ClusterCeph
    config: ClusterConfig
    firewall: ClusterFirewall
    ha: ClusterHa
    jobs: ClusterJobs
    log: ClusterLog
    mapping: ClusterMapping
    metrics: ClusterMetrics
    multipath: ClusterMultipath
    nextid: ClusterNextid
    notifications: ClusterNotifications
    options: ClusterOptions
    qemu: ClusterQemu
    replication: ClusterReplication
    resources: ClusterResources
    san: ClusterSan
    sdn: ClusterSdn
    status: ClusterStatus
    tasks: ClusterTasks
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterAcme:
    """[/cluster/acme](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/acme)"""

    account: ClusterAcmeAccount
    challenge_schema: ClusterAcmeChallengeSchema
    directories: ClusterAcmeDirectories
    meta: ClusterAcmeMeta
    plugins: ClusterAcmePlugins
    tos: ClusterAcmeTos
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterAcmeAccount:
    """[/cluster/acme/account](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/acme/account)"""

    def __call__(self, name: str | int) -> ClusterAcmeAccountName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        contact: str,
        directory: str | None = ...,
        eab_hmac_key: str | None = ...,
        eab_kid: str | None = ...,
        name: str | None = ...,
        tos_url: str | None = ...,
    ) -> str: ...
    create = post

class ClusterAcmeAccountName:
    """[/cluster/acme/account/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/acme/account/{name})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        contact: str | None = ...,
    ) -> str: ...
    set = put
    async def delete(self) -> str: ...

class ClusterAcmeChallengeSchema:
    """[/cluster/acme/challenge-schema](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/acme/challenge-schema)"""

    async def get(self) -> list[dict[str, Any]]: ...

class ClusterAcmeDirectories:
    """[/cluster/acme/directories](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/acme/directories)"""

    async def get(self) -> list[dict[str, Any]]: ...

class ClusterAcmeMeta:
    """[/cluster/acme/meta](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/acme/meta)"""

    async def get(
        self,
        *,
        directory: str | None = ...,
    ) -> dict[str, Any]: ...

class ClusterAcmePlugins:
    """[/cluster/acme/plugins](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/acme/plugins)"""

    def __call__(self, id: str | int) -> ClusterAcmePluginsId: ...
    async def get(
        self,
        *,
        type: Literal["dns", "standalone"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        id: str,
        type: Literal["dns", "standalone"],
        api: Literal["1984hosting", "acmedns", "acmeproxy", "active24", "ad", "ali", "alviy", "anx", "artfiles", "arubabusiness", "arvan", "aurora", "autodns", "aws", "azion", "azure", "baidu", "beget", "bh", "bhosted", "bookmyname", "bunny", "calrissia", "cdmon", "cf", "clouddns", "cloudns", "cn", "comlaude", "conoha", "constellix", "cpanel", "cpanel_uapi", "creoline", "curanet", "cyon", "czechia", "da", "ddnss", "desec", "df", "dgon", "dnsexit", "dnshome", "dnsimple", "dnsmint", "dnsservices", "doapi", "domeneshop", "dp", "dpi", "dreamhost", "duckdns", "durabledns", "dyn", "dynu", "dynv6", "easydns", "edgecenter", "edgedns", "efficientip", "eurodns", "euserv", "exoscale", "firestorm", "fornex", "freedns", "freemyip", "gandi_livedns", "gcloud", "gcore", "gd", "geoscaling", "glesys", "gname", "googledomains", "he", "he_ddns", "hestiacp", "hetznercloud", "hexonet", "hostingde", "hostinger", "hostup", "huaweicloud", "hw", "infoblox", "infoblox_uddi", "infomaniak", "internetbs", "inwx", "ionos", "ionos_cloud", "ipprojects", "ipv64", "ispconfig", "jd", "joker", "kappernet", "kas", "kinghost", "knot", "la", "laodc", "leaseweb", "level27", "lexicon", "limacity", "linode_v4", "loopia", "lua", "maradns", "me", "mgwm", "miab", "mijnhost", "misaka", "muumuu", "myapi", "mydevil", "mydnsjp", "myloc", "mythic_beasts", "namecheap", "namecom", "namesilo", "nanelo", "nederhost", "neodigit", "netcup", "netlify", "nexdns", "nic", "njalla", "nm", "nsd", "nsone", "nsupdate", "nw", "oci", "omglol", "one", "online", "openprovider", "openprovider_rest", "openstack", "opnsense", "opteamax", "optidata", "opusdns", "ovh", "pdns", "pleskxml", "pointhq", "porkbun", "poweradmin", "qc", "rackcorp", "rackspace", "rage4", "rcode0", "regru", "rltx", "scaleway", "schlundtech", "selectel", "selfhost", "servercow", "simply", "sitehost", "sotoon", "spaceship", "subreg", "technitium", "tele3", "tencent", "timeweb", "transip", "udr", "ultra", "unoeuro", "variomedia", "veesp", "vercel", "virakcloud", "volcengine", "vscale", "vultr", "websupport", "wedos", "west_cn", "world4you", "yandex360", "yc", "zilore", "zone", "zoneedit", "zonomi"] | None = ...,
        data: str | None = ...,
        disable: _Bool | None = ...,
        nodes: str | None = ...,
        validation_delay: int | None = ...,
    ) -> None: ...
    create = post

class ClusterAcmePluginsId:
    """[/cluster/acme/plugins/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/acme/plugins/{id})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        api: Literal["1984hosting", "acmedns", "acmeproxy", "active24", "ad", "ali", "alviy", "anx", "artfiles", "arubabusiness", "arvan", "aurora", "autodns", "aws", "azion", "azure", "baidu", "beget", "bh", "bhosted", "bookmyname", "bunny", "calrissia", "cdmon", "cf", "clouddns", "cloudns", "cn", "comlaude", "conoha", "constellix", "cpanel", "cpanel_uapi", "creoline", "curanet", "cyon", "czechia", "da", "ddnss", "desec", "df", "dgon", "dnsexit", "dnshome", "dnsimple", "dnsmint", "dnsservices", "doapi", "domeneshop", "dp", "dpi", "dreamhost", "duckdns", "durabledns", "dyn", "dynu", "dynv6", "easydns", "edgecenter", "edgedns", "efficientip", "eurodns", "euserv", "exoscale", "firestorm", "fornex", "freedns", "freemyip", "gandi_livedns", "gcloud", "gcore", "gd", "geoscaling", "glesys", "gname", "googledomains", "he", "he_ddns", "hestiacp", "hetznercloud", "hexonet", "hostingde", "hostinger", "hostup", "huaweicloud", "hw", "infoblox", "infoblox_uddi", "infomaniak", "internetbs", "inwx", "ionos", "ionos_cloud", "ipprojects", "ipv64", "ispconfig", "jd", "joker", "kappernet", "kas", "kinghost", "knot", "la", "laodc", "leaseweb", "level27", "lexicon", "limacity", "linode_v4", "loopia", "lua", "maradns", "me", "mgwm", "miab", "mijnhost", "misaka", "muumuu", "myapi", "mydevil", "mydnsjp", "myloc", "mythic_beasts", "namecheap", "namecom", "namesilo", "nanelo", "nederhost", "neodigit", "netcup", "netlify", "nexdns", "nic", "njalla", "nm", "nsd", "nsone", "nsupdate", "nw", "oci", "omglol", "one", "online", "openprovider", "openprovider_rest", "openstack", "opnsense", "opteamax", "optidata", "opusdns", "ovh", "pdns", "pleskxml", "pointhq", "porkbun", "poweradmin", "qc", "rackcorp", "rackspace", "rage4", "rcode0", "regru", "rltx", "scaleway", "schlundtech", "selectel", "selfhost", "servercow", "simply", "sitehost", "sotoon", "spaceship", "subreg", "technitium", "tele3", "tencent", "timeweb", "transip", "udr", "ultra", "unoeuro", "variomedia", "veesp", "vercel", "virakcloud", "volcengine", "vscale", "vultr", "websupport", "wedos", "west_cn", "world4you", "yandex360", "yc", "zilore", "zone", "zoneedit", "zonomi"] | None = ...,
        data: str | None = ...,
        delete: str | None = ...,
        digest: str | None = ...,
        disable: _Bool | None = ...,
        nodes: str | None = ...,
        validation_delay: int | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterAcmeTos:
    """[/cluster/acme/tos](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/acme/tos)"""

    async def get(
        self,
        *,
        directory: str | None = ...,
    ) -> str: ...

class ClusterBackup:
    """[/cluster/backup](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/backup)"""

    def __call__(self, id: str | int) -> ClusterBackupId: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        all: _Bool | None = ...,
        bwlimit: int | None = ...,
        comment: str | None = ...,
        compress: Literal["0", "1", "gzip", "lzo", "zstd"] | None = ...,
        dow: str | None = ...,
        dumpdir: str | None = ...,
        enabled: _Bool | None = ...,
        exclude: str | int | None = ...,
        exclude_path: list[str] | None = ...,
        fleecing: str | None = ...,
        id: str | None = ...,
        ionice: int | None = ...,
        lockwait: int | None = ...,
        mailnotification: Literal["always", "failure"] | None = ...,
        mailto: str | None = ...,
        mode: Literal["snapshot", "suspend", "stop"] | None = ...,
        node: str | None = ...,
        notes_template: str | None = ...,
        notification_mode: Literal["auto", "legacy-sendmail", "notification-system", "none"] | None = ...,
        pbs_change_detection_mode: Literal["legacy", "data", "metadata"] | None = ...,
        performance: str | None = ...,
        pigz: int | None = ...,
        pool: str | None = ...,
        protected: _Bool | None = ...,
        prune_backups: str | None = ...,
        quiet: _Bool | None = ...,
        remove: _Bool | None = ...,
        repeat_missed: _Bool | None = ...,
        schedule: str | None = ...,
        script: str | None = ...,
        starttime: str | None = ...,
        stdexcludes: _Bool | None = ...,
        stop: _Bool | None = ...,
        stopwait: int | None = ...,
        storage: str | None = ...,
        tmpdir: str | None = ...,
        vmid: str | int | None = ...,
        zstd: int | None = ...,
    ) -> None: ...
    create = post

class ClusterBackupInfo:
    """[/cluster/backup-info](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/backup-info)"""

    not_backed_up: ClusterBackupInfoNotBackedUp
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterBackupInfoNotBackedUp:
    """[/cluster/backup-info/not-backed-up](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/backup-info/not-backed-up)"""

    async def get(self) -> list[dict[str, Any]]: ...

class ClusterBackupId:
    """[/cluster/backup/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/backup/{id})"""

    included_volumes: ClusterBackupIdIncludedVolumes
    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        all: _Bool | None = ...,
        bwlimit: int | None = ...,
        comment: str | None = ...,
        compress: Literal["0", "1", "gzip", "lzo", "zstd"] | None = ...,
        delete: str | None = ...,
        dow: str | None = ...,
        dumpdir: str | None = ...,
        enabled: _Bool | None = ...,
        exclude: str | int | None = ...,
        exclude_path: list[str] | None = ...,
        fleecing: str | None = ...,
        ionice: int | None = ...,
        lockwait: int | None = ...,
        mailnotification: Literal["always", "failure"] | None = ...,
        mailto: str | None = ...,
        mode: Literal["snapshot", "suspend", "stop"] | None = ...,
        node: str | None = ...,
        notes_template: str | None = ...,
        notification_mode: Literal["auto", "legacy-sendmail", "notification-system", "none"] | None = ...,
        pbs_change_detection_mode: Literal["legacy", "data", "metadata"] | None = ...,
        performance: str | None = ...,
        pigz: int | None = ...,
        pool: str | None = ...,
        protected: _Bool | None = ...,
        prune_backups: str | None = ...,
        quiet: _Bool | None = ...,
        remove: _Bool | None = ...,
        repeat_missed: _Bool | None = ...,
        schedule: str | None = ...,
        script: str | None = ...,
        starttime: str | None = ...,
        stdexcludes: _Bool | None = ...,
        stop: _Bool | None = ...,
        stopwait: int | None = ...,
        storage: str | None = ...,
        tmpdir: str | None = ...,
        vmid: str | int | None = ...,
        zstd: int | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterBackupIdIncludedVolumes:
    """[/cluster/backup/{id}/included_volumes](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/backup/{id}/included_volumes)"""

    async def get(self) -> dict[str, Any]: ...

class ClusterBulkAction:
    """[/cluster/bulk-action](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/bulk-action)"""

    guest: ClusterBulkActionGuest
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterBulkActionGuest:
    """[/cluster/bulk-action/guest](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/bulk-action/guest)"""

    migrate: ClusterBulkActionGuestMigrate
    shutdown: ClusterBulkActionGuestShutdown
    start: ClusterBulkActionGuestStart
    suspend: ClusterBulkActionGuestSuspend
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterBulkActionGuestMigrate:
    """[/cluster/bulk-action/guest/migrate](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/bulk-action/guest/migrate)"""

    async def post(
        self,
        *,
        target: str,
        maxworkers: int | None = ...,
        online: _Bool | None = ...,
        vms: list[int] | None = ...,
        with_local_disks: _Bool | None = ...,
        **kwargs: Any,  # max-workers
    ) -> str: ...
    create = post

class ClusterBulkActionGuestShutdown:
    """[/cluster/bulk-action/guest/shutdown](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/bulk-action/guest/shutdown)"""

    async def post(
        self,
        *,
        force_stop: _Bool | None = ...,
        maxworkers: int | None = ...,
        timeout: int | None = ...,
        vms: list[int] | None = ...,
        **kwargs: Any,  # max-workers
    ) -> str: ...
    create = post

class ClusterBulkActionGuestStart:
    """[/cluster/bulk-action/guest/start](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/bulk-action/guest/start)"""

    async def post(
        self,
        *,
        maxworkers: int | None = ...,
        timeout: int | None = ...,
        vms: list[int] | None = ...,
        **kwargs: Any,  # max-workers
    ) -> str: ...
    create = post

class ClusterBulkActionGuestSuspend:
    """[/cluster/bulk-action/guest/suspend](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/bulk-action/guest/suspend)"""

    async def post(
        self,
        *,
        maxworkers: int | None = ...,
        statestorage: str | None = ...,
        to_disk: _Bool | None = ...,
        vms: list[int] | None = ...,
        **kwargs: Any,  # max-workers
    ) -> str: ...
    create = post

class ClusterCeph:
    """[/cluster/ceph](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ceph)"""

    flags: ClusterCephFlags
    health_mute: ClusterCephHealthMute
    metadata: ClusterCephMetadata
    restart_bulk: ClusterCephRestartBulk
    status: ClusterCephStatus
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterCephFlags:
    """[/cluster/ceph/flags](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ceph/flags)"""

    def __call__(self, flag: str | int) -> ClusterCephFlagsFlag: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def put(
        self,
        *,
        noautoscale: _Bool | None = ...,
        nobackfill: _Bool | None = ...,
        nodeep_scrub: _Bool | None = ...,
        nodown: _Bool | None = ...,
        noin: _Bool | None = ...,
        noout: _Bool | None = ...,
        norebalance: _Bool | None = ...,
        norecover: _Bool | None = ...,
        noscrub: _Bool | None = ...,
        notieragent: _Bool | None = ...,
        noup: _Bool | None = ...,
        pause: _Bool | None = ...,
    ) -> str: ...
    set = put

class ClusterCephFlagsFlag:
    """[/cluster/ceph/flags/{flag}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ceph/flags/{flag})"""

    async def get(self) -> int: ...
    async def put(
        self,
        *,
        value: _Bool,
    ) -> None: ...
    set = put

class ClusterCephHealthMute:
    """[/cluster/ceph/health-mute](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ceph/health-mute)"""

    def __call__(self, code: str | int) -> ClusterCephHealthMuteCode: ...
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterCephHealthMuteCode:
    """[/cluster/ceph/health-mute/{code}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ceph/health-mute/{code})"""

    async def put(
        self,
        *,
        value: _Bool,
        sticky: _Bool | None = ...,
        ttl: str | None = ...,
    ) -> None: ...
    set = put

class ClusterCephMetadata:
    """[/cluster/ceph/metadata](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ceph/metadata)"""

    async def get(
        self,
        *,
        scope: Literal["all", "versions"] | None = ...,
    ) -> dict[str, Any]: ...

class ClusterCephRestartBulk:
    """[/cluster/ceph/restart-bulk](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ceph/restart-bulk)"""

    async def post(
        self,
        *,
        service_type: Literal["mon", "mgr", "mds", "osd"],
        dry_run: _Bool | None = ...,
        force: _Bool | None = ...,
        only_outdated: _Bool | None = ...,
        timeout: int | None = ...,
    ) -> str: ...
    create = post

class ClusterCephStatus:
    """[/cluster/ceph/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ceph/status)"""

    async def get(self) -> dict[str, Any]: ...

class ClusterConfig:
    """[/cluster/config](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/config)"""

    apiversion: ClusterConfigApiversion
    join: ClusterConfigJoin
    nodes: ClusterConfigNodes
    qdevice: ClusterConfigQdevice
    totem: ClusterConfigTotem
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        clustername: str,
        nodeid: int | None = ...,
        token_coefficient: int | None = ...,
        votes: int | None = ...,
        **kwargs: Any,  # link[n]
    ) -> str: ...
    create = post

class ClusterConfigApiversion:
    """[/cluster/config/apiversion](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/config/apiversion)"""

    async def get(self) -> int: ...

class ClusterConfigJoin:
    """[/cluster/config/join](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/config/join)"""

    async def get(
        self,
        *,
        node: str | None = ...,
    ) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        fingerprint: str,
        hostname: str,
        password: str,
        force: _Bool | None = ...,
        nodeid: int | None = ...,
        votes: int | None = ...,
        **kwargs: Any,  # link[n]
    ) -> str: ...
    create = post

class ClusterConfigNodes:
    """[/cluster/config/nodes](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/config/nodes)"""

    def __call__(self, node: str | int) -> ClusterConfigNodesNode: ...
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterConfigNodesNode:
    """[/cluster/config/nodes/{node}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/config/nodes/{node})"""

    async def post(
        self,
        *,
        apiversion: int | None = ...,
        force: _Bool | None = ...,
        new_node_ip: str | None = ...,
        nodeid: int | None = ...,
        votes: int | None = ...,
        **kwargs: Any,  # link[n]
    ) -> dict[str, Any]: ...
    create = post
    async def delete(self) -> None: ...

class ClusterConfigQdevice:
    """[/cluster/config/qdevice](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/config/qdevice)"""

    async def get(self) -> dict[str, Any]: ...

class ClusterConfigTotem:
    """[/cluster/config/totem](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/config/totem)"""

    async def get(self) -> dict[str, Any]: ...

class ClusterFirewall:
    """[/cluster/firewall](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall)"""

    aliases: ClusterFirewallAliases
    groups: ClusterFirewallGroups
    ipset: ClusterFirewallIpset
    macros: ClusterFirewallMacros
    options: ClusterFirewallOptions
    refs: ClusterFirewallRefs
    rules: ClusterFirewallRules
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterFirewallAliases:
    """[/cluster/firewall/aliases](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/aliases)"""

    def __call__(self, name: str | int) -> ClusterFirewallAliasesName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        cidr: str,
        name: str,
        comment: str | None = ...,
    ) -> None: ...
    create = post

class ClusterFirewallAliasesName:
    """[/cluster/firewall/aliases/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/aliases/{name})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        cidr: str | None = ...,
        comment: str | None = ...,
        digest: str | None = ...,
        rename: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class ClusterFirewallGroups:
    """[/cluster/firewall/groups](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/groups)"""

    def __call__(self, group: str | int) -> ClusterFirewallGroupsGroup: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        group: str,
        comment: str | None = ...,
        digest: str | None = ...,
        rename: str | None = ...,
    ) -> None: ...
    create = post

class ClusterFirewallGroupsGroup:
    """[/cluster/firewall/groups/{group}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/groups/{group})"""

    def __call__(self, pos: str | int) -> ClusterFirewallGroupsGroupPos: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        action: str,
        type: Literal["in", "out", "forward", "group"],
        comment: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        pos: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
    ) -> None: ...
    create = post
    async def delete(self) -> None: ...

class ClusterFirewallGroupsGroupPos:
    """[/cluster/firewall/groups/{group}/{pos}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/groups/{group}/{pos})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        action: str | None = ...,
        comment: str | None = ...,
        delete: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        moveto: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
        type: Literal["in", "out", "forward", "group"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class ClusterFirewallIpset:
    """[/cluster/firewall/ipset](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/ipset)"""

    def __call__(self, name: str | int) -> ClusterFirewallIpsetName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        name: str,
        comment: str | None = ...,
        digest: str | None = ...,
        rename: str | None = ...,
    ) -> None: ...
    create = post

class ClusterFirewallIpsetName:
    """[/cluster/firewall/ipset/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/ipset/{name})"""

    def __call__(self, cidr: str | int) -> ClusterFirewallIpsetNameCidr: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        cidr: str,
        comment: str | None = ...,
        nomatch: _Bool | None = ...,
    ) -> None: ...
    create = post
    async def delete(
        self,
        *,
        force: _Bool | None = ...,
    ) -> None: ...

class ClusterFirewallIpsetNameCidr:
    """[/cluster/firewall/ipset/{name}/{cidr}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/ipset/{name}/{cidr})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        comment: str | None = ...,
        digest: str | None = ...,
        nomatch: _Bool | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class ClusterFirewallMacros:
    """[/cluster/firewall/macros](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/macros)"""

    async def get(self) -> list[dict[str, Any]]: ...

class ClusterFirewallOptions:
    """[/cluster/firewall/options](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/options)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        digest: str | None = ...,
        ebtables: _Bool | None = ...,
        enable: int | None = ...,
        log_ratelimit: str | None = ...,
        policy_forward: Literal["ACCEPT", "DROP"] | None = ...,
        policy_in: Literal["ACCEPT", "REJECT", "DROP"] | None = ...,
        policy_out: Literal["ACCEPT", "REJECT", "DROP"] | None = ...,
    ) -> None: ...
    set = put

class ClusterFirewallRefs:
    """[/cluster/firewall/refs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/refs)"""

    async def get(
        self,
        *,
        type: Literal["alias", "ipset"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class ClusterFirewallRules:
    """[/cluster/firewall/rules](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/rules)"""

    def __call__(self, pos: str | int) -> ClusterFirewallRulesPos: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        action: str,
        type: Literal["in", "out", "forward", "group"],
        comment: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        pos: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
    ) -> None: ...
    create = post

class ClusterFirewallRulesPos:
    """[/cluster/firewall/rules/{pos}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/firewall/rules/{pos})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        action: str | None = ...,
        comment: str | None = ...,
        delete: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        moveto: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
        type: Literal["in", "out", "forward", "group"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class ClusterHa:
    """[/cluster/ha](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha)"""

    groups: ClusterHaGroups
    resources: ClusterHaResources
    rules: ClusterHaRules
    status: ClusterHaStatus
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterHaGroups:
    """[/cluster/ha/groups](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/groups)"""

    def __call__(self, group: str | int) -> ClusterHaGroupsGroup: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        group: str,
        nodes: str,
        comment: str | None = ...,
        nofailback: _Bool | None = ...,
        restricted: _Bool | None = ...,
        type: Literal["group"] | None = ...,
    ) -> None: ...
    create = post

class ClusterHaGroupsGroup:
    """[/cluster/ha/groups/{group}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/groups/{group})"""

    async def get(self) -> Any: ...
    async def put(
        self,
        *,
        comment: str | None = ...,
        delete: str | None = ...,
        digest: str | None = ...,
        nodes: str | None = ...,
        nofailback: _Bool | None = ...,
        restricted: _Bool | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterHaResources:
    """[/cluster/ha/resources](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/resources)"""

    def __call__(self, sid: str | int) -> ClusterHaResourcesSid: ...
    async def get(
        self,
        *,
        type: Literal["ct", "vm"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        sid: str,
        auto_rebalance: _Bool | None = ...,
        comment: str | None = ...,
        failback: _Bool | None = ...,
        group: str | None = ...,
        max_relocate: int | None = ...,
        max_restart: int | None = ...,
        state: Literal["started", "stopped", "enabled", "disabled", "ignored"] | None = ...,
        type: Literal["ct", "vm"] | None = ...,
    ) -> None: ...
    create = post

class ClusterHaResourcesSid:
    """[/cluster/ha/resources/{sid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/resources/{sid})"""

    migrate: ClusterHaResourcesSidMigrate
    relocate: ClusterHaResourcesSidRelocate
    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        auto_rebalance: _Bool | None = ...,
        comment: str | None = ...,
        delete: str | None = ...,
        digest: str | None = ...,
        failback: _Bool | None = ...,
        group: str | None = ...,
        max_relocate: int | None = ...,
        max_restart: int | None = ...,
        state: Literal["started", "stopped", "enabled", "disabled", "ignored"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        purge: _Bool | None = ...,
    ) -> None: ...

class ClusterHaResourcesSidMigrate:
    """[/cluster/ha/resources/{sid}/migrate](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/resources/{sid}/migrate)"""

    async def post(
        self,
        *,
        node: str,
        skip_config_check: _Bool | None = ...,
        with_conntrack_state: _Bool | None = ...,
        resource_type: Literal["ct", "vm"] | None = ...,
    ) -> dict[str, Any]: ...
    create = post

class ClusterHaResourcesSidRelocate:
    """[/cluster/ha/resources/{sid}/relocate](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/resources/{sid}/relocate)"""

    async def post(
        self,
        *,
        node: str,
    ) -> dict[str, Any]: ...
    create = post

class ClusterHaRules:
    """[/cluster/ha/rules](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/rules)"""

    def __call__(self, rule: str | int) -> ClusterHaRulesRule: ...
    async def get(
        self,
        *,
        resource: str | None = ...,
        type: Literal["node-affinity", "resource-affinity"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        rule: str,
        resources: str,
        type: Literal["node-affinity", "resource-affinity"],
        affinity: Literal["negative", "positive"] | None = ...,
        comment: str | None = ...,
        disable: _Bool | None = ...,
        nodes: str | None = ...,
        strict: _Bool | None = ...,
    ) -> None: ...
    create = post

class ClusterHaRulesRule:
    """[/cluster/ha/rules/{rule}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/rules/{rule})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        digest: str | None = ...,
        affinity: Literal["negative", "positive"] | None = ...,
        comment: str | None = ...,
        disable: _Bool | None = ...,
        nodes: str | None = ...,
        resources: str | None = ...,
        strict: _Bool | None = ...,
        type: Literal["node-affinity", "resource-affinity"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterHaStatus:
    """[/cluster/ha/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/status)"""

    arm_ha: ClusterHaStatusArmHa
    current: ClusterHaStatusCurrent
    disarm_ha: ClusterHaStatusDisarmHa
    manager_status: ClusterHaStatusManagerStatus
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterHaStatusArmHa:
    """[/cluster/ha/status/arm-ha](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/status/arm-ha)"""

    async def post(self) -> None: ...
    create = post

class ClusterHaStatusCurrent:
    """[/cluster/ha/status/current](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/status/current)"""

    async def get(self) -> list[dict[str, Any]]: ...

class ClusterHaStatusDisarmHa:
    """[/cluster/ha/status/disarm-ha](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/status/disarm-ha)"""

    async def post(
        self,
        *,
        resource_mode: Literal["freeze", "ignore"],
    ) -> None: ...
    create = post

class ClusterHaStatusManagerStatus:
    """[/cluster/ha/status/manager_status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/ha/status/manager_status)"""

    async def get(self) -> dict[str, Any]: ...

class ClusterJobs:
    """[/cluster/jobs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/jobs)"""

    realm_sync: ClusterJobsRealmSync
    schedule_analyze: ClusterJobsScheduleAnalyze
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterJobsRealmSync:
    """[/cluster/jobs/realm-sync](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/jobs/realm-sync)"""

    def __call__(self, id: str | int) -> ClusterJobsRealmSyncId: ...
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterJobsRealmSyncId:
    """[/cluster/jobs/realm-sync/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/jobs/realm-sync/{id})"""

    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        schedule: str,
        comment: str | None = ...,
        enable_new: _Bool | None = ...,
        enabled: _Bool | None = ...,
        realm: str | None = ...,
        remove_vanished: str | None = ...,
        scope: Literal["users", "groups", "both"] | None = ...,
    ) -> None: ...
    create = post
    async def put(
        self,
        *,
        schedule: str,
        comment: str | None = ...,
        delete: str | None = ...,
        enable_new: _Bool | None = ...,
        enabled: _Bool | None = ...,
        remove_vanished: str | None = ...,
        scope: Literal["users", "groups", "both"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterJobsScheduleAnalyze:
    """[/cluster/jobs/schedule-analyze](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/jobs/schedule-analyze)"""

    async def get(
        self,
        *,
        schedule: str,
        iterations: int | None = ...,
        starttime: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class ClusterLog:
    """[/cluster/log](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/log)"""

    async def get(
        self,
        *,
        max: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class ClusterMapping:
    """[/cluster/mapping](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/mapping)"""

    dir: ClusterMappingDir
    pci: ClusterMappingPci
    usb: ClusterMappingUsb
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterMappingDir:
    """[/cluster/mapping/dir](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/mapping/dir)"""

    def __call__(self, id: str | int) -> ClusterMappingDirId: ...
    async def get(
        self,
        *,
        check_node: str | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        id: str,
        map: list[str],
        description: str | None = ...,
    ) -> None: ...
    create = post

class ClusterMappingDirId:
    """[/cluster/mapping/dir/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/mapping/dir/{id})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        description: str | None = ...,
        digest: str | None = ...,
        map: list[str] | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterMappingPci:
    """[/cluster/mapping/pci](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/mapping/pci)"""

    def __call__(self, id: str | int) -> ClusterMappingPciId: ...
    async def get(
        self,
        *,
        check_node: str | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        id: str,
        map: list[str],
        description: str | None = ...,
        live_migration_capable: _Bool | None = ...,
        mdev: _Bool | None = ...,
    ) -> None: ...
    create = post

class ClusterMappingPciId:
    """[/cluster/mapping/pci/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/mapping/pci/{id})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        description: str | None = ...,
        digest: str | None = ...,
        live_migration_capable: _Bool | None = ...,
        map: list[str] | None = ...,
        mdev: _Bool | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterMappingUsb:
    """[/cluster/mapping/usb](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/mapping/usb)"""

    def __call__(self, id: str | int) -> ClusterMappingUsbId: ...
    async def get(
        self,
        *,
        check_node: str | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        id: str,
        map: list[str],
        description: str | None = ...,
    ) -> None: ...
    create = post

class ClusterMappingUsbId:
    """[/cluster/mapping/usb/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/mapping/usb/{id})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        map: list[str],
        delete: str | None = ...,
        description: str | None = ...,
        digest: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterMetrics:
    """[/cluster/metrics](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/metrics)"""

    export: ClusterMetricsExport
    server: ClusterMetricsServer
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterMetricsExport:
    """[/cluster/metrics/export](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/metrics/export)"""

    async def get(
        self,
        *,
        history: _Bool | None = ...,
        local_only: _Bool | None = ...,
        node_list: str | None = ...,
        start_time: int | None = ...,
    ) -> dict[str, Any]: ...

class ClusterMetricsServer:
    """[/cluster/metrics/server](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/metrics/server)"""

    def __call__(self, id: str | int) -> ClusterMetricsServerId: ...
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterMetricsServerId:
    """[/cluster/metrics/server/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/metrics/server/{id})"""

    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        port: int,
        server: str,
        type: Literal["graphite", "influxdb", "opentelemetry"],
        api_path_prefix: str | None = ...,
        bucket: str | None = ...,
        disable: _Bool | None = ...,
        influxdbproto: Literal["udp", "http", "https"] | None = ...,
        max_body_size: int | None = ...,
        mtu: int | None = ...,
        organization: str | None = ...,
        otel_compression: Literal["none", "gzip"] | None = ...,
        otel_headers: str | None = ...,
        otel_max_body_size: int | None = ...,
        otel_path: str | None = ...,
        otel_protocol: Literal["http", "https"] | None = ...,
        otel_resource_attributes: str | None = ...,
        otel_timeout: int | None = ...,
        otel_verify_ssl: _Bool | None = ...,
        path: str | None = ...,
        proto: Literal["udp", "tcp"] | None = ...,
        timeout: int | None = ...,
        token: str | None = ...,
        verify_certificate: _Bool | None = ...,
    ) -> None: ...
    create = post
    async def put(
        self,
        *,
        port: int,
        server: str,
        api_path_prefix: str | None = ...,
        bucket: str | None = ...,
        delete: str | None = ...,
        digest: str | None = ...,
        disable: _Bool | None = ...,
        influxdbproto: Literal["udp", "http", "https"] | None = ...,
        max_body_size: int | None = ...,
        mtu: int | None = ...,
        organization: str | None = ...,
        otel_compression: Literal["none", "gzip"] | None = ...,
        otel_headers: str | None = ...,
        otel_max_body_size: int | None = ...,
        otel_path: str | None = ...,
        otel_protocol: Literal["http", "https"] | None = ...,
        otel_resource_attributes: str | None = ...,
        otel_timeout: int | None = ...,
        otel_verify_ssl: _Bool | None = ...,
        path: str | None = ...,
        proto: Literal["udp", "tcp"] | None = ...,
        timeout: int | None = ...,
        token: str | None = ...,
        verify_certificate: _Bool | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterMultipath:
    """[/cluster/multipath](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/multipath)"""

    overrides: ClusterMultipathOverrides
    wwid: ClusterMultipathWwid
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterMultipathOverrides:
    """[/cluster/multipath/overrides](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/multipath/overrides)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        digest: str | None = ...,
        overrides: str | None = ...,
    ) -> None: ...
    set = put

class ClusterMultipathWwid:
    """[/cluster/multipath/wwid](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/multipath/wwid)"""

    def __call__(self, wwid: str | int) -> ClusterMultipathWwidWwid: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        wwid: str,
        alias: str | None = ...,
        digest: str | None = ...,
        no_path_retry: str | None = ...,
        nodes: str | None = ...,
        paths_expected: int | None = ...,
    ) -> None: ...
    create = post

class ClusterMultipathWwidWwid:
    """[/cluster/multipath/wwid/{wwid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/multipath/wwid/{wwid})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        alias: str | None = ...,
        delete: str | None = ...,
        digest: str | None = ...,
        no_path_retry: str | None = ...,
        nodes: str | None = ...,
        paths_expected: int | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class ClusterNextid:
    """[/cluster/nextid](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/nextid)"""

    async def get(
        self,
        *,
        vmid: int | None = ...,
    ) -> int: ...

class ClusterNotifications:
    """[/cluster/notifications](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications)"""

    endpoints: ClusterNotificationsEndpoints
    matcher_field_values: ClusterNotificationsMatcherFieldValues
    matcher_fields: ClusterNotificationsMatcherFields
    matchers: ClusterNotificationsMatchers
    targets: ClusterNotificationsTargets
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterNotificationsEndpoints:
    """[/cluster/notifications/endpoints](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/endpoints)"""

    gotify: ClusterNotificationsEndpointsGotify
    sendmail: ClusterNotificationsEndpointsSendmail
    smtp: ClusterNotificationsEndpointsSmtp
    webhook: ClusterNotificationsEndpointsWebhook
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterNotificationsEndpointsGotify:
    """[/cluster/notifications/endpoints/gotify](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/endpoints/gotify)"""

    def __call__(self, name: str | int) -> ClusterNotificationsEndpointsGotifyName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        name: str,
        server: str,
        token: str,
        comment: str | None = ...,
        disable: _Bool | None = ...,
    ) -> None: ...
    create = post

class ClusterNotificationsEndpointsGotifyName:
    """[/cluster/notifications/endpoints/gotify/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/endpoints/gotify/{name})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        comment: str | None = ...,
        delete: list[str] | None = ...,
        digest: str | None = ...,
        disable: _Bool | None = ...,
        server: str | None = ...,
        token: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterNotificationsEndpointsSendmail:
    """[/cluster/notifications/endpoints/sendmail](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/endpoints/sendmail)"""

    def __call__(self, name: str | int) -> ClusterNotificationsEndpointsSendmailName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        name: str,
        author: str | None = ...,
        comment: str | None = ...,
        disable: _Bool | None = ...,
        from_address: str | None = ...,
        mailto: list[str] | None = ...,
        mailto_user: list[str] | None = ...,
    ) -> None: ...
    create = post

class ClusterNotificationsEndpointsSendmailName:
    """[/cluster/notifications/endpoints/sendmail/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/endpoints/sendmail/{name})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        author: str | None = ...,
        comment: str | None = ...,
        delete: list[str] | None = ...,
        digest: str | None = ...,
        disable: _Bool | None = ...,
        from_address: str | None = ...,
        mailto: list[str] | None = ...,
        mailto_user: list[str] | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterNotificationsEndpointsSmtp:
    """[/cluster/notifications/endpoints/smtp](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/endpoints/smtp)"""

    def __call__(self, name: str | int) -> ClusterNotificationsEndpointsSmtpName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        from_address: str,
        name: str,
        server: str,
        author: str | None = ...,
        comment: str | None = ...,
        disable: _Bool | None = ...,
        mailto: list[str] | None = ...,
        mailto_user: list[str] | None = ...,
        mode: Literal["insecure", "starttls", "tls"] | None = ...,
        password: str | None = ...,
        port: int | None = ...,
        username: str | None = ...,
    ) -> None: ...
    create = post

class ClusterNotificationsEndpointsSmtpName:
    """[/cluster/notifications/endpoints/smtp/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/endpoints/smtp/{name})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        author: str | None = ...,
        comment: str | None = ...,
        delete: list[str] | None = ...,
        digest: str | None = ...,
        disable: _Bool | None = ...,
        from_address: str | None = ...,
        mailto: list[str] | None = ...,
        mailto_user: list[str] | None = ...,
        mode: Literal["insecure", "starttls", "tls"] | None = ...,
        password: str | None = ...,
        port: int | None = ...,
        server: str | None = ...,
        username: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterNotificationsEndpointsWebhook:
    """[/cluster/notifications/endpoints/webhook](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/endpoints/webhook)"""

    def __call__(self, name: str | int) -> ClusterNotificationsEndpointsWebhookName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        method: Literal["post", "put", "get"],
        name: str,
        url: str,
        body: str | None = ...,
        comment: str | None = ...,
        disable: _Bool | None = ...,
        header: list[str] | None = ...,
        secret: list[str] | None = ...,
    ) -> None: ...
    create = post

class ClusterNotificationsEndpointsWebhookName:
    """[/cluster/notifications/endpoints/webhook/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/endpoints/webhook/{name})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        body: str | None = ...,
        comment: str | None = ...,
        delete: list[str] | None = ...,
        digest: str | None = ...,
        disable: _Bool | None = ...,
        header: list[str] | None = ...,
        method: Literal["post", "put", "get"] | None = ...,
        secret: list[str] | None = ...,
        url: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterNotificationsMatcherFieldValues:
    """[/cluster/notifications/matcher-field-values](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/matcher-field-values)"""

    async def get(self) -> list[dict[str, Any]]: ...

class ClusterNotificationsMatcherFields:
    """[/cluster/notifications/matcher-fields](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/matcher-fields)"""

    async def get(self) -> list[dict[str, Any]]: ...

class ClusterNotificationsMatchers:
    """[/cluster/notifications/matchers](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/matchers)"""

    def __call__(self, name: str | int) -> ClusterNotificationsMatchersName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        name: str,
        comment: str | None = ...,
        disable: _Bool | None = ...,
        expression: str | None = ...,
        invert_match: _Bool | None = ...,
        match_calendar: list[str] | None = ...,
        match_field: list[str] | None = ...,
        match_severity: list[str] | None = ...,
        mode: Literal["all", "any"] | None = ...,
        target: list[str] | None = ...,
    ) -> None: ...
    create = post

class ClusterNotificationsMatchersName:
    """[/cluster/notifications/matchers/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/matchers/{name})"""

    async def get(
        self,
        *,
        migrate_to_expression: _Bool | None = ...,
    ) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        comment: str | None = ...,
        delete: list[str] | None = ...,
        digest: str | None = ...,
        disable: _Bool | None = ...,
        expression: str | None = ...,
        invert_match: _Bool | None = ...,
        match_calendar: list[str] | None = ...,
        match_field: list[str] | None = ...,
        match_severity: list[str] | None = ...,
        mode: Literal["all", "any"] | None = ...,
        target: list[str] | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterNotificationsTargets:
    """[/cluster/notifications/targets](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/targets)"""

    def __call__(self, name: str | int) -> ClusterNotificationsTargetsName: ...
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterNotificationsTargetsName:
    """[/cluster/notifications/targets/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/targets/{name})"""

    test: ClusterNotificationsTargetsNameTest

class ClusterNotificationsTargetsNameTest:
    """[/cluster/notifications/targets/{name}/test](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/notifications/targets/{name}/test)"""

    async def post(self) -> None: ...
    create = post

class ClusterOptions:
    """[/cluster/options](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/options)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        bwlimit: str | None = ...,
        consent_text: str | None = ...,
        console: Literal["applet", "vv", "html5", "xtermjs"] | None = ...,
        crs: str | None = ...,
        delete: str | None = ...,
        description: str | None = ...,
        email_from: str | None = ...,
        fencing: Literal["watchdog", "hardware", "both"] | None = ...,
        ha: str | None = ...,
        http_proxy: str | None = ...,
        keyboard: Literal["de", "de-ch", "da", "en-gb", "en-us", "es", "fi", "fr", "fr-be", "fr-ca", "fr-ch", "hu", "is", "it", "ja", "lt", "mk", "nl", "no", "pl", "pt", "pt-br", "sv", "sl", "tr"] | None = ...,
        language: Literal["ar", "ca", "da", "de", "en", "es", "eu", "fa", "fr", "hr", "he", "it", "ja", "ka", "kr", "nb", "nl", "nn", "pl", "pt_BR", "ru", "sl", "sv", "tr", "ukr", "zh_CN", "zh_TW"] | None = ...,
        location: str | None = ...,
        mac_prefix: str | None = ...,
        max_workers: int | None = ...,
        migration: str | None = ...,
        migration_unsecure: _Bool | None = ...,
        next_id: str | None = ...,
        notify: str | None = ...,
        registered_tags: str | None = ...,
        replication: str | None = ...,
        tag_style: str | None = ...,
        token_policy: str | None = ...,
        u2f: str | None = ...,
        user_tag_access: str | None = ...,
        webauthn: str | None = ...,
    ) -> None: ...
    set = put

class ClusterQemu:
    """[/cluster/qemu](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/qemu)"""

    cpu_flags: ClusterQemuCpuFlags
    custom_cpu_models: ClusterQemuCustomCpuModels
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterQemuCpuFlags:
    """[/cluster/qemu/cpu-flags](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/qemu/cpu-flags)"""

    async def get(
        self,
        *,
        accel: Literal["kvm", "tcg"] | None = ...,
        arch: Literal["x86_64", "aarch64"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class ClusterQemuCustomCpuModels:
    """[/cluster/qemu/custom-cpu-models](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/qemu/custom-cpu-models)"""

    def __call__(self, cputype: str | int) -> ClusterQemuCustomCpuModelsCputype: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        cputype: str,
        reported_model: Literal["486", "a64fx", "athlon", "Broadwell", "Broadwell-IBRS", "Broadwell-noTSX", "Broadwell-noTSX-IBRS", "Cascadelake-Server", "Cascadelake-Server-noTSX", "Cascadelake-Server-v2", "Cascadelake-Server-v4", "Cascadelake-Server-v5", "Cascadelake-Server-v6", "Cascadelake-Server-v7", "ClearwaterForest", "ClearwaterForest-v2", "ClearwaterForest-v3", "ClearwaterForest-v4", "Conroe", "Cooperlake", "Cooperlake-v2", "core2duo", "coreduo", "cortex-a35", "cortex-a53", "cortex-a55", "cortex-a57", "cortex-a710", "cortex-a72", "cortex-a76", "cortex-a78ae", "DiamondRapids", "DiamondRapids-v2", "EPYC", "EPYC-Genoa", "EPYC-Genoa-v2", "EPYC-Genoa-v3", "EPYC-IBPB", "EPYC-Milan", "EPYC-Milan-v2", "EPYC-Milan-v3", "EPYC-Milan-v4", "EPYC-Rome", "EPYC-Rome-v2", "EPYC-Rome-v3", "EPYC-Rome-v4", "EPYC-Rome-v5", "EPYC-Turin", "EPYC-Turin-v2", "EPYC-v3", "EPYC-v4", "EPYC-v5", "GraniteRapids", "GraniteRapids-v2", "GraniteRapids-v3", "GraniteRapids-v4", "GraniteRapids-v5", "GraniteRapids-v6", "GraniteRapids-v7", "Haswell", "Haswell-IBRS", "Haswell-noTSX", "Haswell-noTSX-IBRS", "host", "Icelake-Client", "Icelake-Client-noTSX", "Icelake-Server", "Icelake-Server-noTSX", "Icelake-Server-v3", "Icelake-Server-v4", "Icelake-Server-v5", "Icelake-Server-v6", "Icelake-Server-v7", "Icelake-Server-v8", "Icelake-Server-v9", "IvyBridge", "IvyBridge-IBRS", "KnightsMill", "kvm32", "kvm64", "max", "Nehalem", "Nehalem-IBRS", "neoverse-n1", "neoverse-n2", "neoverse-v1", "Opteron_G1", "Opteron_G2", "Opteron_G3", "Opteron_G4", "Opteron_G5", "Penryn", "pentium", "pentium2", "pentium3", "phenom", "qemu32", "qemu64", "SandyBridge", "SandyBridge-IBRS", "SapphireRapids", "SapphireRapids-v2", "SapphireRapids-v3", "SapphireRapids-v4", "SapphireRapids-v5", "SapphireRapids-v6", "SapphireRapids-v7", "SapphireRapids-v8", "SierraForest", "SierraForest-v2", "SierraForest-v3", "SierraForest-v4", "SierraForest-v5", "SierraForest-v6", "Skylake-Client", "Skylake-Client-IBRS", "Skylake-Client-noTSX-IBRS", "Skylake-Client-v4", "Skylake-Server", "Skylake-Server-IBRS", "Skylake-Server-noTSX-IBRS", "Skylake-Server-v4", "Skylake-Server-v5", "Skylake-Server-v6", "Westmere", "Westmere-IBRS"],
        flags: str | None = ...,
        guest_phys_bits: int | None = ...,
        hidden: _Bool | None = ...,
        hv_vendor_id: str | None = ...,
        level: int | None = ...,
        phys_bits: str | None = ...,
    ) -> None: ...
    create = post

class ClusterQemuCustomCpuModelsCputype:
    """[/cluster/qemu/custom-cpu-models/{cputype}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/qemu/custom-cpu-models/{cputype})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        digest: str | None = ...,
        flags: str | None = ...,
        guest_phys_bits: int | None = ...,
        hidden: _Bool | None = ...,
        hv_vendor_id: str | None = ...,
        level: int | None = ...,
        phys_bits: str | None = ...,
        reported_model: Literal["486", "a64fx", "athlon", "Broadwell", "Broadwell-IBRS", "Broadwell-noTSX", "Broadwell-noTSX-IBRS", "Cascadelake-Server", "Cascadelake-Server-noTSX", "Cascadelake-Server-v2", "Cascadelake-Server-v4", "Cascadelake-Server-v5", "Cascadelake-Server-v6", "Cascadelake-Server-v7", "ClearwaterForest", "ClearwaterForest-v2", "ClearwaterForest-v3", "ClearwaterForest-v4", "Conroe", "Cooperlake", "Cooperlake-v2", "core2duo", "coreduo", "cortex-a35", "cortex-a53", "cortex-a55", "cortex-a57", "cortex-a710", "cortex-a72", "cortex-a76", "cortex-a78ae", "DiamondRapids", "DiamondRapids-v2", "EPYC", "EPYC-Genoa", "EPYC-Genoa-v2", "EPYC-Genoa-v3", "EPYC-IBPB", "EPYC-Milan", "EPYC-Milan-v2", "EPYC-Milan-v3", "EPYC-Milan-v4", "EPYC-Rome", "EPYC-Rome-v2", "EPYC-Rome-v3", "EPYC-Rome-v4", "EPYC-Rome-v5", "EPYC-Turin", "EPYC-Turin-v2", "EPYC-v3", "EPYC-v4", "EPYC-v5", "GraniteRapids", "GraniteRapids-v2", "GraniteRapids-v3", "GraniteRapids-v4", "GraniteRapids-v5", "GraniteRapids-v6", "GraniteRapids-v7", "Haswell", "Haswell-IBRS", "Haswell-noTSX", "Haswell-noTSX-IBRS", "host", "Icelake-Client", "Icelake-Client-noTSX", "Icelake-Server", "Icelake-Server-noTSX", "Icelake-Server-v3", "Icelake-Server-v4", "Icelake-Server-v5", "Icelake-Server-v6", "Icelake-Server-v7", "Icelake-Server-v8", "Icelake-Server-v9", "IvyBridge", "IvyBridge-IBRS", "KnightsMill", "kvm32", "kvm64", "max", "Nehalem", "Nehalem-IBRS", "neoverse-n1", "neoverse-n2", "neoverse-v1", "Opteron_G1", "Opteron_G2", "Opteron_G3", "Opteron_G4", "Opteron_G5", "Penryn", "pentium", "pentium2", "pentium3", "phenom", "qemu32", "qemu64", "SandyBridge", "SandyBridge-IBRS", "SapphireRapids", "SapphireRapids-v2", "SapphireRapids-v3", "SapphireRapids-v4", "SapphireRapids-v5", "SapphireRapids-v6", "SapphireRapids-v7", "SapphireRapids-v8", "SierraForest", "SierraForest-v2", "SierraForest-v3", "SierraForest-v4", "SierraForest-v5", "SierraForest-v6", "Skylake-Client", "Skylake-Client-IBRS", "Skylake-Client-noTSX-IBRS", "Skylake-Client-v4", "Skylake-Server", "Skylake-Server-IBRS", "Skylake-Server-noTSX-IBRS", "Skylake-Server-v4", "Skylake-Server-v5", "Skylake-Server-v6", "Westmere", "Westmere-IBRS"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterReplication:
    """[/cluster/replication](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/replication)"""

    def __call__(self, id: str | int) -> ClusterReplicationId: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        id: str,
        target: str,
        type: Literal["local"],
        comment: str | None = ...,
        disable: _Bool | None = ...,
        rate: float | None = ...,
        remove_job: Literal["local", "full"] | None = ...,
        schedule: str | None = ...,
        skip_freeze_fs: _Bool | None = ...,
        source: str | None = ...,
    ) -> None: ...
    create = post

class ClusterReplicationId:
    """[/cluster/replication/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/replication/{id})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        comment: str | None = ...,
        delete: str | None = ...,
        digest: str | None = ...,
        disable: _Bool | None = ...,
        rate: float | None = ...,
        remove_job: Literal["local", "full"] | None = ...,
        schedule: str | None = ...,
        skip_freeze_fs: _Bool | None = ...,
        source: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        force: _Bool | None = ...,
        keep: _Bool | None = ...,
    ) -> None: ...

class ClusterResources:
    """[/cluster/resources](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/resources)"""

    async def get(
        self,
        *,
        type: Literal["vm", "storage", "node", "sdn"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class ClusterSan:
    """[/cluster/san](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/san)"""

    status: ClusterSanStatus
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterSanStatus:
    """[/cluster/san/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/san/status)"""

    async def get(self) -> dict[str, Any]: ...

class ClusterSdn:
    """[/cluster/sdn](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn)"""

    controllers: ClusterSdnControllers
    dns: ClusterSdnDns
    dry_run: ClusterSdnDryRun
    fabrics: ClusterSdnFabrics
    ipams: ClusterSdnIpams
    lock: ClusterSdnLock
    prefix_lists: ClusterSdnPrefixLists
    rollback: ClusterSdnRollback
    route_maps: ClusterSdnRouteMaps
    vnets: ClusterSdnVnets
    zones: ClusterSdnZones
    async def get(self) -> list[dict[str, Any]]: ...
    async def put(
        self,
        *,
        lock_token: str | None = ...,
        release_lock: _Bool | None = ...,
    ) -> str: ...
    set = put

class ClusterSdnControllers:
    """[/cluster/sdn/controllers](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/controllers)"""

    def __call__(self, controller: str | int) -> ClusterSdnControllersController: ...
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
        type: Literal["bgp", "evpn", "faucet", "isis"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        controller: str,
        type: Literal["bgp", "evpn", "faucet", "isis"],
        asn: int | None = ...,
        bgp_mode: Literal["auto", "external", "internal"] | None = ...,
        bgp_multipath_as_path_relax: _Bool | None = ...,
        ebgp: _Bool | None = ...,
        ebgp_multihop: int | None = ...,
        fabric: str | None = ...,
        isis_domain: str | None = ...,
        isis_ifaces: str | None = ...,
        isis_net: str | None = ...,
        lock_token: str | None = ...,
        loopback: str | None = ...,
        node: str | None = ...,
        nodes: str | None = ...,
        peer_group_name: str | None = ...,
        peers: str | None = ...,
        route_map_in: str | None = ...,
        route_map_out: str | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnControllersController:
    """[/cluster/sdn/controllers/{controller}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/controllers/{controller})"""

    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> Any: ...
    async def put(
        self,
        *,
        asn: int | None = ...,
        bgp_mode: Literal["auto", "external", "internal"] | None = ...,
        bgp_multipath_as_path_relax: _Bool | None = ...,
        delete: str | None = ...,
        digest: str | None = ...,
        ebgp: _Bool | None = ...,
        ebgp_multihop: int | None = ...,
        fabric: str | None = ...,
        isis_domain: str | None = ...,
        isis_ifaces: str | None = ...,
        isis_net: str | None = ...,
        lock_token: str | None = ...,
        loopback: str | None = ...,
        node: str | None = ...,
        nodes: str | None = ...,
        peer_group_name: str | None = ...,
        peers: str | None = ...,
        route_map_in: str | None = ...,
        route_map_out: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterSdnDns:
    """[/cluster/sdn/dns](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/dns)"""

    def __call__(self, dns: str | int) -> ClusterSdnDnsDns: ...
    async def get(
        self,
        *,
        type: Literal["powerdns"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        dns: str,
        key: str,
        type: Literal["powerdns"],
        url: str,
        fingerprint: str | None = ...,
        lock_token: str | None = ...,
        reversemaskv6: int | None = ...,
        reversev6mask: int | None = ...,
        ttl: int | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnDnsDns:
    """[/cluster/sdn/dns/{dns}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/dns/{dns})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        digest: str | None = ...,
        fingerprint: str | None = ...,
        key: str | None = ...,
        lock_token: str | None = ...,
        reversemaskv6: int | None = ...,
        ttl: int | None = ...,
        url: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterSdnDryRun:
    """[/cluster/sdn/dry-run](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/dry-run)"""

    async def get(
        self,
        *,
        node: str,
    ) -> dict[str, Any]: ...

class ClusterSdnFabrics:
    """[/cluster/sdn/fabrics](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/fabrics)"""

    all: ClusterSdnFabricsAll
    fabric: ClusterSdnFabricsFabric
    node: ClusterSdnFabricsNode
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterSdnFabricsAll:
    """[/cluster/sdn/fabrics/all](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/fabrics/all)"""

    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> dict[str, Any]: ...

class ClusterSdnFabricsFabric:
    """[/cluster/sdn/fabrics/fabric](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/fabrics/fabric)"""

    def __call__(self, id: str | int) -> ClusterSdnFabricsFabricId: ...
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        id: str,
        protocol: Literal["openfabric", "ospf", "wireguard", "bgp"],
        redistribute: list[Any],
        area: str | None = ...,
        csnp_interval: float | None = ...,
        digest: str | None = ...,
        hello_interval: float | None = ...,
        ip6_prefix: str | None = ...,
        ip_prefix: str | None = ...,
        lock_token: str | None = ...,
        persistent_keepalive: float | None = ...,
        route_filter: str | None = ...,
        zone: str | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnFabricsFabricId:
    """[/cluster/sdn/fabrics/fabric/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/fabrics/fabric/{id})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: list[Any],
        protocol: Literal["openfabric", "ospf", "wireguard", "bgp"],
        redistribute: list[Any],
        area: str | None = ...,
        csnp_interval: float | None = ...,
        digest: str | None = ...,
        hello_interval: float | None = ...,
        ip6_prefix: str | None = ...,
        ip_prefix: str | None = ...,
        lock_token: str | None = ...,
        persistent_keepalive: float | None = ...,
        route_filter: str | None = ...,
        zone: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterSdnFabricsNode:
    """[/cluster/sdn/fabrics/node](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/fabrics/node)"""

    def __call__(self, fabric_id: str | int) -> ClusterSdnFabricsNodeFabricId: ...
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...

class ClusterSdnFabricsNodeFabricId:
    """[/cluster/sdn/fabrics/node/{fabric_id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/fabrics/node/{fabric_id})"""

    def __call__(self, node_id: str | int) -> ClusterSdnFabricsNodeFabricIdNodeId: ...
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        interfaces: list[Any],
        node_id: str,
        protocol: Literal["openfabric", "ospf", "wireguard", "bgp"],
        allowed_ips: list[str] | None = ...,
        digest: str | None = ...,
        endpoint: str | None = ...,
        ip: str | None = ...,
        ip6: str | None = ...,
        lock_token: str | None = ...,
        peers: list[str] | None = ...,
        public_key: str | None = ...,
        role: Literal["internal", "external"] | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnFabricsNodeFabricIdNodeId:
    """[/cluster/sdn/fabrics/node/{fabric_id}/{node_id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/fabrics/node/{fabric_id}/{node_id})"""

    async def get(self) -> Any: ...
    async def put(
        self,
        *,
        delete: list[Any],
        interfaces: list[Any],
        protocol: Literal["openfabric", "ospf", "wireguard", "bgp"],
        allowed_ips: list[str] | None = ...,
        digest: str | None = ...,
        endpoint: str | None = ...,
        ip: str | None = ...,
        ip6: str | None = ...,
        lock_token: str | None = ...,
        peers: list[str] | None = ...,
        public_key: str | None = ...,
        role: Literal["internal", "external"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class ClusterSdnIpams:
    """[/cluster/sdn/ipams](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/ipams)"""

    def __call__(self, ipam: str | int) -> ClusterSdnIpamsIpam: ...
    async def get(
        self,
        *,
        type: Literal["netbox", "phpipam", "pve"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        ipam: str,
        type: Literal["netbox", "phpipam", "pve"],
        fingerprint: str | None = ...,
        lock_token: str | None = ...,
        section: int | None = ...,
        token: str | None = ...,
        url: str | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnIpamsIpam:
    """[/cluster/sdn/ipams/{ipam}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/ipams/{ipam})"""

    status: ClusterSdnIpamsIpamStatus
    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        digest: str | None = ...,
        fingerprint: str | None = ...,
        lock_token: str | None = ...,
        section: int | None = ...,
        token: str | None = ...,
        url: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterSdnIpamsIpamStatus:
    """[/cluster/sdn/ipams/{ipam}/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/ipams/{ipam}/status)"""

    async def get(self) -> list[Any]: ...

class ClusterSdnLock:
    """[/cluster/sdn/lock](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/lock)"""

    async def post(
        self,
        *,
        allow_pending: _Bool | None = ...,
    ) -> str: ...
    create = post
    async def delete(
        self,
        *,
        force: _Bool | None = ...,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterSdnPrefixLists:
    """[/cluster/sdn/prefix-lists](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/prefix-lists)"""

    def __call__(self, id: str | int) -> ClusterSdnPrefixListsId: ...
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
        verbose: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        id: str,
        digest: str | None = ...,
        entries: list[str] | None = ...,
        lock_token: str | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnPrefixListsId:
    """[/cluster/sdn/prefix-lists/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/prefix-lists/{id})"""

    entries: ClusterSdnPrefixListsIdEntries
    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: list[Literal["entries"]] | None = ...,
        digest: str | None = ...,
        entries: list[str] | None = ...,
        lock_token: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterSdnPrefixListsIdEntries:
    """[/cluster/sdn/prefix-lists/{id}/entries](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/prefix-lists/{id}/entries)"""

    def __call__(self, url_seq: str | int) -> ClusterSdnPrefixListsIdEntriesUrlSeq: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        action: Literal["permit", "deny"],
        prefix: str,
        ge: int | None = ...,
        le: int | None = ...,
        lock_token: str | None = ...,
        seq: int | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnPrefixListsIdEntriesUrlSeq:
    """[/cluster/sdn/prefix-lists/{id}/entries/{url_seq}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/prefix-lists/{id}/entries/{url_seq})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        action: Literal["permit", "deny"] | None = ...,
        delete: list[Literal["le", "ge", "seq"]] | None = ...,
        digest: str | None = ...,
        ge: int | None = ...,
        le: int | None = ...,
        lock_token: str | None = ...,
        prefix: str | None = ...,
        seq: int | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterSdnRollback:
    """[/cluster/sdn/rollback](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/rollback)"""

    async def post(
        self,
        *,
        lock_token: str | None = ...,
        release_lock: _Bool | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnRouteMaps:
    """[/cluster/sdn/route-maps](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/route-maps)"""

    entries: ClusterSdnRouteMapsEntries
    async def get(
        self,
        *,
        running: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...

class ClusterSdnRouteMapsEntries:
    """[/cluster/sdn/route-maps/entries](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/route-maps/entries)"""

    def __call__(self, route_map_id: str | int) -> ClusterSdnRouteMapsEntriesRouteMapId: ...
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        action: Literal["permit", "deny"],
        order: int,
        route_map_id: str,
        call: str | None = ...,
        digest: str | None = ...,
        exit_action: str | None = ...,
        lock_token: str | None = ...,
        match: list[str] | None = ...,
        set: list[str] | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnRouteMapsEntriesRouteMapId:
    """[/cluster/sdn/route-maps/entries/{route-map-id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/route-maps/entries/{route-map-id})"""

    entry: ClusterSdnRouteMapsEntriesRouteMapIdEntry
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...

class ClusterSdnRouteMapsEntriesRouteMapIdEntry:
    """[/cluster/sdn/route-maps/entries/{route-map-id}/entry](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/route-maps/entries/{route-map-id}/entry)"""

    def __call__(self, order: str | int) -> ClusterSdnRouteMapsEntriesRouteMapIdEntryOrder: ...

class ClusterSdnRouteMapsEntriesRouteMapIdEntryOrder:
    """[/cluster/sdn/route-maps/entries/{route-map-id}/entry/{order}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/route-maps/entries/{route-map-id}/entry/{order})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        action: Literal["permit", "deny"] | None = ...,
        call: str | None = ...,
        delete: list[Literal["set", "match", "call", "exit-action"]] | None = ...,
        digest: str | None = ...,
        exit_action: str | None = ...,
        lock_token: str | None = ...,
        match: list[str] | None = ...,
        set: list[str] | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterSdnVnets:
    """[/cluster/sdn/vnets](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/vnets)"""

    def __call__(self, vnet: str | int) -> ClusterSdnVnetsVnet: ...
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        vnet: str,
        zone: str,
        alias: str | None = ...,
        isolate_ports: _Bool | None = ...,
        lock_token: str | None = ...,
        tag: int | None = ...,
        type: Literal["vnet"] | None = ...,
        vlanaware: _Bool | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnVnetsVnet:
    """[/cluster/sdn/vnets/{vnet}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/vnets/{vnet})"""

    firewall: ClusterSdnVnetsVnetFirewall
    ips: ClusterSdnVnetsVnetIps
    subnets: ClusterSdnVnetsVnetSubnets
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> Any: ...
    async def put(
        self,
        *,
        alias: str | None = ...,
        delete: str | None = ...,
        digest: str | None = ...,
        isolate_ports: _Bool | None = ...,
        lock_token: str | None = ...,
        tag: int | None = ...,
        vlanaware: _Bool | None = ...,
        zone: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterSdnVnetsVnetFirewall:
    """[/cluster/sdn/vnets/{vnet}/firewall](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/vnets/{vnet}/firewall)"""

    options: ClusterSdnVnetsVnetFirewallOptions
    rules: ClusterSdnVnetsVnetFirewallRules
    async def get(self) -> list[dict[str, Any]]: ...

class ClusterSdnVnetsVnetFirewallOptions:
    """[/cluster/sdn/vnets/{vnet}/firewall/options](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/vnets/{vnet}/firewall/options)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        digest: str | None = ...,
        enable: _Bool | None = ...,
        log_level_forward: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        policy_forward: Literal["ACCEPT", "DROP"] | None = ...,
    ) -> None: ...
    set = put

class ClusterSdnVnetsVnetFirewallRules:
    """[/cluster/sdn/vnets/{vnet}/firewall/rules](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/vnets/{vnet}/firewall/rules)"""

    def __call__(self, pos: str | int) -> ClusterSdnVnetsVnetFirewallRulesPos: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        action: str,
        type: Literal["in", "out", "forward", "group"],
        comment: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        pos: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnVnetsVnetFirewallRulesPos:
    """[/cluster/sdn/vnets/{vnet}/firewall/rules/{pos}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/vnets/{vnet}/firewall/rules/{pos})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        action: str | None = ...,
        comment: str | None = ...,
        delete: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        moveto: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
        type: Literal["in", "out", "forward", "group"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class ClusterSdnVnetsVnetIps:
    """[/cluster/sdn/vnets/{vnet}/ips](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/vnets/{vnet}/ips)"""

    async def post(
        self,
        *,
        ip: str,
        mac: str | None = ...,
        zone: str | None = ...,
    ) -> None: ...
    create = post
    async def put(
        self,
        *,
        ip: str,
        mac: str | None = ...,
        vmid: int | None = ...,
        zone: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        ip: str,
        mac: str | None = ...,
        zone: str | None = ...,
    ) -> None: ...

class ClusterSdnVnetsVnetSubnets:
    """[/cluster/sdn/vnets/{vnet}/subnets](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/vnets/{vnet}/subnets)"""

    def __call__(self, subnet: str | int) -> ClusterSdnVnetsVnetSubnetsSubnet: ...
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        subnet: str,
        type: Literal["subnet"],
        dhcp_dns_server: str | None = ...,
        dhcp_range: list[str] | None = ...,
        dnszoneprefix: str | None = ...,
        gateway: str | None = ...,
        lock_token: str | None = ...,
        snat: _Bool | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnVnetsVnetSubnetsSubnet:
    """[/cluster/sdn/vnets/{vnet}/subnets/{subnet}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/vnets/{vnet}/subnets/{subnet})"""

    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        dhcp_dns_server: str | None = ...,
        dhcp_range: list[str] | None = ...,
        digest: str | None = ...,
        dnszoneprefix: str | None = ...,
        gateway: str | None = ...,
        lock_token: str | None = ...,
        snat: _Bool | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterSdnZones:
    """[/cluster/sdn/zones](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/zones)"""

    def __call__(self, zone: str | int) -> ClusterSdnZonesZone: ...
    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
        type: Literal["evpn", "faucet", "qinq", "simple", "vlan", "vxlan"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        type: Literal["evpn", "faucet", "qinq", "simple", "vlan", "vxlan"],
        zone: str,
        advertise_subnets: _Bool | None = ...,
        bridge: str | None = ...,
        bridge_disable_mac_learning: _Bool | None = ...,
        controller: str | None = ...,
        ct_zone: int | None = ...,
        dedicated_vrf: _Bool | None = ...,
        dhcp: Literal["dnsmasq"] | None = ...,
        disable_arp_nd_suppression: _Bool | None = ...,
        dns: str | None = ...,
        dnszone: str | None = ...,
        dp_id: int | None = ...,
        exitnodes: str | None = ...,
        exitnodes_local_routing: _Bool | None = ...,
        exitnodes_primary: str | None = ...,
        fabric: str | None = ...,
        ipam: str | None = ...,
        lock_token: str | None = ...,
        mac: str | None = ...,
        mtu: int | None = ...,
        nodes: str | None = ...,
        peers: str | None = ...,
        reversedns: str | None = ...,
        route: list[str] | None = ...,
        rt_import: str | None = ...,
        secondary_controllers: list[str] | None = ...,
        tag: int | None = ...,
        vlan_protocol: Literal["802.1q", "802.1ad"] | None = ...,
        vrf_vxlan: int | None = ...,
        vxlan_port: int | None = ...,
    ) -> None: ...
    create = post

class ClusterSdnZonesZone:
    """[/cluster/sdn/zones/{zone}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/sdn/zones/{zone})"""

    async def get(
        self,
        *,
        pending: _Bool | None = ...,
        running: _Bool | None = ...,
    ) -> Any: ...
    async def put(
        self,
        *,
        advertise_subnets: _Bool | None = ...,
        bridge: str | None = ...,
        bridge_disable_mac_learning: _Bool | None = ...,
        controller: str | None = ...,
        ct_zone: int | None = ...,
        dedicated_vrf: _Bool | None = ...,
        delete: str | None = ...,
        dhcp: Literal["dnsmasq"] | None = ...,
        digest: str | None = ...,
        disable_arp_nd_suppression: _Bool | None = ...,
        dns: str | None = ...,
        dnszone: str | None = ...,
        dp_id: int | None = ...,
        exitnodes: str | None = ...,
        exitnodes_local_routing: _Bool | None = ...,
        exitnodes_primary: str | None = ...,
        fabric: str | None = ...,
        ipam: str | None = ...,
        lock_token: str | None = ...,
        mac: str | None = ...,
        mtu: int | None = ...,
        nodes: str | None = ...,
        peers: str | None = ...,
        reversedns: str | None = ...,
        route: list[str] | None = ...,
        rt_import: str | None = ...,
        secondary_controllers: list[str] | None = ...,
        tag: int | None = ...,
        vlan_protocol: Literal["802.1q", "802.1ad"] | None = ...,
        vrf_vxlan: int | None = ...,
        vxlan_port: int | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        lock_token: str | None = ...,
    ) -> None: ...

class ClusterStatus:
    """[/cluster/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/status)"""

    async def get(self) -> list[dict[str, Any]]: ...

class ClusterTasks:
    """[/cluster/tasks](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/cluster/tasks)"""

    async def get(self) -> list[dict[str, Any]]: ...

class Nodes:
    """[/nodes](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes)"""

    def __call__(self, node: str | int) -> NodesNode: ...
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNode:
    """[/nodes/{node}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node})"""

    access_log: NodesNodeAccessLog
    aplinfo: NodesNodeAplinfo
    apt: NodesNodeApt
    capabilities: NodesNodeCapabilities
    ceph: NodesNodeCeph
    certificates: NodesNodeCertificates
    config: NodesNodeConfig
    disks: NodesNodeDisks
    dns: NodesNodeDns
    execute: NodesNodeExecute
    firewall: NodesNodeFirewall
    hardware: NodesNodeHardware
    hosts: NodesNodeHosts
    journal: NodesNodeJournal
    lxc: NodesNodeLxc
    maintenance: NodesNodeMaintenance
    migrateall: NodesNodeMigrateall
    netstat: NodesNodeNetstat
    network: NodesNodeNetwork
    qemu: NodesNodeQemu
    query_oci_repo_tags: NodesNodeQueryOciRepoTags
    query_url_metadata: NodesNodeQueryUrlMetadata
    replication: NodesNodeReplication
    report: NodesNodeReport
    rrd: NodesNodeRrd
    rrddata: NodesNodeRrddata
    san: NodesNodeSan
    scan: NodesNodeScan
    sdn: NodesNodeSdn
    services: NodesNodeServices
    spiceshell: NodesNodeSpiceshell
    startall: NodesNodeStartall
    status: NodesNodeStatus
    stopall: NodesNodeStopall
    storage: NodesNodeStorage
    subscription: NodesNodeSubscription
    suspendall: NodesNodeSuspendall
    syslog: NodesNodeSyslog
    tasks: NodesNodeTasks
    termproxy: NodesNodeTermproxy
    time: NodesNodeTime
    version: NodesNodeVersion
    vncshell: NodesNodeVncshell
    vncwebsocket: NodesNodeVncwebsocket
    vzdump: NodesNodeVzdump
    wakeonlan: NodesNodeWakeonlan
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeAccessLog:
    """[/nodes/{node}/access-log](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/access-log)"""

    stats: NodesNodeAccessLogStats
    async def get(
        self,
        *,
        after: str | None = ...,
        auth_id: str | None = ...,
        auth_id_exact: _Bool | None = ...,
        client: str | None = ...,
        cursor: str | None = ...,
        limit: int | None = ...,
        max_status: int | None = ...,
        method: str | None = ...,
        min_status: int | None = ...,
        path: str | None = ...,
        path_group: str | None = ...,
        search: str | None = ...,
        since: int | None = ...,
        until: int | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeAccessLogStats:
    """[/nodes/{node}/access-log/stats](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/access-log/stats)"""

    async def get(
        self,
        *,
        auth_id: str | None = ...,
        auth_id_exact: _Bool | None = ...,
        bucket: int | None = ...,
        client: str | None = ...,
        max_status: int | None = ...,
        method: str | None = ...,
        min_status: int | None = ...,
        path: str | None = ...,
        path_group: str | None = ...,
        search: str | None = ...,
        since: int | None = ...,
        top: int | None = ...,
        until: int | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeAplinfo:
    """[/nodes/{node}/aplinfo](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/aplinfo)"""

    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        storage: str,
        template: str,
    ) -> str: ...
    create = post

class NodesNodeApt:
    """[/nodes/{node}/apt](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt)"""

    changelog: NodesNodeAptChangelog
    history: NodesNodeAptHistory
    installed_changelog: NodesNodeAptInstalledChangelog
    repositories: NodesNodeAptRepositories
    termlog: NodesNodeAptTermlog
    transaction_changelogs: NodesNodeAptTransactionChangelogs
    update: NodesNodeAptUpdate
    update_changelogs: NodesNodeAptUpdateChangelogs
    versions: NodesNodeAptVersions
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeAptChangelog:
    """[/nodes/{node}/apt/changelog](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt/changelog)"""

    async def get(
        self,
        *,
        name: str,
        version: str | None = ...,
    ) -> str: ...

class NodesNodeAptHistory:
    """[/nodes/{node}/apt/history](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt/history)"""

    async def get(
        self,
        *,
        limit: int | None = ...,
        package: str | None = ...,
        since: int | None = ...,
        until: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeAptInstalledChangelog:
    """[/nodes/{node}/apt/installed-changelog](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt/installed-changelog)"""

    async def get(
        self,
        *,
        name: str,
        since_version: str | None = ...,
        to_version: str | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeAptRepositories:
    """[/nodes/{node}/apt/repositories](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt/repositories)"""

    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        index: int,
        path: str,
        digest: str | None = ...,
        enabled: _Bool | None = ...,
    ) -> None: ...
    create = post
    async def put(
        self,
        *,
        handle: str,
        digest: str | None = ...,
    ) -> None: ...
    set = put

class NodesNodeAptTermlog:
    """[/nodes/{node}/apt/termlog](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt/termlog)"""

    async def get(
        self,
        *,
        start_time: int,
        format: Literal["plain", "styled"] | None = ...,
        start_index: int | None = ...,
    ) -> str: ...

class NodesNodeAptTransactionChangelogs:
    """[/nodes/{node}/apt/transaction-changelogs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt/transaction-changelogs)"""

    async def get(
        self,
        *,
        start_time: int,
        start_index: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeAptUpdate:
    """[/nodes/{node}/apt/update](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt/update)"""

    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        notify: _Bool | None = ...,
        quiet: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeAptUpdateChangelogs:
    """[/nodes/{node}/apt/update-changelogs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt/update-changelogs)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeAptVersions:
    """[/nodes/{node}/apt/versions](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/apt/versions)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCapabilities:
    """[/nodes/{node}/capabilities](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/capabilities)"""

    qemu: NodesNodeCapabilitiesQemu
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCapabilitiesQemu:
    """[/nodes/{node}/capabilities/qemu](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/capabilities/qemu)"""

    cpu: NodesNodeCapabilitiesQemuCpu
    cpu_flags: NodesNodeCapabilitiesQemuCpuFlags
    machines: NodesNodeCapabilitiesQemuMachines
    migration: NodesNodeCapabilitiesQemuMigration
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCapabilitiesQemuCpu:
    """[/nodes/{node}/capabilities/qemu/cpu](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/capabilities/qemu/cpu)"""

    async def get(
        self,
        *,
        arch: Literal["x86_64", "aarch64"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeCapabilitiesQemuCpuFlags:
    """[/nodes/{node}/capabilities/qemu/cpu-flags](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/capabilities/qemu/cpu-flags)"""

    async def get(
        self,
        *,
        accel: Literal["kvm", "tcg"] | None = ...,
        arch: Literal["x86_64", "aarch64"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeCapabilitiesQemuMachines:
    """[/nodes/{node}/capabilities/qemu/machines](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/capabilities/qemu/machines)"""

    async def get(
        self,
        *,
        arch: Literal["x86_64", "aarch64"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeCapabilitiesQemuMigration:
    """[/nodes/{node}/capabilities/qemu/migration](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/capabilities/qemu/migration)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeCeph:
    """[/nodes/{node}/ceph](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph)"""

    cfg: NodesNodeCephCfg
    cmd_safety: NodesNodeCephCmdSafety
    crush: NodesNodeCephCrush
    fs: NodesNodeCephFs
    init: NodesNodeCephInit
    log: NodesNodeCephLog
    mds: NodesNodeCephMds
    mgr: NodesNodeCephMgr
    mon: NodesNodeCephMon
    osd: NodesNodeCephOsd
    pool: NodesNodeCephPool
    releases: NodesNodeCephReleases
    restart: NodesNodeCephRestart
    restart_bulk: NodesNodeCephRestartBulk
    rules: NodesNodeCephRules
    start: NodesNodeCephStart
    status: NodesNodeCephStatus
    stop: NodesNodeCephStop
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCephCfg:
    """[/nodes/{node}/ceph/cfg](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/cfg)"""

    db: NodesNodeCephCfgDb
    raw: NodesNodeCephCfgRaw
    value: NodesNodeCephCfgValue
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCephCfgDb:
    """[/nodes/{node}/ceph/cfg/db](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/cfg/db)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCephCfgRaw:
    """[/nodes/{node}/ceph/cfg/raw](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/cfg/raw)"""

    async def get(self) -> str: ...

class NodesNodeCephCfgValue:
    """[/nodes/{node}/ceph/cfg/value](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/cfg/value)"""

    async def get(
        self,
        *,
        config_keys: str,
    ) -> dict[str, Any]: ...

class NodesNodeCephCmdSafety:
    """[/nodes/{node}/ceph/cmd-safety](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/cmd-safety)"""

    async def get(
        self,
        *,
        action: Literal["stop", "destroy"],
        id: str,
        service: Literal["osd", "mon", "mds"],
    ) -> dict[str, Any]: ...

class NodesNodeCephCrush:
    """[/nodes/{node}/ceph/crush](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/crush)"""

    async def get(self) -> str: ...

class NodesNodeCephFs:
    """[/nodes/{node}/ceph/fs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/fs)"""

    def __call__(self, name: str | int) -> NodesNodeCephFsName: ...
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCephFsName:
    """[/nodes/{node}/ceph/fs/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/fs/{name})"""

    async def post(
        self,
        *,
        pg_num: int | None = ...,
        **kwargs: Any,  # add-storage
    ) -> str: ...
    create = post
    async def delete(
        self,
        *,
        remove_pools: _Bool | None = ...,
        **kwargs: Any,  # remove-storages
    ) -> str: ...

class NodesNodeCephInit:
    """[/nodes/{node}/ceph/init](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/init)"""

    async def post(
        self,
        *,
        cluster_network: str | None = ...,
        disable_cephx: _Bool | None = ...,
        min_size: int | None = ...,
        network: str | None = ...,
        pg_bits: int | None = ...,
        size: int | None = ...,
    ) -> None: ...
    create = post

class NodesNodeCephLog:
    """[/nodes/{node}/ceph/log](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/log)"""

    async def get(
        self,
        *,
        limit: int | None = ...,
        start: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeCephMds:
    """[/nodes/{node}/ceph/mds](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/mds)"""

    def __call__(self, name: str | int) -> NodesNodeCephMdsName: ...
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCephMdsName:
    """[/nodes/{node}/ceph/mds/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/mds/{name})"""

    async def post(
        self,
        *,
        hotstandby: _Bool | None = ...,
    ) -> str: ...
    create = post
    async def delete(self) -> str: ...

class NodesNodeCephMgr:
    """[/nodes/{node}/ceph/mgr](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/mgr)"""

    def __call__(self, id: str | int) -> NodesNodeCephMgrId: ...
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCephMgrId:
    """[/nodes/{node}/ceph/mgr/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/mgr/{id})"""

    async def post(self) -> str: ...
    create = post
    async def delete(self) -> str: ...

class NodesNodeCephMon:
    """[/nodes/{node}/ceph/mon](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/mon)"""

    def __call__(self, monid: str | int) -> NodesNodeCephMonMonid: ...
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCephMonMonid:
    """[/nodes/{node}/ceph/mon/{monid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/mon/{monid})"""

    async def post(
        self,
        *,
        mon_address: str | None = ...,
    ) -> str: ...
    create = post
    async def delete(self) -> str: ...

class NodesNodeCephOsd:
    """[/nodes/{node}/ceph/osd](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/osd)"""

    def __call__(self, osdid: str | int) -> NodesNodeCephOsdOsdid: ...
    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        dev: str,
        crush_device_class: str | None = ...,
        db_dev: str | None = ...,
        db_dev_size: float | None = ...,
        encrypted: _Bool | None = ...,
        osds_per_device: int | None = ...,
        wal_dev: str | None = ...,
        wal_dev_size: float | None = ...,
    ) -> str: ...
    create = post

class NodesNodeCephOsdOsdid:
    """[/nodes/{node}/ceph/osd/{osdid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/osd/{osdid})"""

    in_: NodesNodeCephOsdOsdidIn
    lv_info: NodesNodeCephOsdOsdidLvInfo
    metadata: NodesNodeCephOsdOsdidMetadata
    out: NodesNodeCephOsdOsdidOut
    scrub: NodesNodeCephOsdOsdidScrub
    async def get(self) -> list[dict[str, Any]]: ...
    async def delete(
        self,
        *,
        cleanup: _Bool | None = ...,
    ) -> str: ...

class NodesNodeCephOsdOsdidIn:
    """[/nodes/{node}/ceph/osd/{osdid}/in](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/osd/{osdid}/in)"""

    async def post(self) -> None: ...
    create = post

class NodesNodeCephOsdOsdidLvInfo:
    """[/nodes/{node}/ceph/osd/{osdid}/lv-info](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/osd/{osdid}/lv-info)"""

    async def get(
        self,
        *,
        type: Literal["block", "db", "wal"] | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeCephOsdOsdidMetadata:
    """[/nodes/{node}/ceph/osd/{osdid}/metadata](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/osd/{osdid}/metadata)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeCephOsdOsdidOut:
    """[/nodes/{node}/ceph/osd/{osdid}/out](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/osd/{osdid}/out)"""

    async def post(self) -> None: ...
    create = post

class NodesNodeCephOsdOsdidScrub:
    """[/nodes/{node}/ceph/osd/{osdid}/scrub](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/osd/{osdid}/scrub)"""

    async def post(
        self,
        *,
        deep: _Bool | None = ...,
    ) -> None: ...
    create = post

class NodesNodeCephPool:
    """[/nodes/{node}/ceph/pool](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/pool)"""

    def __call__(self, name: str | int) -> NodesNodeCephPoolName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        name: str,
        add_storages: _Bool | None = ...,
        application: Literal["rbd", "cephfs", "rgw"] | None = ...,
        crush_rule: str | None = ...,
        erasure_coding: str | None = ...,
        min_size: int | None = ...,
        pg_autoscale_mode: Literal["on", "off", "warn"] | None = ...,
        pg_num: int | None = ...,
        pg_num_min: int | None = ...,
        size: int | None = ...,
        target_size: str | None = ...,
        target_size_ratio: float | None = ...,
    ) -> str: ...
    create = post

class NodesNodeCephPoolName:
    """[/nodes/{node}/ceph/pool/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/pool/{name})"""

    status: NodesNodeCephPoolNameStatus
    async def get(self) -> list[dict[str, Any]]: ...
    async def put(
        self,
        *,
        application: Literal["rbd", "cephfs", "rgw"] | None = ...,
        crush_rule: str | None = ...,
        min_size: int | None = ...,
        pg_autoscale_mode: Literal["on", "off", "warn"] | None = ...,
        pg_num: int | None = ...,
        pg_num_min: int | None = ...,
        size: int | None = ...,
        target_size: str | None = ...,
        target_size_ratio: float | None = ...,
    ) -> str: ...
    set = put
    async def delete(
        self,
        *,
        force: _Bool | None = ...,
        remove_ecprofile: _Bool | None = ...,
        remove_storages: _Bool | None = ...,
    ) -> str: ...

class NodesNodeCephPoolNameStatus:
    """[/nodes/{node}/ceph/pool/{name}/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/pool/{name}/status)"""

    async def get(
        self,
        *,
        verbose: _Bool | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeCephReleases:
    """[/nodes/{node}/ceph/releases](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/releases)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCephRestart:
    """[/nodes/{node}/ceph/restart](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/restart)"""

    async def post(
        self,
        *,
        service: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeCephRestartBulk:
    """[/nodes/{node}/ceph/restart-bulk](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/restart-bulk)"""

    async def post(
        self,
        *,
        service_type: Literal["osd"],
        dry_run: _Bool | None = ...,
        force: _Bool | None = ...,
        only_outdated: _Bool | None = ...,
        resume: _Bool | None = ...,
        set_noout: _Bool | None = ...,
        timeout: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeCephRules:
    """[/nodes/{node}/ceph/rules](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/rules)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCephStart:
    """[/nodes/{node}/ceph/start](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/start)"""

    async def post(
        self,
        *,
        service: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeCephStatus:
    """[/nodes/{node}/ceph/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/status)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeCephStop:
    """[/nodes/{node}/ceph/stop](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/ceph/stop)"""

    async def post(
        self,
        *,
        service: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeCertificates:
    """[/nodes/{node}/certificates](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/certificates)"""

    acme: NodesNodeCertificatesAcme
    custom: NodesNodeCertificatesCustom
    info: NodesNodeCertificatesInfo
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCertificatesAcme:
    """[/nodes/{node}/certificates/acme](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/certificates/acme)"""

    certificate: NodesNodeCertificatesAcmeCertificate
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeCertificatesAcmeCertificate:
    """[/nodes/{node}/certificates/acme/certificate](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/certificates/acme/certificate)"""

    async def post(
        self,
        *,
        force: _Bool | None = ...,
    ) -> str: ...
    create = post
    async def put(
        self,
        *,
        force: _Bool | None = ...,
    ) -> str: ...
    set = put
    async def delete(self) -> str: ...

class NodesNodeCertificatesCustom:
    """[/nodes/{node}/certificates/custom](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/certificates/custom)"""

    async def post(
        self,
        *,
        certificates: str,
        force: _Bool | None = ...,
        key: str | None = ...,
        restart: _Bool | None = ...,
    ) -> dict[str, Any]: ...
    create = post
    async def delete(
        self,
        *,
        restart: _Bool | None = ...,
    ) -> None: ...

class NodesNodeCertificatesInfo:
    """[/nodes/{node}/certificates/info](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/certificates/info)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeConfig:
    """[/nodes/{node}/config](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/config)"""

    async def get(
        self,
        *,
        property: Literal["acme", "acmedomain0", "acmedomain1", "acmedomain2", "acmedomain3", "acmedomain4", "acmedomain5", "ballooning-target", "description", "location", "startall-onboot-delay", "wakeonlan"] | None = ...,
    ) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        acme: str | None = ...,
        ballooning_target: int | None = ...,
        delete: str | None = ...,
        description: str | None = ...,
        digest: str | None = ...,
        location: str | None = ...,
        startall_onboot_delay: int | None = ...,
        wakeonlan: str | None = ...,
        **kwargs: Any,  # acmedomain[n]
    ) -> None: ...
    set = put

class NodesNodeDisks:
    """[/nodes/{node}/disks](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks)"""

    directory: NodesNodeDisksDirectory
    initgpt: NodesNodeDisksInitgpt
    list: NodesNodeDisksList
    lvm: NodesNodeDisksLvm
    lvmthin: NodesNodeDisksLvmthin
    smart: NodesNodeDisksSmart
    wipedisk: NodesNodeDisksWipedisk
    zfs: NodesNodeDisksZfs
    async def get(self) -> builtins.list[dict[str, Any]]: ...

class NodesNodeDisksDirectory:
    """[/nodes/{node}/disks/directory](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/directory)"""

    def __call__(self, name: str | int) -> NodesNodeDisksDirectoryName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        device: str,
        name: str,
        add_storage: _Bool | None = ...,
        filesystem: Literal["ext4", "xfs"] | None = ...,
    ) -> str: ...
    create = post

class NodesNodeDisksDirectoryName:
    """[/nodes/{node}/disks/directory/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/directory/{name})"""

    async def delete(
        self,
        *,
        cleanup_config: _Bool | None = ...,
        cleanup_disks: _Bool | None = ...,
    ) -> str: ...

class NodesNodeDisksInitgpt:
    """[/nodes/{node}/disks/initgpt](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/initgpt)"""

    async def post(
        self,
        *,
        disk: str,
        uuid: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeDisksList:
    """[/nodes/{node}/disks/list](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/list)"""

    async def get(
        self,
        *,
        include_partitions: _Bool | None = ...,
        skipsmart: _Bool | None = ...,
        type: Literal["unused", "journal_disks"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeDisksLvm:
    """[/nodes/{node}/disks/lvm](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/lvm)"""

    def __call__(self, name: str | int) -> NodesNodeDisksLvmName: ...
    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        device: str,
        name: str,
        add_storage: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeDisksLvmName:
    """[/nodes/{node}/disks/lvm/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/lvm/{name})"""

    async def delete(
        self,
        *,
        cleanup_config: _Bool | None = ...,
        cleanup_disks: _Bool | None = ...,
    ) -> str: ...

class NodesNodeDisksLvmthin:
    """[/nodes/{node}/disks/lvmthin](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/lvmthin)"""

    def __call__(self, name: str | int) -> NodesNodeDisksLvmthinName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        device: str,
        name: str,
        add_storage: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeDisksLvmthinName:
    """[/nodes/{node}/disks/lvmthin/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/lvmthin/{name})"""

    async def delete(
        self,
        *,
        volume_group: str,
        cleanup_config: _Bool | None = ...,
        cleanup_disks: _Bool | None = ...,
    ) -> str: ...

class NodesNodeDisksSmart:
    """[/nodes/{node}/disks/smart](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/smart)"""

    async def get(
        self,
        *,
        disk: str,
        healthonly: _Bool | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeDisksWipedisk:
    """[/nodes/{node}/disks/wipedisk](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/wipedisk)"""

    async def put(
        self,
        *,
        disk: str,
    ) -> str: ...
    set = put

class NodesNodeDisksZfs:
    """[/nodes/{node}/disks/zfs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/zfs)"""

    def __call__(self, name: str | int) -> NodesNodeDisksZfsName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        devices: str,
        name: str,
        raidlevel: Literal["single", "mirror", "raid10", "raidz", "raidz2", "raidz3", "draid", "draid2", "draid3"],
        add_storage: _Bool | None = ...,
        ashift: int | None = ...,
        compression: Literal["on", "off", "gzip", "lz4", "lzjb", "zle", "zstd"] | None = ...,
        draid_config: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeDisksZfsName:
    """[/nodes/{node}/disks/zfs/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/disks/zfs/{name})"""

    async def get(self) -> dict[str, Any]: ...
    async def delete(
        self,
        *,
        cleanup_config: _Bool | None = ...,
        cleanup_disks: _Bool | None = ...,
    ) -> str: ...

class NodesNodeDns:
    """[/nodes/{node}/dns](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/dns)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        search: str,
        dns1: str | None = ...,
        dns2: str | None = ...,
        dns3: str | None = ...,
    ) -> None: ...
    set = put

class NodesNodeExecute:
    """[/nodes/{node}/execute](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/execute)"""

    async def post(
        self,
        *,
        commands: str,
    ) -> list[dict[str, Any]]: ...
    create = post

class NodesNodeFirewall:
    """[/nodes/{node}/firewall](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/firewall)"""

    log: NodesNodeFirewallLog
    options: NodesNodeFirewallOptions
    rules: NodesNodeFirewallRules
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeFirewallLog:
    """[/nodes/{node}/firewall/log](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/firewall/log)"""

    async def get(
        self,
        *,
        limit: int | None = ...,
        since: int | None = ...,
        start: int | None = ...,
        until: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeFirewallOptions:
    """[/nodes/{node}/firewall/options](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/firewall/options)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        digest: str | None = ...,
        enable: _Bool | None = ...,
        log_level_forward: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        log_level_in: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        log_level_out: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        log_nf_conntrack: _Bool | None = ...,
        ndp: _Bool | None = ...,
        nf_conntrack_allow_invalid: _Bool | None = ...,
        nf_conntrack_helpers: str | None = ...,
        nf_conntrack_max: int | None = ...,
        nf_conntrack_tcp_timeout_established: int | None = ...,
        nf_conntrack_tcp_timeout_syn_recv: int | None = ...,
        nftables: _Bool | None = ...,
        nosmurfs: _Bool | None = ...,
        protection_synflood: _Bool | None = ...,
        protection_synflood_burst: int | None = ...,
        protection_synflood_rate: int | None = ...,
        smurf_log_level: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        tcp_flags_log_level: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        tcpflags: _Bool | None = ...,
    ) -> None: ...
    set = put

class NodesNodeFirewallRules:
    """[/nodes/{node}/firewall/rules](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/firewall/rules)"""

    def __call__(self, pos: str | int) -> NodesNodeFirewallRulesPos: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        action: str,
        type: Literal["in", "out", "forward", "group"],
        comment: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        pos: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
    ) -> None: ...
    create = post

class NodesNodeFirewallRulesPos:
    """[/nodes/{node}/firewall/rules/{pos}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/firewall/rules/{pos})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        action: str | None = ...,
        comment: str | None = ...,
        delete: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        moveto: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
        type: Literal["in", "out", "forward", "group"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class NodesNodeHardware:
    """[/nodes/{node}/hardware](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/hardware)"""

    pci: NodesNodeHardwarePci
    usb: NodesNodeHardwareUsb
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeHardwarePci:
    """[/nodes/{node}/hardware/pci](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/hardware/pci)"""

    def __call__(self, pci_id_or_mapping: str | int) -> NodesNodeHardwarePciPciIdOrMapping: ...
    async def get(
        self,
        *,
        pci_class_blacklist: str | None = ...,
        verbose: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeHardwarePciPciIdOrMapping:
    """[/nodes/{node}/hardware/pci/{pci-id-or-mapping}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/hardware/pci/{pci-id-or-mapping})"""

    mdev: NodesNodeHardwarePciPciIdOrMappingMdev
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeHardwarePciPciIdOrMappingMdev:
    """[/nodes/{node}/hardware/pci/{pci-id-or-mapping}/mdev](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/hardware/pci/{pci-id-or-mapping}/mdev)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeHardwareUsb:
    """[/nodes/{node}/hardware/usb](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/hardware/usb)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeHosts:
    """[/nodes/{node}/hosts](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/hosts)"""

    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        data: str,
        digest: str | None = ...,
    ) -> None: ...
    create = post

class NodesNodeJournal:
    """[/nodes/{node}/journal](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/journal)"""

    async def get(
        self,
        *,
        endcursor: str | None = ...,
        identifiers: _Bool | None = ...,
        kernel: _Bool | None = ...,
        lastentries: int | None = ...,
        priority: str | None = ...,
        service: str | None = ...,
        since: int | None = ...,
        startcursor: str | None = ...,
        structured: _Bool | None = ...,
        unit: str | None = ...,
        units: _Bool | None = ...,
        until: int | None = ...,
    ) -> list[str]: ...

class NodesNodeLxc:
    """[/nodes/{node}/lxc](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc)"""

    def __call__(self, vmid: str | int) -> NodesNodeLxcVmid: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        ostemplate: str,
        vmid: int,
        allow_identity_mismatch: _Bool | None = ...,
        arch: Literal["amd64", "i386", "arm64", "armhf", "riscv32", "riscv64"] | None = ...,
        bwlimit: float | None = ...,
        cmode: Literal["shell", "console", "tty"] | None = ...,
        console: _Bool | None = ...,
        cores: int | None = ...,
        cpulimit: float | None = ...,
        cpuunits: int | None = ...,
        debug: _Bool | None = ...,
        description: str | None = ...,
        entrypoint: str | None = ...,
        env: str | None = ...,
        features: str | None = ...,
        force: _Bool | None = ...,
        ha_managed: _Bool | None = ...,
        hookscript: str | None = ...,
        hostname: str | None = ...,
        ignore_unpack_errors: _Bool | None = ...,
        lock: Literal["backup", "create", "destroyed", "disk", "fstrim", "migrate", "mounted", "rollback", "snapshot", "snapshot-delete"] | None = ...,
        memory: int | None = ...,
        nameserver: str | None = ...,
        onboot: _Bool | None = ...,
        ostype: Literal["debian", "devuan", "ubuntu", "centos", "fedora", "opensuse", "archlinux", "alpine", "gentoo", "nixos", "unmanaged"] | None = ...,
        password: str | None = ...,
        pool: str | None = ...,
        protection: _Bool | None = ...,
        restore: _Bool | None = ...,
        rootfs: str | None = ...,
        searchdomain: str | None = ...,
        ssh_public_keys: str | None = ...,
        start: _Bool | None = ...,
        startup: str | None = ...,
        storage: str | None = ...,
        swap: int | None = ...,
        tags: str | None = ...,
        template: _Bool | None = ...,
        timezone: str | None = ...,
        tty: int | None = ...,
        unique: _Bool | None = ...,
        unprivileged: _Bool | None = ...,
        **kwargs: Any,  # dev[n], mp[n], net[n], unused[n]
    ) -> str: ...
    create = post

class NodesNodeLxcVmid:
    """[/nodes/{node}/lxc/{vmid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid})"""

    clone: NodesNodeLxcVmidClone
    config: NodesNodeLxcVmidConfig
    feature: NodesNodeLxcVmidFeature
    firewall: NodesNodeLxcVmidFirewall
    interfaces: NodesNodeLxcVmidInterfaces
    migrate: NodesNodeLxcVmidMigrate
    move_volume: NodesNodeLxcVmidMoveVolume
    mtunnel: NodesNodeLxcVmidMtunnel
    mtunnelwebsocket: NodesNodeLxcVmidMtunnelwebsocket
    pending: NodesNodeLxcVmidPending
    remote_migrate: NodesNodeLxcVmidRemoteMigrate
    resize: NodesNodeLxcVmidResize
    rrd: NodesNodeLxcVmidRrd
    rrddata: NodesNodeLxcVmidRrddata
    snapshot: NodesNodeLxcVmidSnapshot
    spiceproxy: NodesNodeLxcVmidSpiceproxy
    status: NodesNodeLxcVmidStatus
    template: NodesNodeLxcVmidTemplate
    termproxy: NodesNodeLxcVmidTermproxy
    vncproxy: NodesNodeLxcVmidVncproxy
    vncwebsocket: NodesNodeLxcVmidVncwebsocket
    async def get(self) -> list[dict[str, Any]]: ...
    async def delete(
        self,
        *,
        destroy_unreferenced_disks: _Bool | None = ...,
        force: _Bool | None = ...,
        purge: _Bool | None = ...,
    ) -> str: ...

class NodesNodeLxcVmidClone:
    """[/nodes/{node}/lxc/{vmid}/clone](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/clone)"""

    async def post(
        self,
        *,
        newid: int,
        bwlimit: float | None = ...,
        description: str | None = ...,
        full: _Bool | None = ...,
        hostname: str | None = ...,
        pool: str | None = ...,
        snapname: str | None = ...,
        storage: str | None = ...,
        target: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidConfig:
    """[/nodes/{node}/lxc/{vmid}/config](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/config)"""

    async def get(
        self,
        *,
        current: _Bool | None = ...,
        snapshot: str | None = ...,
    ) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        arch: Literal["amd64", "i386", "arm64", "armhf", "riscv32", "riscv64"] | None = ...,
        cmode: Literal["shell", "console", "tty"] | None = ...,
        console: _Bool | None = ...,
        cores: int | None = ...,
        cpulimit: float | None = ...,
        cpuunits: int | None = ...,
        debug: _Bool | None = ...,
        delete: str | None = ...,
        description: str | None = ...,
        digest: str | None = ...,
        entrypoint: str | None = ...,
        env: str | None = ...,
        features: str | None = ...,
        hookscript: str | None = ...,
        hostname: str | None = ...,
        lock: Literal["backup", "create", "destroyed", "disk", "fstrim", "migrate", "mounted", "rollback", "snapshot", "snapshot-delete"] | None = ...,
        memory: int | None = ...,
        nameserver: str | None = ...,
        onboot: _Bool | None = ...,
        ostype: Literal["debian", "devuan", "ubuntu", "centos", "fedora", "opensuse", "archlinux", "alpine", "gentoo", "nixos", "unmanaged"] | None = ...,
        protection: _Bool | None = ...,
        revert: str | None = ...,
        rootfs: str | None = ...,
        searchdomain: str | None = ...,
        startup: str | None = ...,
        swap: int | None = ...,
        tags: str | None = ...,
        template: _Bool | None = ...,
        timezone: str | None = ...,
        tty: int | None = ...,
        unprivileged: _Bool | None = ...,
        **kwargs: Any,  # dev[n], mp[n], net[n], unused[n]
    ) -> None: ...
    set = put

class NodesNodeLxcVmidFeature:
    """[/nodes/{node}/lxc/{vmid}/feature](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/feature)"""

    async def get(
        self,
        *,
        feature: Literal["snapshot", "clone", "copy"],
        snapname: str | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeLxcVmidFirewall:
    """[/nodes/{node}/lxc/{vmid}/firewall](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall)"""

    aliases: NodesNodeLxcVmidFirewallAliases
    ipset: NodesNodeLxcVmidFirewallIpset
    log: NodesNodeLxcVmidFirewallLog
    options: NodesNodeLxcVmidFirewallOptions
    refs: NodesNodeLxcVmidFirewallRefs
    rules: NodesNodeLxcVmidFirewallRules
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeLxcVmidFirewallAliases:
    """[/nodes/{node}/lxc/{vmid}/firewall/aliases](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/aliases)"""

    def __call__(self, name: str | int) -> NodesNodeLxcVmidFirewallAliasesName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        cidr: str,
        name: str,
        comment: str | None = ...,
    ) -> None: ...
    create = post

class NodesNodeLxcVmidFirewallAliasesName:
    """[/nodes/{node}/lxc/{vmid}/firewall/aliases/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/aliases/{name})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        cidr: str | None = ...,
        comment: str | None = ...,
        digest: str | None = ...,
        rename: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class NodesNodeLxcVmidFirewallIpset:
    """[/nodes/{node}/lxc/{vmid}/firewall/ipset](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/ipset)"""

    def __call__(self, name: str | int) -> NodesNodeLxcVmidFirewallIpsetName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        name: str,
        comment: str | None = ...,
        digest: str | None = ...,
        rename: str | None = ...,
    ) -> None: ...
    create = post

class NodesNodeLxcVmidFirewallIpsetName:
    """[/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/ipset/{name})"""

    def __call__(self, cidr: str | int) -> NodesNodeLxcVmidFirewallIpsetNameCidr: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        cidr: str,
        comment: str | None = ...,
        nomatch: _Bool | None = ...,
    ) -> None: ...
    create = post
    async def delete(
        self,
        *,
        force: _Bool | None = ...,
    ) -> None: ...

class NodesNodeLxcVmidFirewallIpsetNameCidr:
    """[/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}/{cidr}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}/{cidr})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        comment: str | None = ...,
        digest: str | None = ...,
        nomatch: _Bool | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class NodesNodeLxcVmidFirewallLog:
    """[/nodes/{node}/lxc/{vmid}/firewall/log](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/log)"""

    async def get(
        self,
        *,
        limit: int | None = ...,
        since: int | None = ...,
        start: int | None = ...,
        until: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeLxcVmidFirewallOptions:
    """[/nodes/{node}/lxc/{vmid}/firewall/options](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/options)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        dhcp: _Bool | None = ...,
        digest: str | None = ...,
        enable: _Bool | None = ...,
        ipfilter: _Bool | None = ...,
        log_level_in: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        log_level_out: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macfilter: _Bool | None = ...,
        ndp: _Bool | None = ...,
        policy_in: Literal["ACCEPT", "REJECT", "DROP"] | None = ...,
        policy_out: Literal["ACCEPT", "REJECT", "DROP"] | None = ...,
        radv: _Bool | None = ...,
    ) -> None: ...
    set = put

class NodesNodeLxcVmidFirewallRefs:
    """[/nodes/{node}/lxc/{vmid}/firewall/refs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/refs)"""

    async def get(
        self,
        *,
        type: Literal["alias", "ipset"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeLxcVmidFirewallRules:
    """[/nodes/{node}/lxc/{vmid}/firewall/rules](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/rules)"""

    def __call__(self, pos: str | int) -> NodesNodeLxcVmidFirewallRulesPos: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        action: str,
        type: Literal["in", "out", "forward", "group"],
        comment: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        pos: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
    ) -> None: ...
    create = post

class NodesNodeLxcVmidFirewallRulesPos:
    """[/nodes/{node}/lxc/{vmid}/firewall/rules/{pos}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/firewall/rules/{pos})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        action: str | None = ...,
        comment: str | None = ...,
        delete: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        moveto: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
        type: Literal["in", "out", "forward", "group"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class NodesNodeLxcVmidInterfaces:
    """[/nodes/{node}/lxc/{vmid}/interfaces](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/interfaces)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeLxcVmidMigrate:
    """[/nodes/{node}/lxc/{vmid}/migrate](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/migrate)"""

    async def get(
        self,
        *,
        target: str | None = ...,
    ) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        target: str,
        bwlimit: float | None = ...,
        online: _Bool | None = ...,
        restart: _Bool | None = ...,
        skip_config_check: _Bool | None = ...,
        target_storage: str | None = ...,
        timeout: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidMoveVolume:
    """[/nodes/{node}/lxc/{vmid}/move_volume](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/move_volume)"""

    async def post(
        self,
        *,
        volume: Literal["rootfs", "mp0", "mp1", "mp2", "mp3", "mp4", "mp5", "mp6", "mp7", "mp8", "mp9", "mp10", "mp11", "mp12", "mp13", "mp14", "mp15", "mp16", "mp17", "mp18", "mp19", "mp20", "mp21", "mp22", "mp23", "mp24", "mp25", "mp26", "mp27", "mp28", "mp29", "mp30", "mp31", "mp32", "mp33", "mp34", "mp35", "mp36", "mp37", "mp38", "mp39", "mp40", "mp41", "mp42", "mp43", "mp44", "mp45", "mp46", "mp47", "mp48", "mp49", "mp50", "mp51", "mp52", "mp53", "mp54", "mp55", "mp56", "mp57", "mp58", "mp59", "mp60", "mp61", "mp62", "mp63", "mp64", "mp65", "mp66", "mp67", "mp68", "mp69", "mp70", "mp71", "mp72", "mp73", "mp74", "mp75", "mp76", "mp77", "mp78", "mp79", "mp80", "mp81", "mp82", "mp83", "mp84", "mp85", "mp86", "mp87", "mp88", "mp89", "mp90", "mp91", "mp92", "mp93", "mp94", "mp95", "mp96", "mp97", "mp98", "mp99", "mp100", "mp101", "mp102", "mp103", "mp104", "mp105", "mp106", "mp107", "mp108", "mp109", "mp110", "mp111", "mp112", "mp113", "mp114", "mp115", "mp116", "mp117", "mp118", "mp119", "mp120", "mp121", "mp122", "mp123", "mp124", "mp125", "mp126", "mp127", "mp128", "mp129", "mp130", "mp131", "mp132", "mp133", "mp134", "mp135", "mp136", "mp137", "mp138", "mp139", "mp140", "mp141", "mp142", "mp143", "mp144", "mp145", "mp146", "mp147", "mp148", "mp149", "mp150", "mp151", "mp152", "mp153", "mp154", "mp155", "mp156", "mp157", "mp158", "mp159", "mp160", "mp161", "mp162", "mp163", "mp164", "mp165", "mp166", "mp167", "mp168", "mp169", "mp170", "mp171", "mp172", "mp173", "mp174", "mp175", "mp176", "mp177", "mp178", "mp179", "mp180", "mp181", "mp182", "mp183", "mp184", "mp185", "mp186", "mp187", "mp188", "mp189", "mp190", "mp191", "mp192", "mp193", "mp194", "mp195", "mp196", "mp197", "mp198", "mp199", "mp200", "mp201", "mp202", "mp203", "mp204", "mp205", "mp206", "mp207", "mp208", "mp209", "mp210", "mp211", "mp212", "mp213", "mp214", "mp215", "mp216", "mp217", "mp218", "mp219", "mp220", "mp221", "mp222", "mp223", "mp224", "mp225", "mp226", "mp227", "mp228", "mp229", "mp230", "mp231", "mp232", "mp233", "mp234", "mp235", "mp236", "mp237", "mp238", "mp239", "mp240", "mp241", "mp242", "mp243", "mp244", "mp245", "mp246", "mp247", "mp248", "mp249", "mp250", "mp251", "mp252", "mp253", "mp254", "mp255", "unused0", "unused1", "unused2", "unused3", "unused4", "unused5", "unused6", "unused7", "unused8", "unused9", "unused10", "unused11", "unused12", "unused13", "unused14", "unused15", "unused16", "unused17", "unused18", "unused19", "unused20", "unused21", "unused22", "unused23", "unused24", "unused25", "unused26", "unused27", "unused28", "unused29", "unused30", "unused31", "unused32", "unused33", "unused34", "unused35", "unused36", "unused37", "unused38", "unused39", "unused40", "unused41", "unused42", "unused43", "unused44", "unused45", "unused46", "unused47", "unused48", "unused49", "unused50", "unused51", "unused52", "unused53", "unused54", "unused55", "unused56", "unused57", "unused58", "unused59", "unused60", "unused61", "unused62", "unused63", "unused64", "unused65", "unused66", "unused67", "unused68", "unused69", "unused70", "unused71", "unused72", "unused73", "unused74", "unused75", "unused76", "unused77", "unused78", "unused79", "unused80", "unused81", "unused82", "unused83", "unused84", "unused85", "unused86", "unused87", "unused88", "unused89", "unused90", "unused91", "unused92", "unused93", "unused94", "unused95", "unused96", "unused97", "unused98", "unused99", "unused100", "unused101", "unused102", "unused103", "unused104", "unused105", "unused106", "unused107", "unused108", "unused109", "unused110", "unused111", "unused112", "unused113", "unused114", "unused115", "unused116", "unused117", "unused118", "unused119", "unused120", "unused121", "unused122", "unused123", "unused124", "unused125", "unused126", "unused127", "unused128", "unused129", "unused130", "unused131", "unused132", "unused133", "unused134", "unused135", "unused136", "unused137", "unused138", "unused139", "unused140", "unused141", "unused142", "unused143", "unused144", "unused145", "unused146", "unused147", "unused148", "unused149", "unused150", "unused151", "unused152", "unused153", "unused154", "unused155", "unused156", "unused157", "unused158", "unused159", "unused160", "unused161", "unused162", "unused163", "unused164", "unused165", "unused166", "unused167", "unused168", "unused169", "unused170", "unused171", "unused172", "unused173", "unused174", "unused175", "unused176", "unused177", "unused178", "unused179", "unused180", "unused181", "unused182", "unused183", "unused184", "unused185", "unused186", "unused187", "unused188", "unused189", "unused190", "unused191", "unused192", "unused193", "unused194", "unused195", "unused196", "unused197", "unused198", "unused199", "unused200", "unused201", "unused202", "unused203", "unused204", "unused205", "unused206", "unused207", "unused208", "unused209", "unused210", "unused211", "unused212", "unused213", "unused214", "unused215", "unused216", "unused217", "unused218", "unused219", "unused220", "unused221", "unused222", "unused223", "unused224", "unused225", "unused226", "unused227", "unused228", "unused229", "unused230", "unused231", "unused232", "unused233", "unused234", "unused235", "unused236", "unused237", "unused238", "unused239", "unused240", "unused241", "unused242", "unused243", "unused244", "unused245", "unused246", "unused247", "unused248", "unused249", "unused250", "unused251", "unused252", "unused253", "unused254", "unused255"],
        bwlimit: float | None = ...,
        delete: _Bool | None = ...,
        digest: str | None = ...,
        storage: str | None = ...,
        target_digest: str | None = ...,
        target_vmid: int | None = ...,
        target_volume: Literal["rootfs", "mp0", "mp1", "mp2", "mp3", "mp4", "mp5", "mp6", "mp7", "mp8", "mp9", "mp10", "mp11", "mp12", "mp13", "mp14", "mp15", "mp16", "mp17", "mp18", "mp19", "mp20", "mp21", "mp22", "mp23", "mp24", "mp25", "mp26", "mp27", "mp28", "mp29", "mp30", "mp31", "mp32", "mp33", "mp34", "mp35", "mp36", "mp37", "mp38", "mp39", "mp40", "mp41", "mp42", "mp43", "mp44", "mp45", "mp46", "mp47", "mp48", "mp49", "mp50", "mp51", "mp52", "mp53", "mp54", "mp55", "mp56", "mp57", "mp58", "mp59", "mp60", "mp61", "mp62", "mp63", "mp64", "mp65", "mp66", "mp67", "mp68", "mp69", "mp70", "mp71", "mp72", "mp73", "mp74", "mp75", "mp76", "mp77", "mp78", "mp79", "mp80", "mp81", "mp82", "mp83", "mp84", "mp85", "mp86", "mp87", "mp88", "mp89", "mp90", "mp91", "mp92", "mp93", "mp94", "mp95", "mp96", "mp97", "mp98", "mp99", "mp100", "mp101", "mp102", "mp103", "mp104", "mp105", "mp106", "mp107", "mp108", "mp109", "mp110", "mp111", "mp112", "mp113", "mp114", "mp115", "mp116", "mp117", "mp118", "mp119", "mp120", "mp121", "mp122", "mp123", "mp124", "mp125", "mp126", "mp127", "mp128", "mp129", "mp130", "mp131", "mp132", "mp133", "mp134", "mp135", "mp136", "mp137", "mp138", "mp139", "mp140", "mp141", "mp142", "mp143", "mp144", "mp145", "mp146", "mp147", "mp148", "mp149", "mp150", "mp151", "mp152", "mp153", "mp154", "mp155", "mp156", "mp157", "mp158", "mp159", "mp160", "mp161", "mp162", "mp163", "mp164", "mp165", "mp166", "mp167", "mp168", "mp169", "mp170", "mp171", "mp172", "mp173", "mp174", "mp175", "mp176", "mp177", "mp178", "mp179", "mp180", "mp181", "mp182", "mp183", "mp184", "mp185", "mp186", "mp187", "mp188", "mp189", "mp190", "mp191", "mp192", "mp193", "mp194", "mp195", "mp196", "mp197", "mp198", "mp199", "mp200", "mp201", "mp202", "mp203", "mp204", "mp205", "mp206", "mp207", "mp208", "mp209", "mp210", "mp211", "mp212", "mp213", "mp214", "mp215", "mp216", "mp217", "mp218", "mp219", "mp220", "mp221", "mp222", "mp223", "mp224", "mp225", "mp226", "mp227", "mp228", "mp229", "mp230", "mp231", "mp232", "mp233", "mp234", "mp235", "mp236", "mp237", "mp238", "mp239", "mp240", "mp241", "mp242", "mp243", "mp244", "mp245", "mp246", "mp247", "mp248", "mp249", "mp250", "mp251", "mp252", "mp253", "mp254", "mp255", "unused0", "unused1", "unused2", "unused3", "unused4", "unused5", "unused6", "unused7", "unused8", "unused9", "unused10", "unused11", "unused12", "unused13", "unused14", "unused15", "unused16", "unused17", "unused18", "unused19", "unused20", "unused21", "unused22", "unused23", "unused24", "unused25", "unused26", "unused27", "unused28", "unused29", "unused30", "unused31", "unused32", "unused33", "unused34", "unused35", "unused36", "unused37", "unused38", "unused39", "unused40", "unused41", "unused42", "unused43", "unused44", "unused45", "unused46", "unused47", "unused48", "unused49", "unused50", "unused51", "unused52", "unused53", "unused54", "unused55", "unused56", "unused57", "unused58", "unused59", "unused60", "unused61", "unused62", "unused63", "unused64", "unused65", "unused66", "unused67", "unused68", "unused69", "unused70", "unused71", "unused72", "unused73", "unused74", "unused75", "unused76", "unused77", "unused78", "unused79", "unused80", "unused81", "unused82", "unused83", "unused84", "unused85", "unused86", "unused87", "unused88", "unused89", "unused90", "unused91", "unused92", "unused93", "unused94", "unused95", "unused96", "unused97", "unused98", "unused99", "unused100", "unused101", "unused102", "unused103", "unused104", "unused105", "unused106", "unused107", "unused108", "unused109", "unused110", "unused111", "unused112", "unused113", "unused114", "unused115", "unused116", "unused117", "unused118", "unused119", "unused120", "unused121", "unused122", "unused123", "unused124", "unused125", "unused126", "unused127", "unused128", "unused129", "unused130", "unused131", "unused132", "unused133", "unused134", "unused135", "unused136", "unused137", "unused138", "unused139", "unused140", "unused141", "unused142", "unused143", "unused144", "unused145", "unused146", "unused147", "unused148", "unused149", "unused150", "unused151", "unused152", "unused153", "unused154", "unused155", "unused156", "unused157", "unused158", "unused159", "unused160", "unused161", "unused162", "unused163", "unused164", "unused165", "unused166", "unused167", "unused168", "unused169", "unused170", "unused171", "unused172", "unused173", "unused174", "unused175", "unused176", "unused177", "unused178", "unused179", "unused180", "unused181", "unused182", "unused183", "unused184", "unused185", "unused186", "unused187", "unused188", "unused189", "unused190", "unused191", "unused192", "unused193", "unused194", "unused195", "unused196", "unused197", "unused198", "unused199", "unused200", "unused201", "unused202", "unused203", "unused204", "unused205", "unused206", "unused207", "unused208", "unused209", "unused210", "unused211", "unused212", "unused213", "unused214", "unused215", "unused216", "unused217", "unused218", "unused219", "unused220", "unused221", "unused222", "unused223", "unused224", "unused225", "unused226", "unused227", "unused228", "unused229", "unused230", "unused231", "unused232", "unused233", "unused234", "unused235", "unused236", "unused237", "unused238", "unused239", "unused240", "unused241", "unused242", "unused243", "unused244", "unused245", "unused246", "unused247", "unused248", "unused249", "unused250", "unused251", "unused252", "unused253", "unused254", "unused255"] | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidMtunnel:
    """[/nodes/{node}/lxc/{vmid}/mtunnel](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/mtunnel)"""

    async def post(
        self,
        *,
        bridges: str | None = ...,
        storages: str | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeLxcVmidMtunnelwebsocket:
    """[/nodes/{node}/lxc/{vmid}/mtunnelwebsocket](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/mtunnelwebsocket)"""

    async def get(
        self,
        *,
        socket: str,
        ticket: str,
    ) -> dict[str, Any]: ...

class NodesNodeLxcVmidPending:
    """[/nodes/{node}/lxc/{vmid}/pending](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/pending)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeLxcVmidRemoteMigrate:
    """[/nodes/{node}/lxc/{vmid}/remote_migrate](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/remote_migrate)"""

    async def post(
        self,
        *,
        target_bridge: str,
        target_endpoint: str,
        target_storage: str,
        allow_new_uid: _Bool | None = ...,
        bwlimit: float | None = ...,
        delete: _Bool | None = ...,
        online: _Bool | None = ...,
        restart: _Bool | None = ...,
        target_vmid: int | None = ...,
        timeout: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidResize:
    """[/nodes/{node}/lxc/{vmid}/resize](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/resize)"""

    async def put(
        self,
        *,
        disk: Literal["rootfs", "mp0", "mp1", "mp2", "mp3", "mp4", "mp5", "mp6", "mp7", "mp8", "mp9", "mp10", "mp11", "mp12", "mp13", "mp14", "mp15", "mp16", "mp17", "mp18", "mp19", "mp20", "mp21", "mp22", "mp23", "mp24", "mp25", "mp26", "mp27", "mp28", "mp29", "mp30", "mp31", "mp32", "mp33", "mp34", "mp35", "mp36", "mp37", "mp38", "mp39", "mp40", "mp41", "mp42", "mp43", "mp44", "mp45", "mp46", "mp47", "mp48", "mp49", "mp50", "mp51", "mp52", "mp53", "mp54", "mp55", "mp56", "mp57", "mp58", "mp59", "mp60", "mp61", "mp62", "mp63", "mp64", "mp65", "mp66", "mp67", "mp68", "mp69", "mp70", "mp71", "mp72", "mp73", "mp74", "mp75", "mp76", "mp77", "mp78", "mp79", "mp80", "mp81", "mp82", "mp83", "mp84", "mp85", "mp86", "mp87", "mp88", "mp89", "mp90", "mp91", "mp92", "mp93", "mp94", "mp95", "mp96", "mp97", "mp98", "mp99", "mp100", "mp101", "mp102", "mp103", "mp104", "mp105", "mp106", "mp107", "mp108", "mp109", "mp110", "mp111", "mp112", "mp113", "mp114", "mp115", "mp116", "mp117", "mp118", "mp119", "mp120", "mp121", "mp122", "mp123", "mp124", "mp125", "mp126", "mp127", "mp128", "mp129", "mp130", "mp131", "mp132", "mp133", "mp134", "mp135", "mp136", "mp137", "mp138", "mp139", "mp140", "mp141", "mp142", "mp143", "mp144", "mp145", "mp146", "mp147", "mp148", "mp149", "mp150", "mp151", "mp152", "mp153", "mp154", "mp155", "mp156", "mp157", "mp158", "mp159", "mp160", "mp161", "mp162", "mp163", "mp164", "mp165", "mp166", "mp167", "mp168", "mp169", "mp170", "mp171", "mp172", "mp173", "mp174", "mp175", "mp176", "mp177", "mp178", "mp179", "mp180", "mp181", "mp182", "mp183", "mp184", "mp185", "mp186", "mp187", "mp188", "mp189", "mp190", "mp191", "mp192", "mp193", "mp194", "mp195", "mp196", "mp197", "mp198", "mp199", "mp200", "mp201", "mp202", "mp203", "mp204", "mp205", "mp206", "mp207", "mp208", "mp209", "mp210", "mp211", "mp212", "mp213", "mp214", "mp215", "mp216", "mp217", "mp218", "mp219", "mp220", "mp221", "mp222", "mp223", "mp224", "mp225", "mp226", "mp227", "mp228", "mp229", "mp230", "mp231", "mp232", "mp233", "mp234", "mp235", "mp236", "mp237", "mp238", "mp239", "mp240", "mp241", "mp242", "mp243", "mp244", "mp245", "mp246", "mp247", "mp248", "mp249", "mp250", "mp251", "mp252", "mp253", "mp254", "mp255"],
        size: str,
        digest: str | None = ...,
    ) -> str: ...
    set = put

class NodesNodeLxcVmidRrd:
    """[/nodes/{node}/lxc/{vmid}/rrd](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/rrd)"""

    async def get(
        self,
        *,
        ds: str,
        timeframe: Literal["hour", "day", "week", "month", "year"],
        cf: Literal["AVERAGE", "MAX"] | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeLxcVmidRrddata:
    """[/nodes/{node}/lxc/{vmid}/rrddata](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/rrddata)"""

    async def get(
        self,
        *,
        timeframe: Literal["hour", "day", "week", "month", "year"],
        cf: Literal["AVERAGE", "MAX"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeLxcVmidSnapshot:
    """[/nodes/{node}/lxc/{vmid}/snapshot](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/snapshot)"""

    def __call__(self, snapname: str | int) -> NodesNodeLxcVmidSnapshotSnapname: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        snapname: str,
        description: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidSnapshotSnapname:
    """[/nodes/{node}/lxc/{vmid}/snapshot/{snapname}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/snapshot/{snapname})"""

    config: NodesNodeLxcVmidSnapshotSnapnameConfig
    rollback: NodesNodeLxcVmidSnapshotSnapnameRollback
    async def get(self) -> list[dict[str, Any]]: ...
    async def delete(
        self,
        *,
        force: _Bool | None = ...,
    ) -> str: ...

class NodesNodeLxcVmidSnapshotSnapnameConfig:
    """[/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/config](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/config)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        description: str | None = ...,
    ) -> None: ...
    set = put

class NodesNodeLxcVmidSnapshotSnapnameRollback:
    """[/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/rollback](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/rollback)"""

    async def post(
        self,
        *,
        start: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidSpiceproxy:
    """[/nodes/{node}/lxc/{vmid}/spiceproxy](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/spiceproxy)"""

    async def post(
        self,
        *,
        proxy: str | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeLxcVmidStatus:
    """[/nodes/{node}/lxc/{vmid}/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/status)"""

    current: NodesNodeLxcVmidStatusCurrent
    reboot: NodesNodeLxcVmidStatusReboot
    resume: NodesNodeLxcVmidStatusResume
    shutdown: NodesNodeLxcVmidStatusShutdown
    start: NodesNodeLxcVmidStatusStart
    stop: NodesNodeLxcVmidStatusStop
    suspend: NodesNodeLxcVmidStatusSuspend
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeLxcVmidStatusCurrent:
    """[/nodes/{node}/lxc/{vmid}/status/current](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/status/current)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeLxcVmidStatusReboot:
    """[/nodes/{node}/lxc/{vmid}/status/reboot](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/status/reboot)"""

    async def post(
        self,
        *,
        timeout: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidStatusResume:
    """[/nodes/{node}/lxc/{vmid}/status/resume](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/status/resume)"""

    async def post(self) -> str: ...
    create = post

class NodesNodeLxcVmidStatusShutdown:
    """[/nodes/{node}/lxc/{vmid}/status/shutdown](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/status/shutdown)"""

    async def post(
        self,
        *,
        forceStop: _Bool | None = ...,
        timeout: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidStatusStart:
    """[/nodes/{node}/lxc/{vmid}/status/start](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/status/start)"""

    async def post(
        self,
        *,
        debug: _Bool | None = ...,
        skiplock: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidStatusStop:
    """[/nodes/{node}/lxc/{vmid}/status/stop](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/status/stop)"""

    async def post(
        self,
        *,
        overrule_shutdown: _Bool | None = ...,
        skiplock: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeLxcVmidStatusSuspend:
    """[/nodes/{node}/lxc/{vmid}/status/suspend](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/status/suspend)"""

    async def post(self) -> str: ...
    create = post

class NodesNodeLxcVmidTemplate:
    """[/nodes/{node}/lxc/{vmid}/template](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/template)"""

    async def post(self) -> None: ...
    create = post

class NodesNodeLxcVmidTermproxy:
    """[/nodes/{node}/lxc/{vmid}/termproxy](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/termproxy)"""

    async def post(self) -> Any: ...
    create = post

class NodesNodeLxcVmidVncproxy:
    """[/nodes/{node}/lxc/{vmid}/vncproxy](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/vncproxy)"""

    async def post(
        self,
        *,
        height: int | None = ...,
        websocket: _Bool | None = ...,
        width: int | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeLxcVmidVncwebsocket:
    """[/nodes/{node}/lxc/{vmid}/vncwebsocket](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/lxc/{vmid}/vncwebsocket)"""

    async def get(
        self,
        *,
        port: int,
        vncticket: str,
    ) -> dict[str, Any]: ...

class NodesNodeMaintenance:
    """[/nodes/{node}/maintenance](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/maintenance)"""

    async def put(
        self,
        *,
        maintenance_mode: Literal["enable", "disable"],
    ) -> None: ...
    set = put

class NodesNodeMigrateall:
    """[/nodes/{node}/migrateall](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/migrateall)"""

    async def post(
        self,
        *,
        target: str,
        maxworkers: int | None = ...,
        vms: str | int | None = ...,
        with_local_disks: _Bool | None = ...,
        **kwargs: Any,  # max-workers
    ) -> str: ...
    create = post

class NodesNodeNetstat:
    """[/nodes/{node}/netstat](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/netstat)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeNetwork:
    """[/nodes/{node}/network](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/network)"""

    def __call__(self, iface: str | int) -> NodesNodeNetworkIface: ...
    async def get(
        self,
        *,
        type: Literal["bridge", "bond", "eth", "alias", "vlan", "fabric", "OVSBridge", "OVSBond", "OVSPort", "OVSIntPort", "vnet", "any_bridge", "any_local_bridge", "include_sdn"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        iface: str,
        type: Literal["bridge", "bond", "eth", "alias", "vlan", "fabric", "OVSBridge", "OVSBond", "OVSPort", "OVSIntPort", "vnet", "unknown"],
        address: str | None = ...,
        address6: str | None = ...,
        autostart: _Bool | None = ...,
        bond_primary: str | None = ...,
        bond_mode: Literal["balance-rr", "active-backup", "balance-xor", "broadcast", "802.3ad", "balance-tlb", "balance-alb", "balance-slb", "lacp-balance-slb", "lacp-balance-tcp"] | None = ...,
        bond_xmit_hash_policy: Literal["layer2", "layer2+3", "layer3+4"] | None = ...,
        bridge_ports: str | None = ...,
        bridge_vids: str | None = ...,
        bridge_vlan_aware: _Bool | None = ...,
        cidr: str | None = ...,
        cidr6: str | None = ...,
        comments: str | None = ...,
        comments6: str | None = ...,
        gateway: str | None = ...,
        gateway6: str | None = ...,
        ip_forward: _Bool | None = ...,
        mtu: int | None = ...,
        netmask: str | None = ...,
        netmask6: int | None = ...,
        ovs_bonds: str | None = ...,
        ovs_bridge: str | None = ...,
        ovs_options: str | None = ...,
        ovs_ports: str | None = ...,
        ovs_tag: int | None = ...,
        slaves: str | None = ...,
        vlan_id: int | None = ...,
        vlan_raw_device: str | None = ...,
        vrf: str | None = ...,
    ) -> None: ...
    create = post
    async def put(
        self,
        *,
        regenerate_frr: _Bool | None = ...,
    ) -> str: ...
    set = put
    async def delete(self) -> None: ...

class NodesNodeNetworkIface:
    """[/nodes/{node}/network/{iface}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/network/{iface})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        type: Literal["bridge", "bond", "eth", "alias", "vlan", "fabric", "OVSBridge", "OVSBond", "OVSPort", "OVSIntPort", "vnet", "unknown"],
        address: str | None = ...,
        address6: str | None = ...,
        autostart: _Bool | None = ...,
        bond_primary: str | None = ...,
        bond_mode: Literal["balance-rr", "active-backup", "balance-xor", "broadcast", "802.3ad", "balance-tlb", "balance-alb", "balance-slb", "lacp-balance-slb", "lacp-balance-tcp"] | None = ...,
        bond_xmit_hash_policy: Literal["layer2", "layer2+3", "layer3+4"] | None = ...,
        bridge_ports: str | None = ...,
        bridge_vids: str | None = ...,
        bridge_vlan_aware: _Bool | None = ...,
        cidr: str | None = ...,
        cidr6: str | None = ...,
        comments: str | None = ...,
        comments6: str | None = ...,
        delete: str | None = ...,
        gateway: str | None = ...,
        gateway6: str | None = ...,
        ip_forward: _Bool | None = ...,
        mtu: int | None = ...,
        netmask: str | None = ...,
        netmask6: int | None = ...,
        ovs_bonds: str | None = ...,
        ovs_bridge: str | None = ...,
        ovs_options: str | None = ...,
        ovs_ports: str | None = ...,
        ovs_tag: int | None = ...,
        slaves: str | None = ...,
        vlan_id: int | None = ...,
        vlan_raw_device: str | None = ...,
        vrf: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class NodesNodeQemu:
    """[/nodes/{node}/qemu](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu)"""

    def __call__(self, vmid: str | int) -> NodesNodeQemuVmid: ...
    async def get(
        self,
        *,
        full: _Bool | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        vmid: int,
        acpi: _Bool | None = ...,
        affinity: str | None = ...,
        agent: str | None = ...,
        allow_identity_mismatch: _Bool | None = ...,
        allow_ksm: _Bool | None = ...,
        amd_sev: str | None = ...,
        arch: Literal["x86_64", "aarch64"] | None = ...,
        archive: str | None = ...,
        args: str | None = ...,
        audio0: str | None = ...,
        autostart: _Bool | None = ...,
        balloon: int | None = ...,
        bios: Literal["seabios", "ovmf"] | None = ...,
        boot: str | None = ...,
        bootdisk: str | None = ...,
        bwlimit: int | None = ...,
        cdrom: str | None = ...,
        cicustom: str | None = ...,
        cipassword: str | None = ...,
        citype: Literal["configdrive2", "nocloud", "opennebula"] | None = ...,
        ciupgrade: _Bool | None = ...,
        ciuser: str | None = ...,
        cores: int | None = ...,
        cpu: str | None = ...,
        cpulimit: float | None = ...,
        cpuunits: int | None = ...,
        description: str | None = ...,
        efidisk0: str | None = ...,
        force: _Bool | None = ...,
        freeze: _Bool | None = ...,
        ha_managed: _Bool | None = ...,
        hookscript: str | None = ...,
        hotplug: str | None = ...,
        hugepages: Literal["any", "2", "1024"] | None = ...,
        import_working_storage: str | None = ...,
        intel_tdx: str | None = ...,
        ivshmem: str | None = ...,
        keephugepages: _Bool | None = ...,
        keyboard: Literal["de", "de-ch", "da", "en-gb", "en-us", "es", "fi", "fr", "fr-be", "fr-ca", "fr-ch", "hu", "is", "it", "ja", "lt", "mk", "nl", "no", "pl", "pt", "pt-br", "sv", "sl", "tr"] | None = ...,
        kvm: _Bool | None = ...,
        live_restore: _Bool | None = ...,
        localtime: _Bool | None = ...,
        lock: Literal["backup", "clone", "create", "import", "migrate", "rollback", "snapshot", "snapshot-delete", "suspending", "suspended"] | None = ...,
        machine: str | None = ...,
        memory: str | None = ...,
        migrate_downtime: float | None = ...,
        migrate_speed: int | None = ...,
        name: str | None = ...,
        nameserver: str | None = ...,
        numa: _Bool | None = ...,
        onboot: _Bool | None = ...,
        ostype: Literal["other", "wxp", "w2k", "w2k3", "w2k8", "wvista", "win7", "win8", "win10", "win11", "l24", "l26", "solaris"] | None = ...,
        pool: str | None = ...,
        protection: _Bool | None = ...,
        reboot: _Bool | None = ...,
        rng0: str | None = ...,
        scsihw: Literal["lsi", "lsi53c810", "virtio-scsi-pci", "virtio-scsi-single", "megasas", "pvscsi"] | None = ...,
        searchdomain: str | None = ...,
        shares: int | None = ...,
        smbios1: str | None = ...,
        smp: int | None = ...,
        sockets: int | None = ...,
        spice_enhancements: str | None = ...,
        sshkeys: str | None = ...,
        start: _Bool | None = ...,
        startdate: str | None = ...,
        startup: str | None = ...,
        storage: str | None = ...,
        tablet: _Bool | None = ...,
        tags: str | None = ...,
        tdf: _Bool | None = ...,
        template: _Bool | None = ...,
        tpmstate0: str | None = ...,
        unique: _Bool | None = ...,
        vcpus: int | None = ...,
        vga: str | None = ...,
        vmgenid: str | None = ...,
        vmstatestorage: str | None = ...,
        watchdog: str | None = ...,
        **kwargs: Any,  # hostpci[n], ide[n], ipconfig[n], net[n], numa[n], parallel[n], sata[n], scsi[n], serial[n], unused[n], usb[n], virtio[n], virtiofs[n]
    ) -> str: ...
    create = post

class NodesNodeQemuVmid:
    """[/nodes/{node}/qemu/{vmid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid})"""

    agent: NodesNodeQemuVmidAgent
    clone: NodesNodeQemuVmidClone
    cloudinit: NodesNodeQemuVmidCloudinit
    config: NodesNodeQemuVmidConfig
    dbus_vmstate: NodesNodeQemuVmidDbusVmstate
    feature: NodesNodeQemuVmidFeature
    firewall: NodesNodeQemuVmidFirewall
    migrate: NodesNodeQemuVmidMigrate
    monitor: NodesNodeQemuVmidMonitor
    move_disk: NodesNodeQemuVmidMoveDisk
    mtunnel: NodesNodeQemuVmidMtunnel
    mtunnelwebsocket: NodesNodeQemuVmidMtunnelwebsocket
    pending: NodesNodeQemuVmidPending
    remote_migrate: NodesNodeQemuVmidRemoteMigrate
    resize: NodesNodeQemuVmidResize
    rrd: NodesNodeQemuVmidRrd
    rrddata: NodesNodeQemuVmidRrddata
    sendkey: NodesNodeQemuVmidSendkey
    snapshot: NodesNodeQemuVmidSnapshot
    spiceproxy: NodesNodeQemuVmidSpiceproxy
    status: NodesNodeQemuVmidStatus
    template: NodesNodeQemuVmidTemplate
    termproxy: NodesNodeQemuVmidTermproxy
    unlink: NodesNodeQemuVmidUnlink
    vncproxy: NodesNodeQemuVmidVncproxy
    vncwebsocket: NodesNodeQemuVmidVncwebsocket
    async def get(self) -> list[dict[str, Any]]: ...
    async def delete(
        self,
        *,
        destroy_unreferenced_disks: _Bool | None = ...,
        purge: _Bool | None = ...,
        skiplock: _Bool | None = ...,
    ) -> str: ...

class NodesNodeQemuVmidAgent:
    """[/nodes/{node}/qemu/{vmid}/agent](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent)"""

    exec: NodesNodeQemuVmidAgentExec
    exec_status: NodesNodeQemuVmidAgentExecStatus
    file_read: NodesNodeQemuVmidAgentFileRead
    file_write: NodesNodeQemuVmidAgentFileWrite
    fsfreeze_freeze: NodesNodeQemuVmidAgentFsfreezeFreeze
    fsfreeze_status: NodesNodeQemuVmidAgentFsfreezeStatus
    fsfreeze_thaw: NodesNodeQemuVmidAgentFsfreezeThaw
    fstrim: NodesNodeQemuVmidAgentFstrim
    get_cpustats: NodesNodeQemuVmidAgentGetCpustats
    get_disks: NodesNodeQemuVmidAgentGetDisks
    get_diskstats: NodesNodeQemuVmidAgentGetDiskstats
    get_fsinfo: NodesNodeQemuVmidAgentGetFsinfo
    get_host_name: NodesNodeQemuVmidAgentGetHostName
    get_load: NodesNodeQemuVmidAgentGetLoad
    get_memory_block_info: NodesNodeQemuVmidAgentGetMemoryBlockInfo
    get_memory_blocks: NodesNodeQemuVmidAgentGetMemoryBlocks
    get_osinfo: NodesNodeQemuVmidAgentGetOsinfo
    get_time: NodesNodeQemuVmidAgentGetTime
    get_timezone: NodesNodeQemuVmidAgentGetTimezone
    get_users: NodesNodeQemuVmidAgentGetUsers
    get_vcpus: NodesNodeQemuVmidAgentGetVcpus
    info: NodesNodeQemuVmidAgentInfo
    network_get_interfaces: NodesNodeQemuVmidAgentNetworkGetInterfaces
    ping: NodesNodeQemuVmidAgentPing
    set_user_password: NodesNodeQemuVmidAgentSetUserPassword
    shutdown: NodesNodeQemuVmidAgentShutdown
    suspend_disk: NodesNodeQemuVmidAgentSuspendDisk
    suspend_hybrid: NodesNodeQemuVmidAgentSuspendHybrid
    suspend_ram: NodesNodeQemuVmidAgentSuspendRam
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        command: Literal["fsfreeze-freeze", "fsfreeze-status", "fsfreeze-thaw", "fstrim", "get-cpustats", "get-disks", "get-diskstats", "get-fsinfo", "get-host-name", "get-load", "get-memory-block-info", "get-memory-blocks", "get-osinfo", "get-time", "get-timezone", "get-users", "get-vcpus", "info", "network-get-interfaces", "ping", "shutdown", "suspend-disk", "suspend-hybrid", "suspend-ram"],
    ) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentExec:
    """[/nodes/{node}/qemu/{vmid}/agent/exec](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/exec)"""

    async def post(
        self,
        *,
        command: list[str],
        input_data: str | None = ...,
    ) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentExecStatus:
    """[/nodes/{node}/qemu/{vmid}/agent/exec-status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/exec-status)"""

    async def get(
        self,
        *,
        pid: int,
    ) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentFileRead:
    """[/nodes/{node}/qemu/{vmid}/agent/file-read](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/file-read)"""

    async def get(
        self,
        *,
        file: str,
        count: int | None = ...,
        decode: _Bool | None = ...,
        offset: int | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentFileWrite:
    """[/nodes/{node}/qemu/{vmid}/agent/file-write](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/file-write)"""

    async def post(
        self,
        *,
        content: str,
        file: str,
        encode: _Bool | None = ...,
    ) -> None: ...
    create = post

class NodesNodeQemuVmidAgentFsfreezeFreeze:
    """[/nodes/{node}/qemu/{vmid}/agent/fsfreeze-freeze](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/fsfreeze-freeze)"""

    async def post(self) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentFsfreezeStatus:
    """[/nodes/{node}/qemu/{vmid}/agent/fsfreeze-status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/fsfreeze-status)"""

    async def post(self) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentFsfreezeThaw:
    """[/nodes/{node}/qemu/{vmid}/agent/fsfreeze-thaw](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/fsfreeze-thaw)"""

    async def post(self) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentFstrim:
    """[/nodes/{node}/qemu/{vmid}/agent/fstrim](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/fstrim)"""

    async def post(self) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentGetCpustats:
    """[/nodes/{node}/qemu/{vmid}/agent/get-cpustats](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-cpustats)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetDisks:
    """[/nodes/{node}/qemu/{vmid}/agent/get-disks](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-disks)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetDiskstats:
    """[/nodes/{node}/qemu/{vmid}/agent/get-diskstats](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-diskstats)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetFsinfo:
    """[/nodes/{node}/qemu/{vmid}/agent/get-fsinfo](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-fsinfo)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetHostName:
    """[/nodes/{node}/qemu/{vmid}/agent/get-host-name](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-host-name)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetLoad:
    """[/nodes/{node}/qemu/{vmid}/agent/get-load](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-load)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetMemoryBlockInfo:
    """[/nodes/{node}/qemu/{vmid}/agent/get-memory-block-info](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-memory-block-info)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetMemoryBlocks:
    """[/nodes/{node}/qemu/{vmid}/agent/get-memory-blocks](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-memory-blocks)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetOsinfo:
    """[/nodes/{node}/qemu/{vmid}/agent/get-osinfo](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-osinfo)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetTime:
    """[/nodes/{node}/qemu/{vmid}/agent/get-time](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-time)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetTimezone:
    """[/nodes/{node}/qemu/{vmid}/agent/get-timezone](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-timezone)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetUsers:
    """[/nodes/{node}/qemu/{vmid}/agent/get-users](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-users)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentGetVcpus:
    """[/nodes/{node}/qemu/{vmid}/agent/get-vcpus](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/get-vcpus)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentInfo:
    """[/nodes/{node}/qemu/{vmid}/agent/info](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/info)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentNetworkGetInterfaces:
    """[/nodes/{node}/qemu/{vmid}/agent/network-get-interfaces](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/network-get-interfaces)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidAgentPing:
    """[/nodes/{node}/qemu/{vmid}/agent/ping](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/ping)"""

    async def post(self) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentSetUserPassword:
    """[/nodes/{node}/qemu/{vmid}/agent/set-user-password](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/set-user-password)"""

    async def post(
        self,
        *,
        password: str,
        username: str,
        crypted: _Bool | None = ...,
    ) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentShutdown:
    """[/nodes/{node}/qemu/{vmid}/agent/shutdown](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/shutdown)"""

    async def post(self) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentSuspendDisk:
    """[/nodes/{node}/qemu/{vmid}/agent/suspend-disk](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/suspend-disk)"""

    async def post(self) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentSuspendHybrid:
    """[/nodes/{node}/qemu/{vmid}/agent/suspend-hybrid](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/suspend-hybrid)"""

    async def post(self) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidAgentSuspendRam:
    """[/nodes/{node}/qemu/{vmid}/agent/suspend-ram](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/agent/suspend-ram)"""

    async def post(self) -> dict[str, Any]: ...
    create = post

class NodesNodeQemuVmidClone:
    """[/nodes/{node}/qemu/{vmid}/clone](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/clone)"""

    async def post(
        self,
        *,
        newid: int,
        bwlimit: int | None = ...,
        description: str | None = ...,
        format: Literal["raw", "qcow2", "vmdk"] | None = ...,
        full: _Bool | None = ...,
        name: str | None = ...,
        pool: str | None = ...,
        snapname: str | None = ...,
        storage: str | None = ...,
        target: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidCloudinit:
    """[/nodes/{node}/qemu/{vmid}/cloudinit](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/cloudinit)"""

    dump: NodesNodeQemuVmidCloudinitDump
    async def get(self) -> list[dict[str, Any]]: ...
    async def put(self) -> None: ...
    set = put

class NodesNodeQemuVmidCloudinitDump:
    """[/nodes/{node}/qemu/{vmid}/cloudinit/dump](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/cloudinit/dump)"""

    async def get(
        self,
        *,
        type: Literal["user", "network", "meta"],
    ) -> str: ...

class NodesNodeQemuVmidConfig:
    """[/nodes/{node}/qemu/{vmid}/config](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/config)"""

    async def get(
        self,
        *,
        current: _Bool | None = ...,
        snapshot: str | None = ...,
    ) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        acpi: _Bool | None = ...,
        affinity: str | None = ...,
        agent: str | None = ...,
        allow_ksm: _Bool | None = ...,
        amd_sev: str | None = ...,
        arch: Literal["x86_64", "aarch64"] | None = ...,
        args: str | None = ...,
        audio0: str | None = ...,
        autostart: _Bool | None = ...,
        background_delay: int | None = ...,
        balloon: int | None = ...,
        bios: Literal["seabios", "ovmf"] | None = ...,
        boot: str | None = ...,
        bootdisk: str | None = ...,
        cdrom: str | None = ...,
        cicustom: str | None = ...,
        cipassword: str | None = ...,
        citype: Literal["configdrive2", "nocloud", "opennebula"] | None = ...,
        ciupgrade: _Bool | None = ...,
        ciuser: str | None = ...,
        cores: int | None = ...,
        cpu: str | None = ...,
        cpulimit: float | None = ...,
        cpuunits: int | None = ...,
        delete: str | None = ...,
        description: str | None = ...,
        digest: str | None = ...,
        efidisk0: str | None = ...,
        force: _Bool | None = ...,
        freeze: _Bool | None = ...,
        hookscript: str | None = ...,
        hotplug: str | None = ...,
        hugepages: Literal["any", "2", "1024"] | None = ...,
        import_working_storage: str | None = ...,
        intel_tdx: str | None = ...,
        ivshmem: str | None = ...,
        keephugepages: _Bool | None = ...,
        keyboard: Literal["de", "de-ch", "da", "en-gb", "en-us", "es", "fi", "fr", "fr-be", "fr-ca", "fr-ch", "hu", "is", "it", "ja", "lt", "mk", "nl", "no", "pl", "pt", "pt-br", "sv", "sl", "tr"] | None = ...,
        kvm: _Bool | None = ...,
        localtime: _Bool | None = ...,
        lock: Literal["backup", "clone", "create", "import", "migrate", "rollback", "snapshot", "snapshot-delete", "suspending", "suspended"] | None = ...,
        machine: str | None = ...,
        memory: str | None = ...,
        migrate_downtime: float | None = ...,
        migrate_speed: int | None = ...,
        name: str | None = ...,
        nameserver: str | None = ...,
        numa: _Bool | None = ...,
        onboot: _Bool | None = ...,
        ostype: Literal["other", "wxp", "w2k", "w2k3", "w2k8", "wvista", "win7", "win8", "win10", "win11", "l24", "l26", "solaris"] | None = ...,
        protection: _Bool | None = ...,
        reboot: _Bool | None = ...,
        revert: str | None = ...,
        rng0: str | None = ...,
        scsihw: Literal["lsi", "lsi53c810", "virtio-scsi-pci", "virtio-scsi-single", "megasas", "pvscsi"] | None = ...,
        searchdomain: str | None = ...,
        shares: int | None = ...,
        skiplock: _Bool | None = ...,
        smbios1: str | None = ...,
        smp: int | None = ...,
        sockets: int | None = ...,
        spice_enhancements: str | None = ...,
        sshkeys: str | None = ...,
        startdate: str | None = ...,
        startup: str | None = ...,
        tablet: _Bool | None = ...,
        tags: str | None = ...,
        tdf: _Bool | None = ...,
        template: _Bool | None = ...,
        tpmstate0: str | None = ...,
        vcpus: int | None = ...,
        vga: str | None = ...,
        vmgenid: str | None = ...,
        vmstatestorage: str | None = ...,
        watchdog: str | None = ...,
        **kwargs: Any,  # hostpci[n], ide[n], ipconfig[n], net[n], numa[n], parallel[n], sata[n], scsi[n], serial[n], unused[n], usb[n], virtio[n], virtiofs[n]
    ) -> str: ...
    create = post
    async def put(
        self,
        *,
        acpi: _Bool | None = ...,
        affinity: str | None = ...,
        agent: str | None = ...,
        allow_ksm: _Bool | None = ...,
        amd_sev: str | None = ...,
        arch: Literal["x86_64", "aarch64"] | None = ...,
        args: str | None = ...,
        audio0: str | None = ...,
        autostart: _Bool | None = ...,
        balloon: int | None = ...,
        bios: Literal["seabios", "ovmf"] | None = ...,
        boot: str | None = ...,
        bootdisk: str | None = ...,
        cdrom: str | None = ...,
        cicustom: str | None = ...,
        cipassword: str | None = ...,
        citype: Literal["configdrive2", "nocloud", "opennebula"] | None = ...,
        ciupgrade: _Bool | None = ...,
        ciuser: str | None = ...,
        cores: int | None = ...,
        cpu: str | None = ...,
        cpulimit: float | None = ...,
        cpuunits: int | None = ...,
        delete: str | None = ...,
        description: str | None = ...,
        digest: str | None = ...,
        efidisk0: str | None = ...,
        force: _Bool | None = ...,
        freeze: _Bool | None = ...,
        hookscript: str | None = ...,
        hotplug: str | None = ...,
        hugepages: Literal["any", "2", "1024"] | None = ...,
        intel_tdx: str | None = ...,
        ivshmem: str | None = ...,
        keephugepages: _Bool | None = ...,
        keyboard: Literal["de", "de-ch", "da", "en-gb", "en-us", "es", "fi", "fr", "fr-be", "fr-ca", "fr-ch", "hu", "is", "it", "ja", "lt", "mk", "nl", "no", "pl", "pt", "pt-br", "sv", "sl", "tr"] | None = ...,
        kvm: _Bool | None = ...,
        localtime: _Bool | None = ...,
        lock: Literal["backup", "clone", "create", "import", "migrate", "rollback", "snapshot", "snapshot-delete", "suspending", "suspended"] | None = ...,
        machine: str | None = ...,
        memory: str | None = ...,
        migrate_downtime: float | None = ...,
        migrate_speed: int | None = ...,
        name: str | None = ...,
        nameserver: str | None = ...,
        numa: _Bool | None = ...,
        onboot: _Bool | None = ...,
        ostype: Literal["other", "wxp", "w2k", "w2k3", "w2k8", "wvista", "win7", "win8", "win10", "win11", "l24", "l26", "solaris"] | None = ...,
        protection: _Bool | None = ...,
        reboot: _Bool | None = ...,
        revert: str | None = ...,
        rng0: str | None = ...,
        scsihw: Literal["lsi", "lsi53c810", "virtio-scsi-pci", "virtio-scsi-single", "megasas", "pvscsi"] | None = ...,
        searchdomain: str | None = ...,
        shares: int | None = ...,
        skiplock: _Bool | None = ...,
        smbios1: str | None = ...,
        smp: int | None = ...,
        sockets: int | None = ...,
        spice_enhancements: str | None = ...,
        sshkeys: str | None = ...,
        startdate: str | None = ...,
        startup: str | None = ...,
        tablet: _Bool | None = ...,
        tags: str | None = ...,
        tdf: _Bool | None = ...,
        template: _Bool | None = ...,
        tpmstate0: str | None = ...,
        vcpus: int | None = ...,
        vga: str | None = ...,
        vmgenid: str | None = ...,
        vmstatestorage: str | None = ...,
        watchdog: str | None = ...,
        **kwargs: Any,  # hostpci[n], ide[n], ipconfig[n], net[n], numa[n], parallel[n], sata[n], scsi[n], serial[n], unused[n], usb[n], virtio[n], virtiofs[n]
    ) -> None: ...
    set = put

class NodesNodeQemuVmidDbusVmstate:
    """[/nodes/{node}/qemu/{vmid}/dbus-vmstate](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/dbus-vmstate)"""

    async def post(
        self,
        *,
        action: Literal["start", "stop"],
    ) -> None: ...
    create = post

class NodesNodeQemuVmidFeature:
    """[/nodes/{node}/qemu/{vmid}/feature](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/feature)"""

    async def get(
        self,
        *,
        feature: Literal["snapshot", "clone", "copy"],
        snapname: str | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeQemuVmidFirewall:
    """[/nodes/{node}/qemu/{vmid}/firewall](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall)"""

    aliases: NodesNodeQemuVmidFirewallAliases
    ipset: NodesNodeQemuVmidFirewallIpset
    log: NodesNodeQemuVmidFirewallLog
    options: NodesNodeQemuVmidFirewallOptions
    refs: NodesNodeQemuVmidFirewallRefs
    rules: NodesNodeQemuVmidFirewallRules
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeQemuVmidFirewallAliases:
    """[/nodes/{node}/qemu/{vmid}/firewall/aliases](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/aliases)"""

    def __call__(self, name: str | int) -> NodesNodeQemuVmidFirewallAliasesName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        cidr: str,
        name: str,
        comment: str | None = ...,
    ) -> None: ...
    create = post

class NodesNodeQemuVmidFirewallAliasesName:
    """[/nodes/{node}/qemu/{vmid}/firewall/aliases/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/aliases/{name})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        cidr: str | None = ...,
        comment: str | None = ...,
        digest: str | None = ...,
        rename: str | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class NodesNodeQemuVmidFirewallIpset:
    """[/nodes/{node}/qemu/{vmid}/firewall/ipset](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/ipset)"""

    def __call__(self, name: str | int) -> NodesNodeQemuVmidFirewallIpsetName: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        name: str,
        comment: str | None = ...,
        digest: str | None = ...,
        rename: str | None = ...,
    ) -> None: ...
    create = post

class NodesNodeQemuVmidFirewallIpsetName:
    """[/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/ipset/{name})"""

    def __call__(self, cidr: str | int) -> NodesNodeQemuVmidFirewallIpsetNameCidr: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        cidr: str,
        comment: str | None = ...,
        nomatch: _Bool | None = ...,
    ) -> None: ...
    create = post
    async def delete(
        self,
        *,
        force: _Bool | None = ...,
    ) -> None: ...

class NodesNodeQemuVmidFirewallIpsetNameCidr:
    """[/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}/{cidr}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}/{cidr})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        comment: str | None = ...,
        digest: str | None = ...,
        nomatch: _Bool | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class NodesNodeQemuVmidFirewallLog:
    """[/nodes/{node}/qemu/{vmid}/firewall/log](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/log)"""

    async def get(
        self,
        *,
        limit: int | None = ...,
        since: int | None = ...,
        start: int | None = ...,
        until: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeQemuVmidFirewallOptions:
    """[/nodes/{node}/qemu/{vmid}/firewall/options](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/options)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        dhcp: _Bool | None = ...,
        digest: str | None = ...,
        enable: _Bool | None = ...,
        ipfilter: _Bool | None = ...,
        log_level_in: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        log_level_out: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macfilter: _Bool | None = ...,
        ndp: _Bool | None = ...,
        policy_in: Literal["ACCEPT", "REJECT", "DROP"] | None = ...,
        policy_out: Literal["ACCEPT", "REJECT", "DROP"] | None = ...,
        radv: _Bool | None = ...,
    ) -> None: ...
    set = put

class NodesNodeQemuVmidFirewallRefs:
    """[/nodes/{node}/qemu/{vmid}/firewall/refs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/refs)"""

    async def get(
        self,
        *,
        type: Literal["alias", "ipset"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeQemuVmidFirewallRules:
    """[/nodes/{node}/qemu/{vmid}/firewall/rules](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/rules)"""

    def __call__(self, pos: str | int) -> NodesNodeQemuVmidFirewallRulesPos: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        action: str,
        type: Literal["in", "out", "forward", "group"],
        comment: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        pos: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
    ) -> None: ...
    create = post

class NodesNodeQemuVmidFirewallRulesPos:
    """[/nodes/{node}/qemu/{vmid}/firewall/rules/{pos}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/firewall/rules/{pos})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        action: str | None = ...,
        comment: str | None = ...,
        delete: str | None = ...,
        dest: str | None = ...,
        digest: str | None = ...,
        dport: str | None = ...,
        enable: int | None = ...,
        icmp_type: str | None = ...,
        iface: str | None = ...,
        log: Literal["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug", "nolog"] | None = ...,
        macro: str | None = ...,
        moveto: int | None = ...,
        proto: str | None = ...,
        source: str | None = ...,
        sport: str | None = ...,
        type: Literal["in", "out", "forward", "group"] | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class NodesNodeQemuVmidMigrate:
    """[/nodes/{node}/qemu/{vmid}/migrate](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/migrate)"""

    async def get(
        self,
        *,
        target: str | None = ...,
    ) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        target: str,
        bwlimit: int | None = ...,
        force: _Bool | None = ...,
        migration_network: str | None = ...,
        migration_type: Literal["secure", "insecure"] | None = ...,
        online: _Bool | None = ...,
        skip_config_check: _Bool | None = ...,
        targetstorage: str | None = ...,
        with_conntrack_state: _Bool | None = ...,
        with_local_disks: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidMonitor:
    """[/nodes/{node}/qemu/{vmid}/monitor](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/monitor)"""

    async def post(
        self,
        *,
        command: str,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidMoveDisk:
    """[/nodes/{node}/qemu/{vmid}/move_disk](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/move_disk)"""

    async def post(
        self,
        *,
        disk: Literal["ide0", "ide1", "ide2", "ide3", "scsi0", "scsi1", "scsi2", "scsi3", "scsi4", "scsi5", "scsi6", "scsi7", "scsi8", "scsi9", "scsi10", "scsi11", "scsi12", "scsi13", "scsi14", "scsi15", "scsi16", "scsi17", "scsi18", "scsi19", "scsi20", "scsi21", "scsi22", "scsi23", "scsi24", "scsi25", "scsi26", "scsi27", "scsi28", "scsi29", "scsi30", "virtio0", "virtio1", "virtio2", "virtio3", "virtio4", "virtio5", "virtio6", "virtio7", "virtio8", "virtio9", "virtio10", "virtio11", "virtio12", "virtio13", "virtio14", "virtio15", "sata0", "sata1", "sata2", "sata3", "sata4", "sata5", "efidisk0", "tpmstate0", "unused0", "unused1", "unused2", "unused3", "unused4", "unused5", "unused6", "unused7", "unused8", "unused9", "unused10", "unused11", "unused12", "unused13", "unused14", "unused15", "unused16", "unused17", "unused18", "unused19", "unused20", "unused21", "unused22", "unused23", "unused24", "unused25", "unused26", "unused27", "unused28", "unused29", "unused30", "unused31", "unused32", "unused33", "unused34", "unused35", "unused36", "unused37", "unused38", "unused39", "unused40", "unused41", "unused42", "unused43", "unused44", "unused45", "unused46", "unused47", "unused48", "unused49", "unused50", "unused51", "unused52", "unused53", "unused54", "unused55", "unused56", "unused57", "unused58", "unused59", "unused60", "unused61", "unused62", "unused63", "unused64", "unused65", "unused66", "unused67", "unused68", "unused69", "unused70", "unused71", "unused72", "unused73", "unused74", "unused75", "unused76", "unused77", "unused78", "unused79", "unused80", "unused81", "unused82", "unused83", "unused84", "unused85", "unused86", "unused87", "unused88", "unused89", "unused90", "unused91", "unused92", "unused93", "unused94", "unused95", "unused96", "unused97", "unused98", "unused99", "unused100", "unused101", "unused102", "unused103", "unused104", "unused105", "unused106", "unused107", "unused108", "unused109", "unused110", "unused111", "unused112", "unused113", "unused114", "unused115", "unused116", "unused117", "unused118", "unused119", "unused120", "unused121", "unused122", "unused123", "unused124", "unused125", "unused126", "unused127", "unused128", "unused129", "unused130", "unused131", "unused132", "unused133", "unused134", "unused135", "unused136", "unused137", "unused138", "unused139", "unused140", "unused141", "unused142", "unused143", "unused144", "unused145", "unused146", "unused147", "unused148", "unused149", "unused150", "unused151", "unused152", "unused153", "unused154", "unused155", "unused156", "unused157", "unused158", "unused159", "unused160", "unused161", "unused162", "unused163", "unused164", "unused165", "unused166", "unused167", "unused168", "unused169", "unused170", "unused171", "unused172", "unused173", "unused174", "unused175", "unused176", "unused177", "unused178", "unused179", "unused180", "unused181", "unused182", "unused183", "unused184", "unused185", "unused186", "unused187", "unused188", "unused189", "unused190", "unused191", "unused192", "unused193", "unused194", "unused195", "unused196", "unused197", "unused198", "unused199", "unused200", "unused201", "unused202", "unused203", "unused204", "unused205", "unused206", "unused207", "unused208", "unused209", "unused210", "unused211", "unused212", "unused213", "unused214", "unused215", "unused216", "unused217", "unused218", "unused219", "unused220", "unused221", "unused222", "unused223", "unused224", "unused225", "unused226", "unused227", "unused228", "unused229", "unused230", "unused231", "unused232", "unused233", "unused234", "unused235", "unused236", "unused237", "unused238", "unused239", "unused240", "unused241", "unused242", "unused243", "unused244", "unused245", "unused246", "unused247", "unused248", "unused249", "unused250", "unused251", "unused252", "unused253", "unused254", "unused255"],
        bwlimit: int | None = ...,
        delete: _Bool | None = ...,
        digest: str | None = ...,
        format: Literal["raw", "qcow2", "vmdk"] | None = ...,
        storage: str | None = ...,
        target_digest: str | None = ...,
        target_disk: Literal["ide0", "ide1", "ide2", "ide3", "scsi0", "scsi1", "scsi2", "scsi3", "scsi4", "scsi5", "scsi6", "scsi7", "scsi8", "scsi9", "scsi10", "scsi11", "scsi12", "scsi13", "scsi14", "scsi15", "scsi16", "scsi17", "scsi18", "scsi19", "scsi20", "scsi21", "scsi22", "scsi23", "scsi24", "scsi25", "scsi26", "scsi27", "scsi28", "scsi29", "scsi30", "virtio0", "virtio1", "virtio2", "virtio3", "virtio4", "virtio5", "virtio6", "virtio7", "virtio8", "virtio9", "virtio10", "virtio11", "virtio12", "virtio13", "virtio14", "virtio15", "sata0", "sata1", "sata2", "sata3", "sata4", "sata5", "efidisk0", "tpmstate0", "unused0", "unused1", "unused2", "unused3", "unused4", "unused5", "unused6", "unused7", "unused8", "unused9", "unused10", "unused11", "unused12", "unused13", "unused14", "unused15", "unused16", "unused17", "unused18", "unused19", "unused20", "unused21", "unused22", "unused23", "unused24", "unused25", "unused26", "unused27", "unused28", "unused29", "unused30", "unused31", "unused32", "unused33", "unused34", "unused35", "unused36", "unused37", "unused38", "unused39", "unused40", "unused41", "unused42", "unused43", "unused44", "unused45", "unused46", "unused47", "unused48", "unused49", "unused50", "unused51", "unused52", "unused53", "unused54", "unused55", "unused56", "unused57", "unused58", "unused59", "unused60", "unused61", "unused62", "unused63", "unused64", "unused65", "unused66", "unused67", "unused68", "unused69", "unused70", "unused71", "unused72", "unused73", "unused74", "unused75", "unused76", "unused77", "unused78", "unused79", "unused80", "unused81", "unused82", "unused83", "unused84", "unused85", "unused86", "unused87", "unused88", "unused89", "unused90", "unused91", "unused92", "unused93", "unused94", "unused95", "unused96", "unused97", "unused98", "unused99", "unused100", "unused101", "unused102", "unused103", "unused104", "unused105", "unused106", "unused107", "unused108", "unused109", "unused110", "unused111", "unused112", "unused113", "unused114", "unused115", "unused116", "unused117", "unused118", "unused119", "unused120", "unused121", "unused122", "unused123", "unused124", "unused125", "unused126", "unused127", "unused128", "unused129", "unused130", "unused131", "unused132", "unused133", "unused134", "unused135", "unused136", "unused137", "unused138", "unused139", "unused140", "unused141", "unused142", "unused143", "unused144", "unused145", "unused146", "unused147", "unused148", "unused149", "unused150", "unused151", "unused152", "unused153", "unused154", "unused155", "unused156", "unused157", "unused158", "unused159", "unused160", "unused161", "unused162", "unused163", "unused164", "unused165", "unused166", "unused167", "unused168", "unused169", "unused170", "unused171", "unused172", "unused173", "unused174", "unused175", "unused176", "unused177", "unused178", "unused179", "unused180", "unused181", "unused182", "unused183", "unused184", "unused185", "unused186", "unused187", "unused188", "unused189", "unused190", "unused191", "unused192", "unused193", "unused194", "unused195", "unused196", "unused197", "unused198", "unused199", "unused200", "unused201", "unused202", "unused203", "unused204", "unused205", "unused206", "unused207", "unused208", "unused209", "unused210", "unused211", "unused212", "unused213", "unused214", "unused215", "unused216", "unused217", "unused218", "unused219", "unused220", "unused221", "unused222", "unused223", "unused224", "unused225", "unused226", "unused227", "unused228", "unused229", "unused230", "unused231", "unused232", "unused233", "unused234", "unused235", "unused236", "unused237", "unused238", "unused239", "unused240", "unused241", "unused242", "unused243", "unused244", "unused245", "unused246", "unused247", "unused248", "unused249", "unused250", "unused251", "unused252", "unused253", "unused254", "unused255"] | None = ...,
        target_vmid: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidMtunnel:
    """[/nodes/{node}/qemu/{vmid}/mtunnel](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/mtunnel)"""

    async def post(
        self,
        *,
        bridges: str | None = ...,
        storages: str | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeQemuVmidMtunnelwebsocket:
    """[/nodes/{node}/qemu/{vmid}/mtunnelwebsocket](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/mtunnelwebsocket)"""

    async def get(
        self,
        *,
        socket: str,
        ticket: str,
    ) -> dict[str, Any]: ...

class NodesNodeQemuVmidPending:
    """[/nodes/{node}/qemu/{vmid}/pending](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/pending)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeQemuVmidRemoteMigrate:
    """[/nodes/{node}/qemu/{vmid}/remote_migrate](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/remote_migrate)"""

    async def post(
        self,
        *,
        target_bridge: str,
        target_endpoint: str,
        target_storage: str,
        allow_new_uid: _Bool | None = ...,
        bwlimit: int | None = ...,
        delete: _Bool | None = ...,
        online: _Bool | None = ...,
        target_vmid: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidResize:
    """[/nodes/{node}/qemu/{vmid}/resize](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/resize)"""

    async def put(
        self,
        *,
        disk: Literal["ide0", "ide1", "ide2", "ide3", "scsi0", "scsi1", "scsi2", "scsi3", "scsi4", "scsi5", "scsi6", "scsi7", "scsi8", "scsi9", "scsi10", "scsi11", "scsi12", "scsi13", "scsi14", "scsi15", "scsi16", "scsi17", "scsi18", "scsi19", "scsi20", "scsi21", "scsi22", "scsi23", "scsi24", "scsi25", "scsi26", "scsi27", "scsi28", "scsi29", "scsi30", "virtio0", "virtio1", "virtio2", "virtio3", "virtio4", "virtio5", "virtio6", "virtio7", "virtio8", "virtio9", "virtio10", "virtio11", "virtio12", "virtio13", "virtio14", "virtio15", "sata0", "sata1", "sata2", "sata3", "sata4", "sata5", "efidisk0", "tpmstate0"],
        size: str,
        digest: str | None = ...,
        skiplock: _Bool | None = ...,
    ) -> str: ...
    set = put

class NodesNodeQemuVmidRrd:
    """[/nodes/{node}/qemu/{vmid}/rrd](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/rrd)"""

    async def get(
        self,
        *,
        ds: str,
        timeframe: Literal["hour", "day", "week", "month", "year"],
        cf: Literal["AVERAGE", "MAX"] | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeQemuVmidRrddata:
    """[/nodes/{node}/qemu/{vmid}/rrddata](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/rrddata)"""

    async def get(
        self,
        *,
        timeframe: Literal["hour", "day", "week", "month", "year"],
        cf: Literal["AVERAGE", "MAX"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeQemuVmidSendkey:
    """[/nodes/{node}/qemu/{vmid}/sendkey](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/sendkey)"""

    async def put(
        self,
        *,
        key: str,
        skiplock: _Bool | None = ...,
    ) -> None: ...
    set = put

class NodesNodeQemuVmidSnapshot:
    """[/nodes/{node}/qemu/{vmid}/snapshot](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/snapshot)"""

    def __call__(self, snapname: str | int) -> NodesNodeQemuVmidSnapshotSnapname: ...
    async def get(self) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        snapname: str,
        description: str | None = ...,
        vmstate: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidSnapshotSnapname:
    """[/nodes/{node}/qemu/{vmid}/snapshot/{snapname}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/snapshot/{snapname})"""

    config: NodesNodeQemuVmidSnapshotSnapnameConfig
    rollback: NodesNodeQemuVmidSnapshotSnapnameRollback
    async def get(self) -> list[dict[str, Any]]: ...
    async def delete(
        self,
        *,
        force: _Bool | None = ...,
    ) -> str: ...

class NodesNodeQemuVmidSnapshotSnapnameConfig:
    """[/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/config](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/config)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        description: str | None = ...,
    ) -> None: ...
    set = put

class NodesNodeQemuVmidSnapshotSnapnameRollback:
    """[/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/rollback](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/rollback)"""

    async def post(
        self,
        *,
        start: _Bool | None = ...,
        sync_time_on_resume: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidSpiceproxy:
    """[/nodes/{node}/qemu/{vmid}/spiceproxy](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/spiceproxy)"""

    async def post(
        self,
        *,
        proxy: str | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeQemuVmidStatus:
    """[/nodes/{node}/qemu/{vmid}/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/status)"""

    current: NodesNodeQemuVmidStatusCurrent
    reboot: NodesNodeQemuVmidStatusReboot
    reset: NodesNodeQemuVmidStatusReset
    resume: NodesNodeQemuVmidStatusResume
    shutdown: NodesNodeQemuVmidStatusShutdown
    start: NodesNodeQemuVmidStatusStart
    stop: NodesNodeQemuVmidStatusStop
    suspend: NodesNodeQemuVmidStatusSuspend
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeQemuVmidStatusCurrent:
    """[/nodes/{node}/qemu/{vmid}/status/current](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/status/current)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeQemuVmidStatusReboot:
    """[/nodes/{node}/qemu/{vmid}/status/reboot](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/status/reboot)"""

    async def post(
        self,
        *,
        timeout: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidStatusReset:
    """[/nodes/{node}/qemu/{vmid}/status/reset](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/status/reset)"""

    async def post(
        self,
        *,
        skiplock: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidStatusResume:
    """[/nodes/{node}/qemu/{vmid}/status/resume](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/status/resume)"""

    async def post(
        self,
        *,
        nocheck: _Bool | None = ...,
        skiplock: _Bool | None = ...,
        sync_time_on_resume: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidStatusShutdown:
    """[/nodes/{node}/qemu/{vmid}/status/shutdown](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/status/shutdown)"""

    async def post(
        self,
        *,
        forceStop: _Bool | None = ...,
        keepActive: _Bool | None = ...,
        skiplock: _Bool | None = ...,
        timeout: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidStatusStart:
    """[/nodes/{node}/qemu/{vmid}/status/start](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/status/start)"""

    async def post(
        self,
        *,
        force_cpu: str | None = ...,
        machine: str | None = ...,
        migratedfrom: str | None = ...,
        migration_network: str | None = ...,
        migration_type: Literal["secure", "insecure"] | None = ...,
        nets_host_mtu: str | None = ...,
        skiplock: _Bool | None = ...,
        stateuri: str | None = ...,
        sync_time_on_resume: _Bool | None = ...,
        targetstorage: str | None = ...,
        timeout: int | None = ...,
        with_conntrack_state: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidStatusStop:
    """[/nodes/{node}/qemu/{vmid}/status/stop](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/status/stop)"""

    async def post(
        self,
        *,
        keepActive: _Bool | None = ...,
        migratedfrom: str | None = ...,
        overrule_shutdown: _Bool | None = ...,
        skiplock: _Bool | None = ...,
        timeout: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidStatusSuspend:
    """[/nodes/{node}/qemu/{vmid}/status/suspend](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/status/suspend)"""

    async def post(
        self,
        *,
        skiplock: _Bool | None = ...,
        statestorage: str | None = ...,
        todisk: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidTemplate:
    """[/nodes/{node}/qemu/{vmid}/template](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/template)"""

    async def post(
        self,
        *,
        disk: Literal["ide0", "ide1", "ide2", "ide3", "scsi0", "scsi1", "scsi2", "scsi3", "scsi4", "scsi5", "scsi6", "scsi7", "scsi8", "scsi9", "scsi10", "scsi11", "scsi12", "scsi13", "scsi14", "scsi15", "scsi16", "scsi17", "scsi18", "scsi19", "scsi20", "scsi21", "scsi22", "scsi23", "scsi24", "scsi25", "scsi26", "scsi27", "scsi28", "scsi29", "scsi30", "virtio0", "virtio1", "virtio2", "virtio3", "virtio4", "virtio5", "virtio6", "virtio7", "virtio8", "virtio9", "virtio10", "virtio11", "virtio12", "virtio13", "virtio14", "virtio15", "sata0", "sata1", "sata2", "sata3", "sata4", "sata5", "efidisk0", "tpmstate0"] | None = ...,
    ) -> str: ...
    create = post

class NodesNodeQemuVmidTermproxy:
    """[/nodes/{node}/qemu/{vmid}/termproxy](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/termproxy)"""

    async def post(
        self,
        *,
        serial: Literal["serial0", "serial1", "serial2", "serial3"] | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeQemuVmidUnlink:
    """[/nodes/{node}/qemu/{vmid}/unlink](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/unlink)"""

    async def put(
        self,
        *,
        idlist: str,
        force: _Bool | None = ...,
    ) -> None: ...
    set = put

class NodesNodeQemuVmidVncproxy:
    """[/nodes/{node}/qemu/{vmid}/vncproxy](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/vncproxy)"""

    async def post(
        self,
        *,
        generate_password: _Bool | None = ...,
        websocket: _Bool | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeQemuVmidVncwebsocket:
    """[/nodes/{node}/qemu/{vmid}/vncwebsocket](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/qemu/{vmid}/vncwebsocket)"""

    async def get(
        self,
        *,
        port: int,
        vncticket: str,
    ) -> dict[str, Any]: ...

class NodesNodeQueryOciRepoTags:
    """[/nodes/{node}/query-oci-repo-tags](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/query-oci-repo-tags)"""

    async def get(
        self,
        *,
        reference: str,
    ) -> list[str]: ...

class NodesNodeQueryUrlMetadata:
    """[/nodes/{node}/query-url-metadata](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/query-url-metadata)"""

    async def get(
        self,
        *,
        url: str,
        verify_certificates: _Bool | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeReplication:
    """[/nodes/{node}/replication](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/replication)"""

    def __call__(self, id: str | int) -> NodesNodeReplicationId: ...
    async def get(
        self,
        *,
        guest: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeReplicationId:
    """[/nodes/{node}/replication/{id}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/replication/{id})"""

    log: NodesNodeReplicationIdLog
    schedule_now: NodesNodeReplicationIdScheduleNow
    status: NodesNodeReplicationIdStatus
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeReplicationIdLog:
    """[/nodes/{node}/replication/{id}/log](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/replication/{id}/log)"""

    async def get(
        self,
        *,
        limit: int | None = ...,
        start: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeReplicationIdScheduleNow:
    """[/nodes/{node}/replication/{id}/schedule_now](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/replication/{id}/schedule_now)"""

    async def post(self) -> str: ...
    create = post

class NodesNodeReplicationIdStatus:
    """[/nodes/{node}/replication/{id}/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/replication/{id}/status)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeReport:
    """[/nodes/{node}/report](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/report)"""

    async def get(self) -> str: ...

class NodesNodeRrd:
    """[/nodes/{node}/rrd](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/rrd)"""

    async def get(
        self,
        *,
        ds: str,
        timeframe: Literal["hour", "day", "week", "month", "year", "decade"],
        cf: Literal["AVERAGE", "MAX"] | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeRrddata:
    """[/nodes/{node}/rrddata](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/rrddata)"""

    async def get(
        self,
        *,
        timeframe: Literal["hour", "day", "week", "month", "year", "decade"],
        cf: Literal["AVERAGE", "MAX"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeSan:
    """[/nodes/{node}/san](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/san)"""

    iscsi: NodesNodeSanIscsi
    luns: NodesNodeSanLuns
    nvmeof: NodesNodeSanNvmeof
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSanIscsi:
    """[/nodes/{node}/san/iscsi](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/san/iscsi)"""

    status: NodesNodeSanIscsiStatus
    target: NodesNodeSanIscsiTarget
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSanIscsiStatus:
    """[/nodes/{node}/san/iscsi/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/san/iscsi/status)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeSanIscsiTarget:
    """[/nodes/{node}/san/iscsi/target](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/san/iscsi/target)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSanLuns:
    """[/nodes/{node}/san/luns](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/san/luns)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSanNvmeof:
    """[/nodes/{node}/san/nvmeof](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/san/nvmeof)"""

    controller: NodesNodeSanNvmeofController
    status: NodesNodeSanNvmeofStatus
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSanNvmeofController:
    """[/nodes/{node}/san/nvmeof/controller](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/san/nvmeof/controller)"""

    def __call__(self, controller: str | int) -> NodesNodeSanNvmeofControllerController: ...
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSanNvmeofControllerController:
    """[/nodes/{node}/san/nvmeof/controller/{controller}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/san/nvmeof/controller/{controller})"""

    async def delete(
        self,
        *,
        portal: str | None = ...,
        subsysnqn: str | None = ...,
    ) -> str: ...

class NodesNodeSanNvmeofStatus:
    """[/nodes/{node}/san/nvmeof/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/san/nvmeof/status)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeScan:
    """[/nodes/{node}/scan](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/scan)"""

    cifs: NodesNodeScanCifs
    iscsi: NodesNodeScanIscsi
    lvm: NodesNodeScanLvm
    lvmthin: NodesNodeScanLvmthin
    nfs: NodesNodeScanNfs
    nvmeof: NodesNodeScanNvmeof
    pbs: NodesNodeScanPbs
    zfs: NodesNodeScanZfs
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeScanCifs:
    """[/nodes/{node}/scan/cifs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/scan/cifs)"""

    async def get(
        self,
        *,
        server: str,
        domain: str | None = ...,
        password: str | None = ...,
        username: str | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeScanIscsi:
    """[/nodes/{node}/scan/iscsi](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/scan/iscsi)"""

    async def get(
        self,
        *,
        portal: str,
    ) -> list[dict[str, Any]]: ...

class NodesNodeScanLvm:
    """[/nodes/{node}/scan/lvm](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/scan/lvm)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeScanLvmthin:
    """[/nodes/{node}/scan/lvmthin](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/scan/lvmthin)"""

    async def get(
        self,
        *,
        vg: str,
    ) -> list[dict[str, Any]]: ...

class NodesNodeScanNfs:
    """[/nodes/{node}/scan/nfs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/scan/nfs)"""

    async def get(
        self,
        *,
        server: str,
    ) -> list[dict[str, Any]]: ...

class NodesNodeScanNvmeof:
    """[/nodes/{node}/scan/nvmeof](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/scan/nvmeof)"""

    async def get(
        self,
        *,
        portal: str,
    ) -> list[dict[str, Any]]: ...

class NodesNodeScanPbs:
    """[/nodes/{node}/scan/pbs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/scan/pbs)"""

    async def get(
        self,
        *,
        password: str,
        server: str,
        username: str,
        fingerprint: str | None = ...,
        port: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeScanZfs:
    """[/nodes/{node}/scan/zfs](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/scan/zfs)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdn:
    """[/nodes/{node}/sdn](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn)"""

    fabrics: NodesNodeSdnFabrics
    vnets: NodesNodeSdnVnets
    zones: NodesNodeSdnZones
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnFabrics:
    """[/nodes/{node}/sdn/fabrics](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/fabrics)"""

    def __call__(self, fabric: str | int) -> NodesNodeSdnFabricsFabric: ...

class NodesNodeSdnFabricsFabric:
    """[/nodes/{node}/sdn/fabrics/{fabric}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/fabrics/{fabric})"""

    interfaces: NodesNodeSdnFabricsFabricInterfaces
    neighbors: NodesNodeSdnFabricsFabricNeighbors
    routes: NodesNodeSdnFabricsFabricRoutes
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnFabricsFabricInterfaces:
    """[/nodes/{node}/sdn/fabrics/{fabric}/interfaces](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/fabrics/{fabric}/interfaces)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnFabricsFabricNeighbors:
    """[/nodes/{node}/sdn/fabrics/{fabric}/neighbors](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/fabrics/{fabric}/neighbors)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnFabricsFabricRoutes:
    """[/nodes/{node}/sdn/fabrics/{fabric}/routes](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/fabrics/{fabric}/routes)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnVnets:
    """[/nodes/{node}/sdn/vnets](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/vnets)"""

    def __call__(self, vnet: str | int) -> NodesNodeSdnVnetsVnet: ...

class NodesNodeSdnVnetsVnet:
    """[/nodes/{node}/sdn/vnets/{vnet}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/vnets/{vnet})"""

    mac_vrf: NodesNodeSdnVnetsVnetMacVrf
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnVnetsVnetMacVrf:
    """[/nodes/{node}/sdn/vnets/{vnet}/mac-vrf](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/vnets/{vnet}/mac-vrf)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnZones:
    """[/nodes/{node}/sdn/zones](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/zones)"""

    def __call__(self, zone: str | int) -> NodesNodeSdnZonesZone: ...
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnZonesZone:
    """[/nodes/{node}/sdn/zones/{zone}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/zones/{zone})"""

    bridges: NodesNodeSdnZonesZoneBridges
    content: NodesNodeSdnZonesZoneContent
    ip_vrf: NodesNodeSdnZonesZoneIpVrf
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnZonesZoneBridges:
    """[/nodes/{node}/sdn/zones/{zone}/bridges](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/zones/{zone}/bridges)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnZonesZoneContent:
    """[/nodes/{node}/sdn/zones/{zone}/content](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/zones/{zone}/content)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeSdnZonesZoneIpVrf:
    """[/nodes/{node}/sdn/zones/{zone}/ip-vrf](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/sdn/zones/{zone}/ip-vrf)"""

    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeServices:
    """[/nodes/{node}/services](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/services)"""

    def __call__(self, service: str | int) -> NodesNodeServicesService: ...
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeServicesService:
    """[/nodes/{node}/services/{service}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/services/{service})"""

    reload: NodesNodeServicesServiceReload
    restart: NodesNodeServicesServiceRestart
    start: NodesNodeServicesServiceStart
    state: NodesNodeServicesServiceState
    stop: NodesNodeServicesServiceStop
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeServicesServiceReload:
    """[/nodes/{node}/services/{service}/reload](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/services/{service}/reload)"""

    async def post(self) -> str: ...
    create = post

class NodesNodeServicesServiceRestart:
    """[/nodes/{node}/services/{service}/restart](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/services/{service}/restart)"""

    async def post(self) -> str: ...
    create = post

class NodesNodeServicesServiceStart:
    """[/nodes/{node}/services/{service}/start](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/services/{service}/start)"""

    async def post(self) -> str: ...
    create = post

class NodesNodeServicesServiceState:
    """[/nodes/{node}/services/{service}/state](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/services/{service}/state)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeServicesServiceStop:
    """[/nodes/{node}/services/{service}/stop](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/services/{service}/stop)"""

    async def post(self) -> str: ...
    create = post

class NodesNodeSpiceshell:
    """[/nodes/{node}/spiceshell](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/spiceshell)"""

    async def post(
        self,
        *,
        cmd: Literal["ceph_install", "login", "upgrade"] | None = ...,
        cmd_opts: str | None = ...,
        proxy: str | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeStartall:
    """[/nodes/{node}/startall](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/startall)"""

    async def post(
        self,
        *,
        force: _Bool | None = ...,
        vms: str | int | None = ...,
        **kwargs: Any,  # max-workers
    ) -> str: ...
    create = post

class NodesNodeStatus:
    """[/nodes/{node}/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/status)"""

    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        command: Literal["reboot", "shutdown"],
    ) -> None: ...
    create = post

class NodesNodeStopall:
    """[/nodes/{node}/stopall](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/stopall)"""

    async def post(
        self,
        *,
        force_stop: _Bool | None = ...,
        timeout: int | None = ...,
        vms: str | int | None = ...,
        **kwargs: Any,  # max-workers
    ) -> str: ...
    create = post

class NodesNodeStorage:
    """[/nodes/{node}/storage](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage)"""

    def __call__(self, storage: str | int) -> NodesNodeStorageStorage: ...
    async def get(
        self,
        *,
        content: str | None = ...,
        enabled: _Bool | None = ...,
        format: _Bool | None = ...,
        storage: str | None = ...,
        target: str | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeStorageStorage:
    """[/nodes/{node}/storage/{storage}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage})"""

    content: NodesNodeStorageStorageContent
    download_url: NodesNodeStorageStorageDownloadUrl
    file_restore: NodesNodeStorageStorageFileRestore
    identity: NodesNodeStorageStorageIdentity
    import_metadata: NodesNodeStorageStorageImportMetadata
    oci_registry_pull: NodesNodeStorageStorageOciRegistryPull
    prunebackups: NodesNodeStorageStoragePrunebackups
    rrd: NodesNodeStorageStorageRrd
    rrddata: NodesNodeStorageStorageRrddata
    status: NodesNodeStorageStorageStatus
    upload: NodesNodeStorageStorageUpload
    async def get(self) -> list[dict[str, Any]]: ...

class NodesNodeStorageStorageContent:
    """[/nodes/{node}/storage/{storage}/content](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/content)"""

    def __call__(self, volume: str | int) -> NodesNodeStorageStorageContentVolume: ...
    async def get(
        self,
        *,
        content: str | None = ...,
        vmid: int | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        filename: str,
        size: str,
        vmid: int,
        format: Literal["raw", "qcow2", "subvol", "vmdk"] | None = ...,
    ) -> str: ...
    create = post

class NodesNodeStorageStorageContentVolume:
    """[/nodes/{node}/storage/{storage}/content/{volume}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/content/{volume})"""

    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        target: str,
        target_node: str | None = ...,
    ) -> str: ...
    create = post
    async def put(
        self,
        *,
        notes: str | None = ...,
        protected: _Bool | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        delay: int | None = ...,
    ) -> str: ...

class NodesNodeStorageStorageDownloadUrl:
    """[/nodes/{node}/storage/{storage}/download-url](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/download-url)"""

    async def post(
        self,
        *,
        content: Literal["iso", "vztmpl", "import"],
        filename: str,
        url: str,
        checksum: str | None = ...,
        checksum_algorithm: Literal["md5", "sha1", "sha224", "sha256", "sha384", "sha512"] | None = ...,
        compression: str | None = ...,
        verify_certificates: _Bool | None = ...,
    ) -> str: ...
    create = post

class NodesNodeStorageStorageFileRestore:
    """[/nodes/{node}/storage/{storage}/file-restore](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/file-restore)"""

    download: NodesNodeStorageStorageFileRestoreDownload
    list: NodesNodeStorageStorageFileRestoreList

class NodesNodeStorageStorageFileRestoreDownload:
    """[/nodes/{node}/storage/{storage}/file-restore/download](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/file-restore/download)"""

    async def get(
        self,
        *,
        filepath: str,
        volume: str,
        tar: _Bool | None = ...,
    ) -> Any: ...

class NodesNodeStorageStorageFileRestoreList:
    """[/nodes/{node}/storage/{storage}/file-restore/list](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/file-restore/list)"""

    async def get(
        self,
        *,
        filepath: str,
        volume: str,
    ) -> list[dict[str, Any]]: ...

class NodesNodeStorageStorageIdentity:
    """[/nodes/{node}/storage/{storage}/identity](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/identity)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeStorageStorageImportMetadata:
    """[/nodes/{node}/storage/{storage}/import-metadata](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/import-metadata)"""

    async def get(
        self,
        *,
        volume: str,
    ) -> dict[str, Any]: ...

class NodesNodeStorageStorageOciRegistryPull:
    """[/nodes/{node}/storage/{storage}/oci-registry-pull](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/oci-registry-pull)"""

    async def post(
        self,
        *,
        reference: str,
        filename: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeStorageStoragePrunebackups:
    """[/nodes/{node}/storage/{storage}/prunebackups](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/prunebackups)"""

    async def get(
        self,
        *,
        prune_backups: str | None = ...,
        type: Literal["qemu", "lxc"] | None = ...,
        vmid: int | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def delete(
        self,
        *,
        prune_backups: str | None = ...,
        type: Literal["qemu", "lxc"] | None = ...,
        vmid: int | None = ...,
    ) -> str: ...

class NodesNodeStorageStorageRrd:
    """[/nodes/{node}/storage/{storage}/rrd](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/rrd)"""

    async def get(
        self,
        *,
        ds: str,
        timeframe: Literal["hour", "day", "week", "month", "year"],
        cf: Literal["AVERAGE", "MAX"] | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeStorageStorageRrddata:
    """[/nodes/{node}/storage/{storage}/rrddata](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/rrddata)"""

    async def get(
        self,
        *,
        timeframe: Literal["hour", "day", "week", "month", "year"],
        cf: Literal["AVERAGE", "MAX"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeStorageStorageStatus:
    """[/nodes/{node}/storage/{storage}/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/status)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeStorageStorageUpload:
    """[/nodes/{node}/storage/{storage}/upload](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/storage/{storage}/upload)"""

    async def post(
        self,
        *,
        content: Literal["iso", "vztmpl", "import"],
        filename: _File,
        checksum: str | None = ...,
        checksum_algorithm: Literal["md5", "sha1", "sha224", "sha256", "sha384", "sha512"] | None = ...,
        tmpfilename: str | None = ...,
    ) -> str: ...
    create = post

class NodesNodeSubscription:
    """[/nodes/{node}/subscription](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/subscription)"""

    async def get(self) -> dict[str, Any]: ...
    async def post(
        self,
        *,
        force: _Bool | None = ...,
    ) -> None: ...
    create = post
    async def put(
        self,
        *,
        key: str,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class NodesNodeSuspendall:
    """[/nodes/{node}/suspendall](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/suspendall)"""

    async def post(
        self,
        *,
        vms: str | int | None = ...,
        **kwargs: Any,  # max-workers
    ) -> str: ...
    create = post

class NodesNodeSyslog:
    """[/nodes/{node}/syslog](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/syslog)"""

    async def get(
        self,
        *,
        limit: int | None = ...,
        service: str | None = ...,
        since: str | None = ...,
        start: int | None = ...,
        until: str | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeTasks:
    """[/nodes/{node}/tasks](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/tasks)"""

    def __call__(self, upid: str | int) -> NodesNodeTasksUpid: ...
    async def get(
        self,
        *,
        errors: _Bool | None = ...,
        limit: int | None = ...,
        since: int | None = ...,
        source: Literal["archive", "active", "all"] | None = ...,
        start: int | None = ...,
        statusfilter: str | None = ...,
        typefilter: str | None = ...,
        until: int | None = ...,
        userfilter: str | None = ...,
        vmid: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeTasksUpid:
    """[/nodes/{node}/tasks/{upid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/tasks/{upid})"""

    log: NodesNodeTasksUpidLog
    status: NodesNodeTasksUpidStatus
    async def get(self) -> list[dict[str, Any]]: ...
    async def delete(self) -> None: ...

class NodesNodeTasksUpidLog:
    """[/nodes/{node}/tasks/{upid}/log](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/tasks/{upid}/log)"""

    async def get(
        self,
        *,
        download: _Bool | None = ...,
        limit: int | None = ...,
        start: int | None = ...,
    ) -> list[dict[str, Any]]: ...

class NodesNodeTasksUpidStatus:
    """[/nodes/{node}/tasks/{upid}/status](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/tasks/{upid}/status)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeTermproxy:
    """[/nodes/{node}/termproxy](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/termproxy)"""

    async def post(
        self,
        *,
        cmd: Literal["ceph_install", "login", "upgrade"] | None = ...,
        cmd_opts: str | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeTime:
    """[/nodes/{node}/time](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/time)"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        timezone: str,
    ) -> None: ...
    set = put

class NodesNodeVersion:
    """[/nodes/{node}/version](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/version)"""

    async def get(self) -> dict[str, Any]: ...

class NodesNodeVncshell:
    """[/nodes/{node}/vncshell](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/vncshell)"""

    async def post(
        self,
        *,
        cmd: Literal["ceph_install", "login", "upgrade"] | None = ...,
        cmd_opts: str | None = ...,
        height: int | None = ...,
        websocket: _Bool | None = ...,
        width: int | None = ...,
    ) -> Any: ...
    create = post

class NodesNodeVncwebsocket:
    """[/nodes/{node}/vncwebsocket](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/vncwebsocket)"""

    async def get(
        self,
        *,
        port: int,
        vncticket: str,
    ) -> dict[str, Any]: ...

class NodesNodeVzdump:
    """[/nodes/{node}/vzdump](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/vzdump)"""

    defaults: NodesNodeVzdumpDefaults
    extractconfig: NodesNodeVzdumpExtractconfig
    async def post(
        self,
        *,
        all: _Bool | None = ...,
        bwlimit: int | None = ...,
        compress: Literal["0", "1", "gzip", "lzo", "zstd"] | None = ...,
        dumpdir: str | None = ...,
        exclude: str | int | None = ...,
        exclude_path: list[str] | None = ...,
        fleecing: str | None = ...,
        ionice: int | None = ...,
        job_id: str | None = ...,
        lockwait: int | None = ...,
        mailnotification: Literal["always", "failure"] | None = ...,
        mailto: str | None = ...,
        mode: Literal["snapshot", "suspend", "stop"] | None = ...,
        notes_template: str | None = ...,
        notification_mode: Literal["auto", "legacy-sendmail", "notification-system", "none"] | None = ...,
        pbs_change_detection_mode: Literal["legacy", "data", "metadata"] | None = ...,
        performance: str | None = ...,
        pigz: int | None = ...,
        pool: str | None = ...,
        protected: _Bool | None = ...,
        prune_backups: str | None = ...,
        quiet: _Bool | None = ...,
        remove: _Bool | None = ...,
        script: str | None = ...,
        stdexcludes: _Bool | None = ...,
        stdout: _Bool | None = ...,
        stop: _Bool | None = ...,
        stopwait: int | None = ...,
        storage: str | None = ...,
        tmpdir: str | None = ...,
        vmid: str | int | None = ...,
        zstd: int | None = ...,
    ) -> str: ...
    create = post

class NodesNodeVzdumpDefaults:
    """[/nodes/{node}/vzdump/defaults](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/vzdump/defaults)"""

    async def get(
        self,
        *,
        storage: str | None = ...,
    ) -> dict[str, Any]: ...

class NodesNodeVzdumpExtractconfig:
    """[/nodes/{node}/vzdump/extractconfig](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/vzdump/extractconfig)"""

    async def get(
        self,
        *,
        volume: str,
    ) -> str: ...

class NodesNodeWakeonlan:
    """[/nodes/{node}/wakeonlan](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/nodes/{node}/wakeonlan)"""

    async def post(self) -> str: ...
    create = post

class Plugins:
    """[/plugins](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/plugins)"""

    storage: PluginsStorage
    async def get(self) -> list[dict[str, Any]]: ...

class PluginsStorage:
    """[/plugins/storage](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/plugins/storage)"""

    plugin: PluginsStoragePlugin
    async def get(self) -> list[dict[str, Any]]: ...

class PluginsStoragePlugin:
    """[/plugins/storage/plugin](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/plugins/storage/plugin)"""

    def __call__(self, type: str | int) -> PluginsStoragePluginType: ...
    async def get(
        self,
        *,
        origin: Literal["builtin", "custom"] | None = ...,
    ) -> list[dict[str, Any]]: ...

class PluginsStoragePluginType:
    """[/plugins/storage/plugin/{type}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/plugins/storage/plugin/{type})"""

    async def get(self) -> dict[str, Any]: ...

class Pools:
    """[/pools](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/pools)"""

    def __call__(self, poolid: str | int) -> PoolsPoolid: ...
    async def get(
        self,
        *,
        poolid: str | None = ...,
        type: Literal["qemu", "lxc", "storage", "network"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        poolid: str,
        comment: str | None = ...,
    ) -> None: ...
    create = post
    async def put(
        self,
        *,
        poolid: str,
        allow_move: _Bool | None = ...,
        comment: str | None = ...,
        delete: _Bool | None = ...,
        network: str | None = ...,
        storage: str | None = ...,
        vms: str | int | None = ...,
    ) -> None: ...
    set = put
    async def delete(
        self,
        *,
        poolid: str,
    ) -> None: ...

class PoolsPoolid:
    """[/pools/{poolid}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/pools/{poolid})"""

    async def get(
        self,
        *,
        type: Literal["qemu", "lxc", "storage", "network"] | None = ...,
    ) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        allow_move: _Bool | None = ...,
        comment: str | None = ...,
        delete: _Bool | None = ...,
        network: str | None = ...,
        storage: str | None = ...,
        vms: str | int | None = ...,
    ) -> None: ...
    set = put
    async def delete(self) -> None: ...

class Storage:
    """[/storage](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/storage)"""

    def __call__(self, storage: str | int) -> StorageStorage: ...
    async def get(
        self,
        *,
        type: Literal["btrfs", "cephfs", "cifs", "dir", "esxi", "iscsi", "iscsidirect", "lvm", "lvmthin", "nfs", "nvmeof", "pbs", "rbd", "zfs", "zfspool"] | None = ...,
    ) -> list[dict[str, Any]]: ...
    async def post(
        self,
        *,
        storage: str,
        type: Literal["btrfs", "cephfs", "cifs", "dir", "esxi", "iscsi", "iscsidirect", "lvm", "lvmthin", "nfs", "nvmeof", "pbs", "rbd", "zfs", "zfspool"],
        content: str | None = ...,
        create_base_path: _Bool | None = ...,
        create_subdirs: _Bool | None = ...,
        disable: _Bool | None = ...,
        format: Literal["qcow2", "raw", "subvol", "vmdk"] | None = ...,
        is_mountpoint: str | None = ...,
        max_protected_backups: int | None = ...,
        mkdir: _Bool | None = ...,
        nocow: _Bool | None = ...,
        nodes: str | None = ...,
        path: str | None = ...,
        preallocation: Literal["falloc", "full", "metadata", "off"] | None = ...,
        prune_backups: str | None = ...,
        shared: _Bool | None = ...,
        bwlimit: str | None = ...,
        content_dirs: str | None = ...,
        fs_name: str | None = ...,
        fuse: _Bool | None = ...,
        keyring: str | None = ...,
        monhost: str | None = ...,
        options: str | None = ...,
        subdir: str | None = ...,
        username: str | None = ...,
        domain: str | None = ...,
        password: str | None = ...,
        server: str | None = ...,
        share: str | None = ...,
        smbversion: Literal["2.0", "2.1", "3", "3.0", "3.11", "default"] | None = ...,
        snapshot_as_volume_chain: _Bool | None = ...,
        port: int | None = ...,
        skip_cert_verification: _Bool | None = ...,
        managed_multipath: _Bool | None = ...,
        portal: str | None = ...,
        target: str | None = ...,
        base: str | None = ...,
        on_volume_remove: str | None = ...,
        saferemove: _Bool | None = ...,
        saferemove_stepsize: Literal["1", "16", "2", "32", "4", "8"] | None = ...,
        saferemove_throughput: str | None = ...,
        tagged_only: _Bool | None = ...,
        vgname: str | None = ...,
        thinpool: str | None = ...,
        export: str | None = ...,
        fast_io_fail_tmo: int | None = ...,
        portals: str | None = ...,
        subsysnqn: str | None = ...,
        datastore: str | None = ...,
        encryption_key: str | None = ...,
        fingerprint: str | None = ...,
        master_pubkey: str | None = ...,
        namespace: str | None = ...,
        data_pool: str | None = ...,
        krbd: _Bool | None = ...,
        pool: str | None = ...,
        blocksize: str | None = ...,
        comstar_hg: str | None = ...,
        comstar_tg: str | None = ...,
        iscsiprovider: str | None = ...,
        lio_tpg: str | None = ...,
        nowritecache: _Bool | None = ...,
        sparse: _Bool | None = ...,
        zfs_base_path: str | None = ...,
        mountpoint: str | None = ...,
    ) -> dict[str, Any]: ...
    create = post

class StorageStorage:
    """[/storage/{storage}](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/storage/{storage})"""

    async def get(self) -> dict[str, Any]: ...
    async def put(
        self,
        *,
        delete: str | None = ...,
        digest: str | None = ...,
        content: str | None = ...,
        create_base_path: _Bool | None = ...,
        create_subdirs: _Bool | None = ...,
        disable: _Bool | None = ...,
        format: Literal["qcow2", "raw", "subvol", "vmdk"] | None = ...,
        is_mountpoint: str | None = ...,
        max_protected_backups: int | None = ...,
        mkdir: _Bool | None = ...,
        nocow: _Bool | None = ...,
        nodes: str | None = ...,
        preallocation: Literal["falloc", "full", "metadata", "off"] | None = ...,
        prune_backups: str | None = ...,
        shared: _Bool | None = ...,
        bwlimit: str | None = ...,
        content_dirs: str | None = ...,
        fs_name: str | None = ...,
        fuse: _Bool | None = ...,
        keyring: str | None = ...,
        monhost: str | None = ...,
        options: str | None = ...,
        subdir: str | None = ...,
        username: str | None = ...,
        domain: str | None = ...,
        password: str | None = ...,
        smbversion: Literal["2.0", "2.1", "3", "3.0", "3.11", "default"] | None = ...,
        port: int | None = ...,
        skip_cert_verification: _Bool | None = ...,
        managed_multipath: _Bool | None = ...,
        on_volume_remove: str | None = ...,
        saferemove: _Bool | None = ...,
        saferemove_stepsize: Literal["1", "16", "2", "32", "4", "8"] | None = ...,
        saferemove_throughput: str | None = ...,
        snapshot_as_volume_chain: _Bool | None = ...,
        tagged_only: _Bool | None = ...,
        fast_io_fail_tmo: int | None = ...,
        portals: str | None = ...,
        encryption_key: str | None = ...,
        fingerprint: str | None = ...,
        master_pubkey: str | None = ...,
        namespace: str | None = ...,
        data_pool: str | None = ...,
        krbd: _Bool | None = ...,
        pool: str | None = ...,
        comstar_hg: str | None = ...,
        comstar_tg: str | None = ...,
        lio_tpg: str | None = ...,
        nowritecache: _Bool | None = ...,
        sparse: _Bool | None = ...,
        zfs_base_path: str | None = ...,
        blocksize: str | None = ...,
        mountpoint: str | None = ...,
        type: Literal["btrfs", "cephfs", "cifs", "dir", "esxi", "iscsi", "iscsidirect", "lvm", "lvmthin", "nfs", "nvmeof", "pbs", "rbd", "zfs", "zfspool"] | None = ...,
    ) -> dict[str, Any]: ...
    set = put
    async def delete(
        self,
        *,
        digest: str | None = ...,
    ) -> None: ...

class Version:
    """[/version](https://pve.proxmox.com/pve-docs/api-viewer/index.html#/version)"""

    async def get(self) -> dict[str, Any]: ...
