#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Install the pinned scanner and enable the local commit and push hooks.
# Usage: bash tools/delivery/bootstrap.sh
set -euo pipefail

if (($#)); then
  printf 'usage: bash tools/delivery/bootstrap.sh\n' >&2
  exit 2
fi
tools=$(dirname -- "${BASH_SOURCE[0]}")
if ! bash "$tools/install-tools.sh"; then
  printf 'core.hooksPath was not changed, because the scanner installation failed\n' >&2
  exit 1
fi
exec python3 "$tools/hooks.py" enable
