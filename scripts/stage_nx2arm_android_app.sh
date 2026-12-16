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

# Apply OU-Odyssey visual identity to the shared Compose theme only.
# This deliberately leaves every screen, callback, importer and runtime flow intact.
python3 - "$DEST/java/com/nx/android/core/ui/theme/Theme.kt" <<'PY'
import pathlib, re, sys
path = pathlib.Path(sys.argv[1])
source = path.read_text(encoding="utf-8")
colors = {
    "Background": "0xFF090D12",
    "Surface": "0xFF151D26",
    "Cream": "0xFFF3F6F8",
    "Brand": "0xFFB8F34A",
    "Ready": "0xFF42D6A4",
    "Building": "0xFFFFC857",
    "Unbuilt": "0xFF9AA7B5",
    "Danger": "0xFFFF6B83",
}
for name, value in colors.items():
    pattern = rf'(val {name} = Color\()0x[0-9A-Fa-f]{{8}}(\))'
    source, count = re.subn(pattern, rf'\g<1>{value}\g<2>', source, count=1)
    if count != 1:
        raise SystemExit(f"Could not safely theme NxPalette.{name}")

# Refine shared typography for the OU-Odyssey interface without changing layouts.
typography_lines = {
    "displaySmall = TextStyle(fontSize = 30.sp, fontWeight = FontWeight.Bold, letterSpacing = (-0.5).sp)":
        "displaySmall = TextStyle(fontSize = 32.sp, fontWeight = FontWeight.Bold, letterSpacing = (-0.5).sp)",
    "titleLarge = TextStyle(fontSize = 20.sp, fontWeight = FontWeight.SemiBold)":
        "titleLarge = TextStyle(fontSize = 22.sp, fontWeight = FontWeight.SemiBold)",
    "titleMedium = TextStyle(fontSize = 15.sp, fontWeight = FontWeight.SemiBold)":
        "titleMedium = TextStyle(fontSize = 16.sp, fontWeight = FontWeight.SemiBold)",
    "bodyMedium = TextStyle(fontSize = 13.sp)":
        "bodyMedium = TextStyle(fontSize = 14.sp)",
    "bodySmall = TextStyle(fontSize = 11.sp)":
        "bodySmall = TextStyle(fontSize = 12.sp)",
    "labelLarge = TextStyle(fontSize = 13.sp, fontWeight = FontWeight.SemiBold, letterSpacing = 0.3.sp)":
        "labelLarge = TextStyle(fontSize = 13.sp, fontWeight = FontWeight.SemiBold, letterSpacing = 0.4.sp)",
    "labelSmall = TextStyle(fontSize = 10.sp, fontWeight = FontWeight.Medium, letterSpacing = 0.5.sp)":
        "labelSmall = TextStyle(fontSize = 10.sp, fontWeight = FontWeight.Medium, letterSpacing = 0.6.sp)",
}
for old, new in typography_lines.items():
    if source.count(old) != 1:
        raise SystemExit(f"Could not safely refine Typography line: {old}")
    source = source.replace(old, new, 1)
path.write_text(source, encoding="utf-8")
print("PASS: OU-Odyssey visual palette applied to all shared Compose screens")
PY

# Apply a small OU-Odyssey launcher layer without replacing nx2ARM app state or navigation.
python3 scripts/apply_ou_odyssey_quick_launcher.py "$DEST/java/com/nx/android/app/AppRoot.kt"

# Do not interrupt the first launch with the upstream promotional/GitHub OSS modal.
# The GPL license and source attribution remain in the repository and legal notices;
# this only removes the forced startup dialog from the launcher experience.
python3 - "$DEST/java/com/nx/android/app/AppRoot.kt" <<'PY'
import pathlib, sys
path = pathlib.Path(sys.argv[1])
source = path.read_text(encoding="utf-8")
source, n1 = __import__("re").subn(
    r'            // 开源声明：引导走完的那一刻弹一次，老用户（早已完成引导）升级后第一次启动也弹；记在 prefs 里，只此一次\\n            LaunchedEffect\\(onboardingUiState\\.active\\) \\{.*?\\n            \\}\\n',
    '', source, count=1, flags=__import__("re").S)
if n1 != 1:
    raise SystemExit("Could not safely remove forced startup OSS/GitHub dialog trigger")
source, n2 = __import__("re").subn(
    r'                // 开源声明：盖在最后面，玩家先看到它\\n                if \\(ossNotice\\) \\{.*?\\n                \\}\\n',
    '', source, count=1, flags=__import__("re").S)
if n2 != 1:
    raise SystemExit("Could not safely remove forced startup OSS/GitHub dialog")
source = source.replace('            var ossNotice by rememberSaveable { mutableStateOf(false) }\\n', '', 1)
source = source.replace(' || ossNotice', '', 1)
if "ossNotice" in source:
    raise SystemExit("OSS startup modal state still referenced")
path.write_text(source, encoding="utf-8")
print("PASS: no forced OSS/GitHub popup on app entry; source/license attribution retained")
PY

# Rebrand user-facing resource strings while retaining the upstream OSS attribution notice.
python3 - "$DEST/res" <<'PY'
import pathlib, sys
import xml.etree.ElementTree as ET
root = pathlib.Path(sys.argv[1])
for path in root.glob("values*/strings.xml"):
    tree = ET.parse(path)
    changed = False
    for node in tree.getroot().findall("string"):
        if node.get("name") == "oss_notice_body" or node.text is None:
            continue
        value = node.text
        updated = value.replace("nx2Arm", "base runtime").replace("nx2arm", "OU-Odyssey")
        updated = updated.replace("nx2Arm · GitHub", "OU-Odyssey · GitHub")
        if updated != value:
            node.text = updated
            changed = True
    if changed:
        ET.indent(tree, space="    ")
        tree.write(path, encoding="utf-8", xml_declaration=True)
print("PASS: visible resource labels use OU-Odyssey; upstream OSS credit is retained")
PY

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

# MainActivity is the real application shell. Keep its upstream launcher intent
# and never point Android at a synthetic SetupActivity that is not in the source tree.
main.set(A + "exported", "true")
main.set(A + "label", "OU-Odyssey")
actions = {
    node.get(A + "name")
    for node in main.findall("intent-filter/action")
}
categories = {
    node.get(A + "name")
    for node in main.findall("intent-filter/category")
}
if "android.intent.action.MAIN" not in actions:
    raise SystemExit("nx2ARM MainActivity lost its MAIN launcher action")
if "android.intent.category.LAUNCHER" not in categories:
    raise SystemExit("nx2ARM MainActivity lost its LAUNCHER category")

ET.indent(tree, space="    ")
tree.write(target, encoding="utf-8", xml_declaration=True)
PY

echo "PASS: nx2ARM Java/Kotlin sources and resources staged."
echo "PASS: real nx2ARM MainActivity remains the exported OU-Odyssey launcher."
