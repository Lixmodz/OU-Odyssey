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
    require(ui, 'putString("driver_uri", uri.toString())', "selected driver URI is saved")
    require(ui, 'putString("keys_uri", uri.toString())', "selected keys URI is saved")
    require(ui, 'putString("firmware_uri", uri.toString())', "selected firmware URI is saved")
    require(ui, 'enabled = false', "game start is not falsely presented as operational")

    forbid(ui, 'PortService.start(', "game-data processing / launch callback")
    forbid(ui, 'firmwareRepository.unpack(', "firmware unpacking")
    forbid(ui, 'nxPrefs.writeKeys(', "key installation into the runtime")
    forbid(ui, 'copyDocument(this@MainActivity, Uri.parse(keysUri)', "protected key-file ingestion")

    print("PASS: safe launcher UI and folder analysis are connected.")
    print("NOTE: source-level validation is not a device test or a gameplay compatibility claim.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
