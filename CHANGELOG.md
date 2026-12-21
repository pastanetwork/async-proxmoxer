## 3.2.1 (2026-12-21)

**Fixes**

* Packaging: the license is an SPDX expression, as setuptools 77 and later expect. setuptools gave until 2027-02-18 to stop using the old form, after which the package may no longer build
* Files, https: an upload is written the way Proxmox reads it. Proxmox refused every upload with "upload failed": the header `Content-Type` of each part came before `Content-Disposition`

**Additions**

* Tests against a real Proxmox VE 9.3 (`tests/integration`), run by the CI in a container: the logins, every read method of the helpers, the firewall, notifications, users and permissions, pools, storages, uploads, and the SSH and local backends

## 3.2.0 (2026-12-21)

**Changes that can require an action**

* SSH: the key of the host is now checked. Add it to `known_hosts`, or pass `verify_host_key=False`
* `create_webhook_endpoint()` encodes the body, the headers and the secrets, as Proxmox requires. Do not encode the body yourself anymore
* `create_smtp_endpoint()` requires `from_address` and leaves the port to Proxmox by default
* `change_apt_repository()` requires `path`, `create_dns()` requires `key`, and `create_vm()` requires `ostemplate` for a container
* `update_pool()`: `delete` is a boolean, as in the API
* `CephManager`: `get_config()` returns the content of ceph.conf, and `get_flags()` whether each flag is set
* `upload_custom_certificate()` returns a certificate instead of a list

**Fixes**

* All: a POST, PUT or DELETE is only sent again when the connection could not be opened. It could be applied up to three times after a timeout
* All: a path segment can no longer leave its resource (`..`), and `?` and `#` are encoded
* All: only the names of the parameters are logged, not their values
* All: an answer that contains half of a surrogate pair is refused again, as with orjson: it could not be sent back
* https: fixed the login with a password and `verify_ssl=True` and the two factor login
* ssh, local: the arguments are quoted, a value could run other commands on the host
* ssh, local: rewritten to use the paths and the answers of `pvesh`, and to give the connections back to the pool after an error
* Helpers: every request and every answer is now checked against the API of Proxmox VE 9.3. 48 methods sent requests that Proxmox refuses, and 28 could not read its answers
* Tasks: a failed task is reported at once, a task that ends with warnings is a success, and long logs are read entirely
* Files: uploads are streamed under the name of the file

**Additions**

* `PVE`: a `ProxmoxAPI` that editors can complete and that mypy and pyright can check, generated from the documentation of Proxmox VE 9.3.1
* `ClusterFirewallManager`, `NodeFirewallManager` and `SecurityGroupManager`, and `digest` for the changes of the firewall
* https: `proxies`, `cert`, a CA file, a CA directory or an `SSLContext` in `verify_ssl`, `otptype`
* ssh: `passphrase`, `config_file`, `known_hosts`, `sudo` and `forward_ssh_agent`
* Support for Proxmox Datacenter Manager (`service="PDM"`)
* Python 3.13 and 3.14 are tested
* Up to date with proxmoxer 2.3.0 and its `develop` branch of 2026-12-01

## 3.1.1 (2026-12-21)

* Security (all): Replaced orjson with the standard library `json` module and removed it from the dependencies
  - orjson has four unpatched vulnerabilities, up to and including 3.13.0: CVE-2026-111182, CVE-2026-111186, CVE-2026-111189, CVE-2026-120506
  - `NaN`, `Infinity` and out-of-range floats in responses are still rejected
  - Integers beyond 64 bits are now returned exactly instead of being rounded to a float
  - `JsonSerializer.dumps()` no longer accepts `datetime`, `UUID` or dataclass values, and raises on `NaN` instead of writing `null`
  - `HAS_ORJSON` is kept for compatibility and is always `False`

## 3.1.0 (2025-01-09)

* Addition (https): Added `full_token_id` parameter to simplify API token authentication
  - Accepts full token ID in format `user@realm!tokenname` (e.g., `root@pam!my-token`)
  - Automatically parses and splits into user and token_name components
  - More convenient alternative to separate `user` and `token_name` parameters
  - Backwards compatible with existing authentication methods

## 3.0.0 (2025-01-XX)

* Complete async/await refactoring with full asyncio support
* Migration from requests to aiohttp for HTTP backend
* Added connection pooling and automatic retry logic
* Added FirewallManager helper for complete firewall management
* Performance improvements with orjson integration (3-5x faster JSON parsing)
* Added comprehensive type hints (mypy strict mode)
* Added Files and Tasks tools for advanced operations
* Multiple new helper modules (access, cluster, nodes, storage, etc.)

## 2.3.0 (2026-02-07)

* Improvement (all): Add exit_code to Response from command_base and ResourceException ([John Hollowell](https://github.com/jhollowe))
* Improvement (local,openssh,paramiko): Add workaround for broken pvesh output ([Markus Reiter](https://github.com/reitermarkus))
* Bugfix (https): Update 2FA to support modern 2-step flow ([jpattWPC](https://github.com/jpattWPC))
* Improvement (https): Support direct proxy configuration ([Eric Baudach](https://github.com/sniffer32))
* Bugfix (all): Only decode response as JSON if call was successful ([Michael Ablassmeier](https://github.com/abbbi))

## 2.2.0 (2024-12-13)

* Bugfix (local,openssh,paramiko): Remove IP/hostname from command path ([Andrea Dainese](https://github.com/dainok), [John Hollowell](https://github.com/jhollowe))
* Addition (https): Allow passing certificate for TLS verification ([gdelaneync](https://github.com/gdelaneync))
* Bugfix (local,openssh,paramiko): Prevent a returned task ID (UPID) from throwing an error ([Adam Dorsey](https://github.com/asdorsey), [John Hollowell](https://github.com/jhollowe))
* Improvement (local,openssh,paramiko): Attempt to encode binary payloads as UTF-8 before sending/JSON-ing ([Adam Dorsey](https://github.com/asdorsey))

## 2.1.0 (2024-08-10)

* Improvement (docs): Update Readme with updated example ([Rob Wolinski](https://github.com/trekie86))
* Addition (tools): Added Files tools ([John Hollowell](https://github.com/jhollowe))
* Improvement (all): Add repr to some classes and add to tests ([John Hollowell](https://github.com/jhollowe))
* Bugfix (all): Correct metadata to match supported Python versions (3.6+) ([Alexei Znamensky](https://github.com/russoz))
* Bugfix (https): Fix BytesWarning when logging response status/content ([Walter Doekes](https://github.com/wdoekes))
* Improvement (meta): Update devcontainer to modern unified schema ([John Hollowell](https://github.com/jhollowe))
* Improvement (meta): Add 3.12 to CI matrix, remove 3.7 testing ([John Hollowell](https://github.com/jhollowe))
* Improvement (all): Fix improper splitting of non-exec QEMU commands ([John Hollowell](https://github.com/jhollowe))

## 2.0.1 (2022-12-19)

* Bugfix (https): properly pass verify_ssl all the way to the backend auth ([Dominik Rimpf](https://github.com/domrim))

## 2.0.0 (2022-11-27)

* Improvement (all): Convert testing framework to use pytest ([John Hollowell](https://github.com/jhollowe))
* Improvement (all): Remove Python 2.x support (minimum version of 3.7) ([John Hollowell](https://github.com/jhollowe))
* Improvement (all): Refactor code to Python 3 standards ([John Hollowell](https://github.com/jhollowe))
* Bugfix (all): Remove None values from request data and params ([Kristian Heljas](https://github.com/kristianheljas))
* Addition (tools): Added Task tools ([John Hollowell](https://github.com/jhollowe))
* Bugfix (all): Allow specifying resource_id as 0 ([John Bergvall](https://github.com/johnbergvall))
* Improvement (all): Remove ProxmoxResourceBase ([John Hollowell](https://github.com/jhollowe))
* Bugfix (all): Add platform detection before using shlex functions ([Kevin Boyd](https://github.com/r3d07))
* Improvement (https): Added `path_prefix` argument which is appended after the root of the URL (before `api2/`) ([John Hollowell](https://github.com/jhollowe))

### Breaking Changes
* `ProxmoxResourceBase` removed
* `proxmoxer.backends.https.AuthenticationError` moved to `proxmoxer.AuthenticationError`
* Removed `ProxmoxHTTPTicketAuth` and its arguments `auth_token` and `csrf_token`
* keyword arguments to backends order changed (should not affect users specifying arguments by name)

## 1.3.1 (2022-05-14)

* Bugfix (all): fix error handling for APIs that don't give a dict in the response ([Alex Wuillaume](https://github.com/wuillaumea))

## 1.3.0 (2022-03-13)

* Addition (local): Added `local` backend for running directly on Proxmox hosts. ([Markus Reiter](https://github.com/reitermarkus))
* Bugfix (all): properly parse command string sent to QEMU guest agent ([John Hollowell](https://github.com/jhollowe))
* Improvement (command_base): Refactor code to have a unified CLI backend base for `openssh`, `ssh_paramiko`, and `local` backends ([Markus Reiter](https://github.com/reitermarkus))
* Improvement (https): Support IPv6 addresses ([Daviddcc](https://github.com/dcasier))
* Improvement: Move CI to GitHub actions from Travis.ci ([John Hollowell](https://github.com/jhollowe))
* Improvement: Cleanup documentation and move to dedicated site ([John Hollowell](https://github.com/jhollowe))
* Improvement: Add `pre-commit` hooks for formatting and linting and format all code ([John Hollowell](https://github.com/jhollowe))

## 1.2.0 (2021-10-07)
* Addition (https): Added OTP code support to authentication ([John Hollowell](https://github.com/jhollowe))
* Addition (https): Added support for large file uploads using requests_toolbelt module ([John Hollowell](https://github.com/jhollowe))
* Addition (all): Added support for Proxmox Mail Gateway (PMG) and Proxmox Backup Server (PBS) with parameter validation ([Gabriel Cardoso de Faria](https://github.com/gabrielcardoso21), [John Hollowell](https://github.com/jhollowe))
* Addition (all): Added detailed information to ResourceException ([mihailstoynov](https://github.com/mihailstoynov))
* Bugfix (base_ssh): Resolved issue with values containing spaces by encapsulating values in quotes ([mihailstoynov](https://github.com/mihailstoynov))
* Bugfix (all): Resolved issue with using get/post/push/delete on a base ProxmoxAPI object ([John Hollowell](https://github.com/jhollowe))
* Bugfix (all): Added support for responses which are not JSON ([John Hollowell](https://github.com/jhollowe))
* Improvement: Added and updated documentation ([Ananias Filho](https://github.com/ananiasfilho), [Thomas Baag](https://github.com/b2ag))
* Improvement: Tests are now not installed when using PIP ([Ville Skyttä](https://github.com/scop))
* Addition: Devcontainer definition now available to make development easier ([John Hollowell](https://github.com/jhollowe))

## 1.1.1 (2020-06-23)
* Bugfix (https): correctly renew ticket in the session, not just the auth ([John Hollowell](https://github.com/jhollowe))

## 1.1.0 (2020-05-22)
* Addition (https): Added API Token authentication ([John Hollowell](https://github.com/jhollowe))
* Improvement (https): user/password authentication refreshes ticket to prevent expiration ([CompileNix](https://github.com/compilenix), [John Hollowell](https://github.com/jhollowe))
* Bugfix (ssh_paramiko): Handle empty stderr from ssh connections ([morph027](https://github.com/morph027))
* DEPRECATED (https): using ``auth_token`` and ``csrf_token`` (ProxmoxHTTPTicketAuth) is now deprecated. Either pass the ``auth_token`` as the ``password`` or use the API Tokens.

## 1.0.4 (2020-01-24)
* Improvement (https): Added timeout to authentication (James Lin)
* Improvement (https): Handle AnyEvent::HTTP status codes gracefully (Georges Martin)
* Improvement (https): Advanced error message with error code >=400 ([ssi444](https://github.com/ssi444))
* Bugfix (ssh): Fix pvesh output format for version > 5.3 ([timansky](https://github.com/timansky))
* Transferred development to proxmoxer organization

## 1.0.3 (2018-09-10)
* Improvement (https): Added option to specify port in hostname parameter ([pvanagtmaal](https://github.com/pvanagtmaal))
* Improvement: Added stderr to the Response content ([Jérôme Schneider](https://github.com/merinos))
* Bugfix (ssh_paramiko): Paramiko python3: stdout and stderr must be a str not bytes ([Jérôme Schneider](https://github.com/merinos))
* New lxc example in documentation ([Geert Stappers](https://github.com/stappersg))

## 1.0.2 (2017-12-02)
* Tarball repackaged with tests

## 1.0.1 (2017-12-02)
* LICENSE file now included in tarball
* Added verify_ssl parameter to ProxmoxHTTPAuth ([Walter Doekes](https://github.com/wdoekes))

## 1.0.0 (2017-11-12)
* Update Proxmoxer readme ([Emmanuel Kasper](https://github.com/EmmanuelKasper))
* Display the reason of API calls errors ([Emmanuel Kasper](https://github.com/EmmanuelKasper), [kantsdog](https://github.com/kantsdog))
* Filter for ssh response code ([Chris Plock](https://github.com/chrisplo))

## 0.2.5 (2017-02-12)
* Adding sudo to execute CLI with paramiko ssh backend ([Jason Meridth](https://github.com/jmeridth))
* Proxmoxer/backends/ssh_paramiko: improve file upload ([Jérôme Schneider](https://github.com/merinos))

## 0.2.4 (2016-05-02)
* Removed newline in tmp_filename string ([Jérôme Schneider](https://github.com/merinos))
* Fix to avoid module reloading ([jklang](https://github.com/jklang))

## 0.2.3 (2016-01-20)
* Minor typo fix ([Srinivas Sakhamuri](https://github.com/srsakhamuri))

## 0.2.2 (2016-01-19)
* Adding sudo to execute pvesh CLI in openssh backend ([Wei Tie](https://github.com/TieWei), [Srinivas Sakhamuri](https://github.com/srsakhamuri))
* Add support to specify an identity file for ssh connections ([Srinivas Sakhamuri](https://github.com/srsakhamuri))

## 0.2.1 (2015-05-02)
* fix for python 3.4 ([kokuev](https://github.com/kokuev))

## 0.2.0 (2015-03-21)
* Https will now raise AuthenticationError when appropriate. ([scap1784](https://github.com/scap1784))
* Preliminary python 3 compatibility. ([wdoekes](https://github.com/wdoekes))
* Additional example. ([wdoekes](https://github.com/wdoekes))

## 0.1.7 (2014-11-16)
* Added ignore of "InsecureRequestWarning: Unverified HTTPS request is being made..." warning while using https (requests) backend.

## 0.1.4 (2013-06-01)
* Added logging
* Added openssh backend
* Tests are reorganized

## 0.1.3 (2013-05-30)
* Added next tests
* Bugfixes

## 0.1.2 (2013-05-27)

* Added first tests
* Added support for travis and coveralls
* Bugfixes

## 0.1.1 (2013-05-13)
* Initial try.
