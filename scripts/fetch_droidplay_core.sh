#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$ROOT/vendor/droidplay-core"
URL="https://github.com/enjoyerofslop/droidplay-core.git"
TAG="v0.8.14"
EXPECTED="f9c4792d9a86ba67381562739c069f40d037943f"

if [[ -s "$DEST/scripts/build_android_from_nsp.py" ]]; then
  ACTUAL="$(git -C "$DEST" rev-parse HEAD 2>/dev/null || true)"
  if [[ "$ACTUAL" == "$EXPECTED" ]]; then
    echo "DroidPlay Core $TAG already present at pinned commit $EXPECTED."
    exit 0
  fi
  echo "Existing vendor/droidplay-core is not the pinned source ($EXPECTED)." >&2
  echo "Move it aside or remove it, then rerun this script." >&2
  exit 3
fi

if [[ -e "$DEST" ]]; then
  echo "Refusing to overwrite existing path: $DEST" >&2
  exit 3
fi
command -v git >/dev/null || { echo "ERROR: git is required." >&2; exit 2; }
mkdir -p "$(dirname "$DEST")"
git clone --depth 1 --branch "$TAG" "$URL" "$DEST"
ACTUAL="$(git -C "$DEST" rev-parse HEAD)"
if [[ "$ACTUAL" != "$EXPECTED" ]]; then
  echo "ERROR: upstream tag resolved to unexpected commit: $ACTUAL" >&2
  rm -rf "$DEST"
  exit 4
fi
echo "Pinned DroidPlay Core $TAG verified: $ACTUAL"
