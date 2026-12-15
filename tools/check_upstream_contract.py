#!/usr/bin/env python3
"""Static contract check for the pinned DroidPlay Core CLI; no game files or keys are needed."""
from pathlib import Path
import re
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: check_upstream_contract.py /path/to/build_android_from_nsp.py")

source = Path(sys.argv[1]).read_text(encoding="utf-8")
required = ("--title-id", "--game-apk", "--no-push", "--out", "--progress", "--check")
missing = [option for option in required if f"'{option}'" not in source and f'"{option}"' not in source]
if missing:
    raise SystemExit("Upstream CLI contract changed; missing options: " + ", ".join(missing))

if "'0100000000010000'" not in source and '"0100000000010000"' not in source:
    raise SystemExit("Upstream source no longer lists Super Mario Odyssey's title ID as Android-tested.")

print("DroidPlay Core CLI contract OK: " + ", ".join(required))
print("Super Mario Odyssey title ID is present in upstream Android-tested list.")
