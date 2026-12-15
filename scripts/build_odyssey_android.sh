#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CORE="$ROOT/vendor/droidplay-core"
PACKER="$CORE/scripts/build_android_from_nsp.py"
TITLE_ID="0100000000010000"

if [[ $# -lt 2 || $# -gt 3 ]]; then
  echo "Usage: $0 <folder-with-own-game-dump> <path-to-prod.keys> [output-folder]"
  exit 2
fi
GAME_DIR="$(realpath "$1")"
KEYS="$(realpath "$2")"
OUT="${3:-$ROOT/dist}"
[[ -d "$GAME_DIR" ]] || { echo "ERROR: game dump folder not found" >&2; exit 2; }
[[ -f "$KEYS" ]] || { echo "ERROR: prod.keys not found" >&2; exit 2; }

if [[ ! -s "$PACKER" ]]; then
  "$ROOT/scripts/fetch_droidplay_core.sh"
fi
[[ -s "$PACKER" ]] || { echo "ERROR: DroidPlay Core source is unavailable." >&2; exit 2; }

CHECK="$(python3 "$PACKER" --check)"
python3 -c 'import json,sys; rows=json.load(sys.stdin); missing=[r for r in rows if not r.get("ok")]; print(chr(10).join("MISSING: "+r["name"]+" — "+r["fix"] for r in missing)); sys.exit(bool(missing))' <<<"$CHECK"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
echo "OU-Odyssey / DroidPlay Core 0.8.14 — Title ID $TITLE_ID"
echo "Game data stays local; key path is not printed."
python3 "$PACKER" "$GAME_DIR" -k "$KEYS" --title-id "$TITLE_ID" --game-apk --no-push --out "$OUT" --progress lines
echo "Build command completed. Inspect APK and logs before installing."
