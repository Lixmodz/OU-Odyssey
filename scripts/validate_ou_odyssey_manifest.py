#!/usr/bin/env python3
"""Validate the staged nx2ARM Android launcher before Gradle packaging."""
from __future__ import annotations

import argparse
import pathlib
import sys
import xml.etree.ElementTree as ET

ANDROID = "{http://schemas.android.com/apk/res/android}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="app/src/main/AndroidManifest.xml")
    parser.add_argument("--source-root", default="app/src/main/java")
    parser.add_argument("--namespace", default="com.nx.android")
    args = parser.parse_args()

    manifest = pathlib.Path(args.manifest)
    source_root = pathlib.Path(args.source_root)
    if not manifest.is_file():
        raise SystemExit(f"FAIL: staged manifest not found: {manifest}")

    root = ET.parse(manifest).getroot()
    # Modern Android manifests may omit the package; Gradle namespace supplies it.
    package = root.get("package") or args.namespace
    application = root.find("application")
    if application is None:
        raise SystemExit("FAIL: manifest has no application element")

    launchers: list[str] = []
    for activity in application.findall("activity"):
        actions = {
            node.get(ANDROID + "name")
            for filt in activity.findall("intent-filter")
            for node in filt.findall("action")
        }
        categories = {
            node.get(ANDROID + "name")
            for filt in activity.findall("intent-filter")
            for node in filt.findall("category")
        }
        if "android.intent.action.MAIN" in actions and "android.intent.category.LAUNCHER" in categories:
            launchers.append(activity.get(ANDROID + "name", ""))

    if len(launchers) != 1:
        raise SystemExit(f"FAIL: expected exactly one MAIN/LAUNCHER activity, found {launchers}")

    name = launchers[0]
    if name.startswith("."):
        fqcn = package + name
    elif "." not in name:
        fqcn = package + "." + name
    else:
        fqcn = name
    relative = pathlib.Path(*fqcn.split("."))
    candidates = [
        source_root / relative.with_suffix(".kt"),
        source_root / relative.with_suffix(".java"),
    ]
    if not any(path.is_file() for path in candidates):
        raise SystemExit(f"FAIL: launcher class {fqcn} has no Kotlin/Java source under {source_root}")

    activity = next(
        item for item in application.findall("activity")
        if item.get(ANDROID + "name") == name
    )
    if activity.get(ANDROID + "exported", "").lower() != "true":
        raise SystemExit(f"FAIL: launcher {fqcn} must declare android:exported=true")

    if fqcn != "com.lixmodz.ouodyssey.MainActivity":
        raise SystemExit(f"FAIL: expected the dedicated OU launcher, found {fqcn}")
    if activity.get(ANDROID + "screenOrientation") != "portrait":
        raise SystemExit("FAIL: OU-Odyssey launcher must be locked to portrait")

    print(f"PASS: {fqcn} is the sole exported MAIN/LAUNCHER activity and its source exists.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
