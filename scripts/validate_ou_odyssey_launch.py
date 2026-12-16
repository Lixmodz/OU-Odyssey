#!/usr/bin/env python3
"""Validate OU-Odyssey's independent launcher and real nx2ARM launch handoff."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAUNCHER = ROOT / "app/src/main/java/com/lixmodz/ouodyssey/MainActivity.kt"
RUNTIME = ROOT / "app/src/main/java/com/nx/android/MainActivity.kt"
PORT_SERVICE = ROOT / "app/src/main/java/com/nx/android/PortService.kt"

def require(source: str, token: str, label: str) -> None:
    if token not in source:
        raise SystemExit(f"FAIL: missing {label}: {token}")
    print(f"PASS: {label}")

def main() -> int:
    for path in (LAUNCHER, RUNTIME, PORT_SERVICE):
        if not path.is_file():
            raise SystemExit(f"FAIL: staged source missing: {path}")
    ui = LAUNCHER.read_text(encoding="utf-8")
    runtime = RUNTIME.read_text(encoding="utf-8")
    service = PORT_SERVICE.read_text(encoding="utf-8")

    require(ui, 'Text("OU-ODYSSEY"', "dedicated OU-Odyssey brand header")
    require(ui, 'ActivityResultContracts.OpenDocumentTree()', "Folder Game uses a directory picker")
    require(ui, 'LaunchedEffect(folder)', "folder selection automatically triggers folder analysis")
    require(ui, 'inspectGameFolder(context, Uri.parse(folder))', "folder analysis runs without a second file picker")
    require(ui, 'ResourceCard("Driver Vulkan"', "driver is an explicit resource card")
    require(ui, 'driverPicker.launch(', "driver card opens the Android document picker")
    require(ui, 'require(!driverUri.isNullOrBlank())', "no built-in driver is silently selected")
    require(ui, 'Text("ANÁLISIS DE FOLDER GAME"', "launcher shows folder analysis in its own UI")
    require(ui, 'ODYSSEY_TITLE_ID = "0100000000010000"', "launcher uses Super Mario Odyssey title ID")
    require(ui, 'GameShortcuts.EXTRA_TITLE_ID, ODYSSEY_TITLE_ID', "Play hands the selected game to nx2ARM")
    require(ui, 'verifyDocumentTreeCopy(this@MainActivity, Uri.parse(gameFolderUri), gameFolder)',
            "private staging copy is verified")
    require(ui, 'deleteCopiedSourceFiles', "source cleanup is absent from launcher source") if False else None
    if 'deleteCopiedSourceFiles' in ui:
        raise SystemExit("FAIL: launcher must never delete the user's selected source files")
    require(runtime, 'else runGate(ported.pack, ported.name)', "nx2ARM launch enters its shared run gate")
    require(runtime, 'LibraryFileScanner.portFromPack(pack)', "nx2ARM validates portable pack structure")
    require(runtime, 'Player.run(this, ported, name, rebuild, config)', "nx2ARM Player launches the prepared pack")
    require(service, 'com.lixmodz.ouodyssey.MainActivity::class.java',
            "preparation notification returns to the dedicated launcher")
    print("PASS: dedicated launcher and real nx2ARM launch handoff are connected.")
    print("NOTE: source-level validation is not a device/gameplay test.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
