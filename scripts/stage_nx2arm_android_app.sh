#!/usr/bin/env bash
set -Eeuo pipefail

REV="ac679f3aa1a3d6b41d590e409c692a04e8734bf5"
ROOT="${1:-vendor/nx2arm}"
APP="${2:-app}"
SRC="$ROOT/android/app/src/main"
DEST="$APP/src/main"

fail() { echo "ERROR: $*" >&2; exit 1; }
[[ -d "$ROOT/.git" ]] || fail "nx2ARM checkout missing: $ROOT"
[[ "$(git -C "$ROOT" rev-parse HEAD)" == "$REV" ]] || fail "nx2ARM revision does not match pinned commit"
[[ -s "$SRC/AndroidManifest.xml" ]] || fail "upstream Android manifest missing"
[[ -d "$SRC/java/com/nx/android" ]] || fail "upstream Android source tree missing"
[[ -d "$SRC/res" ]] || fail "upstream Android resources missing"

mkdir -p "$DEST/java" "$DEST/res"
cp -a "$SRC/java/." "$DEST/java/"
cp -a "$SRC/res/." "$DEST/res/"

python3 - "$SRC/AndroidManifest.xml" "$DEST/AndroidManifest.xml" <<'PY'
import sys
import xml.etree.ElementTree as ET

source, target = sys.argv[1:]
ET.register_namespace("android", "http://schemas.android.com/apk/res/android")
A = "{http://schemas.android.com/apk/res/android}"
tree = ET.parse(source)
root = tree.getroot()
app = root.find("application")
if app is None:
    raise SystemExit("Upstream manifest has no application element")
app.set(A + "label", "OU-Odyssey")

main = None
for activity in app.findall("activity"):
    name = activity.get(A + "name", "")
    if name in (".MainActivity", "com.nx.android.MainActivity"):
        main = activity
        break
if main is None:
    raise SystemExit("Could not find nx2ARM MainActivity in upstream manifest")
for intent in list(main.findall("intent-filter")):
    main.remove(intent)
main.set(A + "exported", "false")
main.set(A + "screenOrientation", "portrait")

for activity in list(app.findall("activity")):
    if activity.get(A + "name") == "org.nxnative.android.SetupActivity":
        app.remove(activity)

setup = ET.SubElement(app, "activity")
setup.set(A + "name", "org.nxnative.android.SetupActivity")
setup.set(A + "exported", "true")
setup.set(A + "screenOrientation", "portrait")
setup.set(A + "theme", "@android:style/Theme.Material.NoActionBar")
intent = ET.SubElement(setup, "intent-filter")
ET.SubElement(intent, "action", {A + "name": "android.intent.action.MAIN"})
ET.SubElement(intent, "category", {A + "name": "android.intent.category.LAUNCHER"})

ET.indent(tree, space="    ")
tree.write(target, encoding="utf-8", xml_declaration=True)
PY

echo "PASS: nx2ARM Java/Kotlin sources and resources staged."
echo "PASS: OU launcher and nx2ARM MainActivity are portrait; game activity keeps upstream landscape orientation."
