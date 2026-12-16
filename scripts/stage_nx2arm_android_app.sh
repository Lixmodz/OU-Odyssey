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

# A tab-only request must work when nx2ARM is already alive (singleTop).
python3 - "$DEST/java/com/nx/android/MainActivity.kt" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1])
s = p.read_text(encoding="utf-8")
old = """        if (intent.getStringExtra(EXTRA_BUILD_ID).orEmpty().isNotEmpty()) {
            launchTab = intent.getIntExtra(EXTRA_TAB, 0)
            launchBuildId = intent.getStringExtra(EXTRA_BUILD_ID).orEmpty()
        }"""
new = """        if (intent.hasExtra(EXTRA_TAB)) {
            launchTab = intent.getIntExtra(EXTRA_TAB, launchTab)
        }
        if (intent.hasExtra(EXTRA_BUILD_ID)) {
            launchBuildId = intent.getStringExtra(EXTRA_BUILD_ID).orEmpty()
        }"""
if old not in s:
    raise SystemExit("Could not locate nx2ARM onNewIntent build-tab gate")
s = s.replace(old, new, 1)
old_tab = "    var launchTab = 0"
new_tab = "    var launchTab by mutableStateOf(0)"
if old_tab not in s:
    raise SystemExit("Could not locate nx2ARM launchTab state declaration")
s = s.replace(old_tab, new_tab, 1)
p.write_text(s, encoding="utf-8")
print("PASS: nx2ARM accepts a BUILDS-tab request on warm launches.")
print("PASS: launchTab is observable so Compose switches tabs on warm launches.")
PY

# Let OU-Odyssey's PREPARAR JUEGO button open nx2ARM's own game-file picker,
# using the same PickerRequest and BuildsViewModel.setTarget path as BUILDS.
python3 - "$DEST/java/com/nx/android/MainActivity.kt" "$DEST/java/com/nx/android/app/AppRoot.kt" <<'PY'
import pathlib, sys
main_path, root_path = map(pathlib.Path, sys.argv[1:])
main = main_path.read_text(encoding="utf-8")
root = root_path.read_text(encoding="utf-8")

old = '        const val EXTRA_TAB = "tab"   // the notification\'s tap lands on the builds page'
new = old + '\n        const val EXTRA_PICK_GAME = "pickGame"'
if old not in main:
    raise SystemExit("Could not locate nx2ARM EXTRA_TAB declaration")
main = main.replace(old, new, 1)

old = "    var launchTab by mutableStateOf(0)"
new = old + "\n    private var launchPickGame by mutableStateOf(false)"
if old not in main:
    raise SystemExit("Could not locate observable launchTab declaration")
main = main.replace(old, new, 1)

old = '        launchTab = intent?.getIntExtra(EXTRA_TAB, 0) ?: 0'
new = old + '\n        launchPickGame = intent?.getBooleanExtra(EXTRA_PICK_GAME, false) ?: false'
if old not in main:
    raise SystemExit("Could not locate nx2ARM initial launchTab assignment")
main = main.replace(old, new, 1)

old = '            launchTab = intent.getIntExtra(EXTRA_TAB, launchTab)'
new = old + '\n            if (intent.getBooleanExtra(EXTRA_PICK_GAME, false)) launchPickGame = true'
if old not in main:
    raise SystemExit("Could not locate nx2ARM warm-launch tab update")
main = main.replace(old, new, 1)

old = '                onExportBuildCore = { titleId, config -> exportBuildCore(titleId, config) })'
new = '                onExportBuildCore = { titleId, config -> exportBuildCore(titleId, config) },\n                openGamePicker = launchPickGame, onGamePickerHandled = { launchPickGame = false })'
if old not in main:
    raise SystemExit("Could not locate AppRoot call for game-picker handoff")
main = main.replace(old, new, 1)

import re
signature = re.search(r"fun\s+AppRoot\s*\([\s\S]*?\)\s*\{", root)
if not signature:
    raise SystemExit("Could not locate complete AppRoot function signature")
header = signature.group(0)
if "openGamePicker:" not in header:
    patched_header = header.replace(
        ") {",
        "    openGamePicker: Boolean = false,\n    onGamePickerHandled: () -> Unit = {},\n) {",
        1
    )
    if patched_header == header:
        raise SystemExit("Could not insert picker parameters into AppRoot signature")
    root = root[:signature.start()] + patched_header + root[signature.end():]
elif "onGamePickerHandled:" not in header:
    raise SystemExit("AppRoot has only one of the required picker parameters")
if root.count("openGamePicker: Boolean = false") != 1:
    raise SystemExit("AppRoot picker parameter count is not exactly one")
if root.count("onGamePickerHandled: () -> Unit = {}") != 1:
    raise SystemExit("AppRoot picker callback count is not exactly one")

old = '    val buildsViewModel: BuildsViewModel = hiltViewModel()'
new = old + '''
    // Same native picker action as BUILDS > Choose a game file; no parallel import/copy path.
    LaunchedEffect(openGamePicker) {
        if (openGamePicker) {
            tab = Tab.BUILDS.ordinal
            onRequest(PickerRequest(
                PickerMode.FILE, GAME_FILE_EXTENSIONS, File("/storage"),
                locale.str(R.string.builds_choose_game_file),
                onPicked = { file -> buildsViewModel.setTarget(file) }
            ))
            onGamePickerHandled()
        }
    }'''
if old not in root:
    raise SystemExit("Could not locate BuildsViewModel initialization in AppRoot")
root = root.replace(old, new, 1)

# Fail during staging rather than letting Kotlin report unresolved references later.
signature = re.search(r"fun\s+AppRoot\s*\([\s\S]*?\)\s*\{", root)
header = signature.group(0) if signature else ""
if "openGamePicker: Boolean = false" not in header or "onGamePickerHandled: () -> Unit = {}" not in header:
    raise SystemExit("Picker parameters are not inside the AppRoot signature")
if "LaunchedEffect(openGamePicker)" not in root:
    raise SystemExit("Picker effect was not inserted")
if "openGamePicker = launchPickGame" not in main or "onGamePickerHandled = { launchPickGame = false }" not in main:
    raise SystemExit("MainActivity does not pass both picker arguments")


main_path.write_text(main, encoding="utf-8")
root_path.write_text(root, encoding="utf-8")
print("PASS: OU handoff opens nx2ARM's native game picker and existing BuildsViewModel target flow.")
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
