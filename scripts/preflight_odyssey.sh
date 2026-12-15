#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PACKER="$ROOT/vendor/droidplay-core/scripts/build_android_from_nsp.py"
[[ -s "$PACKER" ]] || { echo "DroidPlay Core 0.8.14 source is missing under vendor/droidplay-core/"; exit 2; }
python3 "$PACKER" --check
