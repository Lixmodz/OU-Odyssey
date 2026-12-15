#!/usr/bin/env python3
"""Validate OU-Odyssey title/profile metadata; this is not a build or gameplay test."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "profiles" / "0100000000010000"

def parse_tsv(path):
    values = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t", 1)
        if len(parts) == 2:
            values[parts[0].strip()] = parts[1].strip()
    return values

def main():
    game_path = PROFILE / "game.tsv"
    android_path = PROFILE / "android.tsv"
    for path in (game_path, android_path):
        if not path.is_file():
            raise SystemExit(f"ERROR: missing {path.relative_to(ROOT)}")
    game, android = parse_tsv(game_path), parse_tsv(android_path)
    checks = {
        "game title_id": game.get("title_id") == "0100000000010000",
        "game program_id": game.get("program_id") == "0100000000010000",
        "game name": game.get("name") == "Super Mario Odyssey",
        "Android profile status": android.get("status") == "playable",
        "Android tested device includes Adreno 830": "Adreno 830" in android.get("tested", ""),
        "Android package": android.get("package") == "org.nx2a.supermarioodyssey",
        "landscape orientation": android.get("orientation") == "landscape",
        "Vulkan pass split configured": any(line.startswith("env\tDM_VK_PASS_SPLIT=") for line in android_path.read_text(encoding="utf-8").splitlines()),
    }
    for name, ok in checks.items():
        print(f'{"PASS" if ok else "FAIL"}  {name}')
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        print(f"\n{len(failed)} check(s) failed.")
        return 1
    print("\nAll profile checks passed. This is not an APK build or gameplay test.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
