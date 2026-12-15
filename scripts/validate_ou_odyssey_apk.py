#!/usr/bin/env python3
"""Validate the assembled OU-Odyssey APK's nx2ARM environment contract.

This checks packaging only. It does not inspect, fetch, decrypt, or transform game data.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys
import zipfile


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("apk", type=Path)
    parser.add_argument("--aapt", type=Path, required=True)
    args = parser.parse_args()

    apk = args.apk
    aapt = args.aapt
    if not apk.is_file() or apk.stat().st_size < 100 * 1024 * 1024:
        fail("APK missing or unexpectedly small; full nx2ARM payload may not be packaged")
    if not aapt.is_file():
        fail(f"aapt not found: {aapt}")

    with zipfile.ZipFile(apk) as zf:
        names = set(zf.namelist())
        required = (
            "assets/payload.pkg",
            "assets/payload-stamp",
            "assets/manifest.json",
            "lib/arm64-v8a/libadrenotools.so",
        )
        missing = [name for name in required if name not in names]
        if missing:
            fail("APK is missing required nx2ARM files: " + ", ".join(missing))

        payload = zf.getinfo("assets/payload.pkg")
        if payload.file_size < 1024 * 1024:
            fail("payload.pkg is unexpectedly small")
        stamp = zf.read("assets/payload-stamp").decode("utf-8", "replace").strip()
        if not stamp:
            fail("payload-stamp is empty")
        try:
            manifest = json.loads(zf.read("assets/manifest.json"))
        except Exception as exc:
            fail(f"manifest.json is invalid: {exc}")
        payload_bytes = int(manifest.get("payload_bytes", 0))
        if payload_bytes <= 0:
            fail("manifest.json does not declare a positive payload_bytes value")

    badging = subprocess.run(
        [str(aapt), "dump", "badging", str(apk)],
        check=True, capture_output=True, text=True,
    ).stdout
    if "package: name='com.lixmodz.ouodyssey'" not in badging:
        fail("APK applicationId is not com.lixmodz.ouodyssey")
    if "application-label:'OU-Odyssey'" not in badging:
        fail("APK label is not OU-Odyssey")
    if "sdkVersion:'28'" not in badging:
        fail("APK minSdk no longer matches nx2ARM's API 28 floor")
    if "native-code: 'arm64-v8a'" not in badging:
        fail("APK does not declare the arm64-v8a native ABI")

    permissions = subprocess.run(
        [str(aapt), "dump", "permissions", str(apk)],
        check=True, capture_output=True, text=True,
    ).stdout
    for permission in (
        "android.permission.MANAGE_EXTERNAL_STORAGE",
        "android.permission.INTERNET",
        "android.permission.FOREGROUND_SERVICE",
    ):
        if permission not in permissions:
            fail(f"APK is missing required permission {permission}")

    print(f"PASS: full APK exists ({apk.stat().st_size:,} bytes)")
    print(f"PASS: payload.pkg ({payload.file_size:,} bytes), stamp and manifest")
    print(f"PASS: payload manifest declares {payload_bytes:,} unpacked bytes")
    print("PASS: AdrenoTools JNI library and arm64-v8a ABI")
    print("PASS: OU-Odyssey package, label, API floor and required permissions")
    print("INFO: packaging validation is not a device launch or gameplay test")


if __name__ == "__main__":
    main()
