#!/usr/bin/env python3
"""Validate OU-Odyssey's safe launcher UI and local folder analysis."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAUNCHER = ROOT / "app/src/main/java/com/lixmodz/ouodyssey/MainActivity.kt"


def require(source: str, token: str, label: str) -> None:
    if token not in source:
        raise SystemExit(f"FAIL: missing {label}: {token}")
    print(f"PASS: {label}")


def forbid(source: str, token: str, label: str) -> None:
    if token in source:
        raise SystemExit(f"FAIL: forbidden protected-content operation found ({label}): {token}")
    print(f"PASS: no {label}")


def main() -> int:
    if not LAUNCHER.is_file():
        raise SystemExit(f"FAIL: launcher source missing: {LAUNCHER}")
    ui = LAUNCHER.read_text(encoding="utf-8")

    require(ui, 'Text("OU-ODYSSEY"', "dedicated OU-Odyssey header")
    require(ui, 'Text("SUPER MARIO ODYSSEY  •  ANDROID"', "correct game identity")
    require(ui, 'ActivityResultContracts.OpenDocumentTree()', "Folder Game directory picker")
    require(ui, 'LaunchedEffect(folder)', "automatic folder analysis")
    require(ui, 'inspectGameFolder(context, Uri.parse(folder))', "folder scanner receives selected URI")
    require(ui, 'driverPicker.launch(arrayOf("*/*"))', "Vulkan driver file picker")
    require(ui, 'keysPicker.launch(arrayOf("*/*"))', "Prod.keys selection button")
    require(ui, 'firmwarePicker.launch(arrayOf("*/*"))', "firmware selection button")
    require(ui, 'onSave("driver_uri", uri.toString())', "selected driver URI is saved")
    require(ui, 'onSave("keys_uri", uri.toString())', "selected keys URI is saved")
    require(ui, 'onSave("firmware_uri", uri.toString())', "selected firmware URI is saved")
    require(ui, 'else "PREPARAR ARCHIVOS"', "preparation button has an accurate action label")
    require(ui, 'copyDocumentTree(this@MainActivity, source, staging)', "button copies selected game folder into private app storage")
    require(ui, 'verifyDocumentTreeCopy(this@MainActivity, source, staging)', "copied game folder is integrity-verified")
    require(ui, '.putBoolean("source_copy_verified", true)', "verified preparation state is persisted")
    require(ui, 'LibraryFileScanner.portFromPack(File(path))', "JUGAR checks nx2ARM's indexed package")
    require(ui, 'if (canPlay)', "JUGAR is hidden until a valid package exists")
    require(ui, 'Text("   JUGAR"', "dedicated JUGAR button exists")
    require(ui, '.setAction(GameShortcuts.ACTION)', "JUGAR uses nx2ARM's official launch route")
    require(ui, '.putExtra(GameShortcuts.EXTRA_TITLE_ID, "0100000000010000")', "JUGAR targets the Odyssey title ID")

    forbid(ui, 'PortService.start(', "game-data processing / launch callback")
    forbid(ui, 'firmwareRepository.unpack(', "firmware unpacking")
    forbid(ui, 'nxPrefs.writeKeys(', "key installation into the runtime")
    forbid(ui, 'copyDocument(this@MainActivity, Uri.parse(keysUri)', "protected key-file ingestion")

    require(ui, 'Los originales se conservaron.', "source files are explicitly preserved")
    print("PASS: safe local file preparation and verified nx2ARM launch gate are connected.")
    print("NOTE: JUGAR only appears for an already indexed valid package; this does not generate protected game packages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
