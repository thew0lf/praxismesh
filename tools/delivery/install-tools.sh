#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Install the delivery tools listed in tools.lock.
# Usage: install-tools.sh [--dest DIR] [--lock FILE]
set -euo pipefail

exec python3 "$(dirname -- "${BASH_SOURCE[0]}")/install_tools.py" "$@"
