# SPDX-License-Identifier: Apache-2.0
"""Synthetic credentials and canaries, generated at run time and valid nowhere.

They are not stored as files, so the repository itself stays free of findings.
"""

import secrets
import string

# One example for each alternative of the path-only rules in config/scanner/base.toml.
SENSITIVE_PATHS = (
    "terraform.tfstate",
    "infra/terraform.tfstate.backup",
    "infra/release.tfplan",
    "infra/.terraform/modules.json",
    "keys/server.pem",
    "keys/server.key",
    "keys/session.ppk",
    "keys/id_rsa",
    "keys/id_dsa",
    "keys/id_ecdsa",
    "keys/id_ed25519",
    "keys/id_ecdsa_sk",
    "keys/id_ed25519_sk",
    "keys/store.p12",
    "keys/store.pfx",
    "keys/store.jks",
    "keys/passwords.kdbx",
    ".env",
    "app/.env.local",
    "export/credentials",
    "export/credentials.json",
    "export/credentials.csv",
    "export/new_user_credentials.csv",
    "export/rootkey.csv",
    "export/owner_accessKeys.csv",
    "export/client_secret_1.json",
    "export/service-account.json",
    "export/service_account_1.json",
    "home/.netrc",
    "home/.pgpass",
    "home/.pypirc",
    "home/.git-credentials",
)

# Names close to the ones above that must not be reported.
ORDINARY_PATHS = (
    ".env.example",
    "app/environment.txt",
    "app/env.py",
    "docs/credentials.md",
    "docs/client_secret.md",
    "docs/rootkey.md",
    "infra/main.tf",
    "infra/tfstate.md",
    "keys/id_rsa.pub",
    "keys/turnkey",
)


def credential() -> str:
    """Return a random value in the format of a source host access token."""
    alphabet = string.ascii_letters + string.digits
    return "gh" + "p_" + "".join(secrets.choice(alphabet) for _ in range(36))


def canary() -> str:
    return "PRAXIS-" + "CANARY-" + secrets.token_hex(16)
