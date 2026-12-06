# Security-scanning

## GitHub Advanced Security demo

This repository contains a safe SHA-256 example and a separate, clearly labeled
CodeQL finding fixture. `code_scanning_demo.py` uses SHA-256 on non-sensitive
sample data. `codeql_finding_demo.py` intentionally hashes a synthetic,
non-credential string with MD5 so CodeQL can report
`py/weak-sensitive-data-hashing`. Neither file is an authentication service.

### Run the example

```sh
python code_scanning_demo.py
```

### View code-scanning results

CodeQL default setup is already enabled for this repository. GitHub must detect
Python and finish an analysis before this example produces an alert; this file
is at the repository root to help language detection. After analysis completes,
review results under **Security → Code scanning**. If Python is not included in
the default setup, enable it there. Do not add a separate CodeQL Actions
workflow while default setup is enabled, because the two configurations
conflict. The alert may be classified as a warning rather than an error.

For password storage in real applications, use a dedicated password hash such
as Argon2, scrypt, or bcrypt rather than a fast general-purpose hash.

### Secret-scanning demo

`demo/fake-secrets.env.example` contains a dummy token documented by GitHub for
testing secret scanning; it grants no access. `demo/generic-secrets.example`
contains a deliberately invalid PEM-shaped value, a database URL on the
reserved `.invalid` domain, and a synthetic bearer-token example to demonstrate
generic secret patterns. None of these values are real credentials or are used
to connect to a service.

Secret scanning and generic-pattern detection are enabled. Push protection can
block demo values; do not bypass it for any real credential. Review findings
under **Security → Secret scanning**.

### Dependabot demo

`demo/dependabot/requirements.txt` is a scan-only fixture pinned to
`requests==2.19.1`, which is affected by
[CVE-2018-18074](https://github.com/advisories/GHSA-x84v-xcm2-53pg). Do not
install this fixture. Dependabot alerts and security updates are enabled, and
the default branch currently has open Dependabot alerts for this dependency.

The weak-hash finding is intentionally isolated in `codeql_finding_demo.py`;
the other demo fixtures remain separate.