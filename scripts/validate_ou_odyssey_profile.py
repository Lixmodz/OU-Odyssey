#!/usr/bin/env python3
"""Validate OU-Odyssey's local title profile before packaging nx2ARM."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "profiles" / "0100000000010000"
EXPECTED_ID = "0100000000010000"


def read_tsv(path: Path) -> dict[str, list[str]]:
    if not path.is_file():
        raise SystemExit(f"FAIL: missing profile file: {path.relative_to(ROOT)}")
    values: dict[str, list[str]] = {}
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        fields = line.split("\t")
        if len(fields) < 2 or not fields[0].strip():
            raise SystemExit(f"FAIL: malformed TSV at {path}:{number}")
        values.setdefault(fields[0].strip(), []).append(fields[1].strip())
    return values


def one(data: dict[str, list[str]], key: str, expected: str, label: str) -> None:
    actual = data.get(key, [])
    if actual != [expected]:
        raise SystemExit(f"FAIL: {label}: expected {expected!r}, got {actual!r}")


def main() -> None:
    game = read_tsv(PROFILE / "game.tsv")
    android = read_tsv(PROFILE / "android.tsv")

    one(game, "title_id", EXPECTED_ID, "game title_id")
    one(game, "program_id", EXPECTED_ID, "game program_id")
    one(game, "name", "Super Mario Odyssey", "game name")
    one(android, "package", "org.nx2a.supermarioodyssey", "Android package")
    one(android, "orientation", "landscape", "game orientation")
    one(android, "graphics", "nvn", "graphics backend")

    if android.get("status") != ["playable"]:
        raise SystemExit("FAIL: upstream profile status is missing or unexpected")
    if not (PROFILE / "game.tsv").stat().st_size and not (PROFILE / "android.tsv").stat().st_size:
        raise SystemExit("FAIL: empty title profile")

    print("PASS: Super Mario Odyssey profile is internally consistent")
    print(f"PASS: Title ID and Program ID = {EXPECTED_ID}")
    print("PASS: nx2ARM Android package, NVN backend and landscape mode")
    print("INFO: profile validation does not prove device compatibility or gameplay")


if __name__ == "__main__":
    main()
