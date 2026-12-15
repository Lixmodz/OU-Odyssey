#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PACKER="$ROOT/vendor/droidplay-core/scripts/build_android_from_nsp.py"
if [[ ! -s "$PACKER" ]]; then
  "$ROOT/scripts/fetch_droidplay_core.sh"
fi
[[ -s "$PACKER" ]] || { echo "DroidPlay Core source is unavailable." >&2; exit 2; }
python3 "$PACKER" --check
