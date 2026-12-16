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

# Install the independent WAA-style OU-Odyssey launcher activity.
test -s "$DEST/java/com/lixmodz/ouodyssey/MainActivity.kt" || { echo "Dedicated OU launcher source is missing" >&2; exit 1; }

# OU-Odyssey is a single-game portrait launcher. Keep nx2ARM's runtime and permission
# APIs, but replace its separate welcome wizard with the launcher's own resource flow.
python3 - "$DEST/java/com/nx/android/MainActivity.kt" <<'PY'
import pathlib, sys
path = pathlib.Path(sys.argv[1])
source = path.read_text(encoding="utf-8")
old_onboarding = "if (!prefs.bool(PrefsStore.OB_COMPLETED)) onboarding.open()"
if old_onboarding not in source:
    raise SystemExit("Could not locate nx2ARM first-run onboarding gate")
source = source.replace(old_onboarding,
    "if (!prefs.bool(PrefsStore.OB_COMPLETED)) prefs.put(PrefsStore.OB_COMPLETED, true)", 1)
old_orientation = """if (open) ActivityInfo.SCREEN_ORIENTATION_PORTRAIT
                    else ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE"""
if old_orientation not in source:
    raise SystemExit("Could not locate nx2ARM orientation switch")
source = source.replace(old_orientation, "ActivityInfo.SCREEN_ORIENTATION_PORTRAIT", 1)
path.write_text(source, encoding="utf-8")
print("PASS: OU-Odyssey opens directly in portrait without nx2ARM welcome wizard")
PY

# Hide nx2ARM's first-run update popup and AI assistant surfaces in this single-game edition.
python3 - "$DEST/java/com/nx/android/MainActivity.kt" "$DEST/java/com/nx/android/app/AppRoot.kt" <<'PY'
import pathlib, re, sys
activity = pathlib.Path(sys.argv[1])
root = pathlib.Path(sys.argv[2])
a = activity.read_text(encoding="utf-8")
r = root.read_text(encoding="utf-8")

update_gate = "if (prefs.bool(PrefsStore.OB_COMPLETED)) update.checkQuietly()"
if update_gate not in a:
    raise SystemExit("Could not locate nx2ARM automatic update check")
a = a.replace(update_gate, "// OU-Odyssey: automatic nx2ARM update checks are disabled.", 1)

intro_start = "            if (!updateShowing && agentSetup.shouldIntroduce && prefs.bool(PrefsStore.OB_COMPLETED)) {"
intro_end = "            }\n            Box(Modifier.weight(1f)) {"
start = r.find(intro_start)
if start < 0:
    raise SystemExit("Could not locate nx2ARM AI introduction dialog")
end = r.find(intro_end, start)
if end < 0:
    raise SystemExit("Could not locate end of nx2ARM AI introduction dialog")
r = r[:start] + "            Box(Modifier.weight(1f)) {" + r[end + len(intro_end):]

if "            UpdatePopup(updateViewModel)" not in r:
    raise SystemExit("Could not locate nx2ARM update popup")
r = r.replace("            UpdatePopup(updateViewModel)\n", "", 1)
if "val agentReady = agentSetup.ready" not in r:
    raise SystemExit("Could not locate nx2ARM AI assistant visibility gate")
r = r.replace("val agentReady = agentSetup.ready", "val agentReady = false // OU-Odyssey hides the nx2ARM AI assistant.", 1)

activity.write_text(a, encoding="utf-8")
root.write_text(r, encoding="utf-8")
print("PASS: nx2ARM update popup/check and AI assistant entry points hidden in OU-Odyssey")
PY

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

nx_main = None
for activity in app.findall("activity"):
    name = activity.get(A + "name", "")
    if name in (".MainActivity", "com.nx.android.MainActivity"):
        nx_main = activity
        break
if nx_main is None:
    raise SystemExit("Could not find nx2ARM MainActivity")

for filt in list(nx_main.findall("intent-filter")):
    actions = {n.get(A + "name") for n in filt.findall("action")}
    cats = {n.get(A + "name") for n in filt.findall("category")}
    if "android.intent.action.MAIN" in actions and "android.intent.category.LAUNCHER" in cats:
        nx_main.remove(filt)

launcher_name = "com.lixmodz.ouodyssey.MainActivity"
if not any(x.get(A + "name") == launcher_name for x in app.findall("activity")):
    launcher = ET.SubElement(app, "activity")
    launcher.set(A + "name", launcher_name)
    launcher.set(A + "exported", "true")
    launcher.set(A + "screenOrientation", "portrait")
    launcher.set(A + "launchMode", "singleTop")
    filt = ET.SubElement(launcher, "intent-filter")
    action = ET.SubElement(filt, "action")
    action.set(A + "name", "android.intent.action.MAIN")
    category = ET.SubElement(filt, "category")
    category.set(A + "name", "android.intent.category.LAUNCHER")

ET.indent(tree, space="    ")
tree.write(target, encoding="utf-8", xml_declaration=True)
PY

python3 - "$DEST/java/com/nx/android/PortService.kt" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1])
s = p.read_text(encoding="utf-8")
old = """            Intent(this, MainActivity::class.java).putExtra(MainActivity.EXTRA_TAB, 1)
                .putExtra(MainActivity.EXTRA_BUILD_ID, port.buildId)
                .addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP),"""
new = """            Intent(this, com.lixmodz.ouodyssey.MainActivity::class.java)
                .addFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP),"""
if old in s:
    s = s.replace(old, new, 1)
elif "com.lixmodz.ouodyssey.MainActivity::class.java" not in s:
    raise SystemExit("Could not locate nx2ARM build-notification tap target")
p.write_text(s, encoding="utf-8")
print("PASS: notifications return to OU-Odyssey's own home.")
PY

echo "PASS: nx2ARM Java/Kotlin sources and resources staged."
echo "PASS: dedicated OU-Odyssey MainActivity is the exported portrait launcher; nx2ARM remains the runtime host."
