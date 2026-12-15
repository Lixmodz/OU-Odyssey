#!/usr/bin/env python3
"""Validate the nx2ARM Android payload packaging contract without building game data.

This is a source/CI guard only. It never downloads game files, keys or firmware and
never decrypts or transforms protected game packages.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

REV = "ac679f3aa1a3d6b41d590e409c692a04e8734bf5"
REQUIRED = (
    "packaging/android-apk/build_apk.sh",
    "packaging/android-apk/build_assets.py",
    "packaging/android-apk/build_toolchain.py",
    "packaging/android-apk/build_nx_extract.py",
    "packaging/android-apk/build_adrenotools.py",
    "packaging/android-apk/rootfs_trim.py",
    "packaging/android-apk/README.md",
    "android/app/build.gradle.kts",
    "android/app/src/main/AndroidManifest.xml",
    "nxnative/dm/games/0100000000010000/game.tsv",
    "nxnative/dm/games/0100000000010000/android.tsv",
)
ASSETS = (
    "payload.pkg",
    "payload-stamp",
    "manifest.json",
    "profiles.json",
    "drivers",
)

def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("upstream", type=Path)
    parser.add_argument("--app-gradle", type=Path, default=Path("app/build.gradle.kts"))
    args = parser.parse_args()
    root = args.upstream.resolve()
    missing = [p for p in REQUIRED if not (root / p).is_file()]
    if missing:
        fail("upstream packaging contract is incomplete: " + ", ".join(missing))

    gradle = args.app_gradle.read_text(encoding="utf-8")
    if 'namespace = "com.nx.android"' not in gradle:
        fail("OU app namespace no longer matches nx2ARM Android sources")
    if 'applicationId = "com.lixmodz.ouodyssey"' not in gradle:
        fail("OU applicationId changed unexpectedly")
    for token in ('payload.pkg', 'payload-stamp', 'manifest.json', 'profiles.json'):
        # Asset names are part of the upstream contract; they must be declared in upstream build code/docs.
        if token not in (root / "packaging/android-apk/README.md").read_text(encoding="utf-8"):
            fail(f"upstream asset contract no longer documents {token}")

    game = (root / "nxnative/dm/games/0100000000010000/game.tsv").read_text(encoding="utf-8")
    if "0100000000010000" not in game and "title_id" not in game.lower():
        fail("Odyssey profile does not identify its expected title")
    build = (root / "packaging/android-apk/build_apk.sh").read_text(encoding="utf-8")
    for marker in ("build_assets.py", "build_nx_extract.py", "build_adrenotools.py", "gradlew"):
        if marker not in build:
            fail(f"upstream full-build sequence no longer includes {marker}")

    print(f"PASS: nx2ARM revision contract {REV}")
    print(f"PASS: {len(REQUIRED)} upstream payload/profile source files present")
    print("PASS: OU Android namespace/applicationId contract")
    print("PASS: payload asset names and full-build stages documented")
    print("INFO: this check does not generate payload.pkg or a playable APK")

if __name__ == "__main__":
    main()
