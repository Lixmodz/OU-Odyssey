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
    require(ui, 'else "IMPORTAR PAQUETE NX2ARM"', "button clearly imports an existing nx2ARM portable pack")
    require(ui, 'copyDocumentTree(this@MainActivity, source, staging)', "selected portable pack is staged in app storage")
    require(ui, 'verifyDocumentTreeCopy(this@MainActivity, source, staging)', "staged portable pack is integrity-verified")
    require(ui, 'LibraryFileScanner.portFromPack(prepared)', "portable pack manifest is inspected by nx2ARM scanner")
    require(ui, 'libraryState.importPack(prepared)', "portable pack is registered in nx2ARM library")
    require(ui, 'prepared_pack_path', "imported package path is persisted for launch readiness")
    require(ui, 'portable_pack_verified', "portable package validation state is persisted")
    require(ui, 'PortablePack.validate(File(path))', "JUGAR checks the complete portable pack structure")
    require(ui, 'if (canPlay)', "JUGAR is hidden until a valid package exists")
    require(ui, 'Text("   JUGAR"', "dedicated JUGAR button exists")
    require(ui, '.setAction(GameShortcuts.ACTION)', "JUGAR uses nx2ARM's official launch route")
    require(ui, '.putExtra(GameShortcuts.EXTRA_TITLE_ID, "0100000000010000")', "JUGAR targets the Odyssey title ID")

    forbid(ui, 'PortService.start(', "game-data processing / launch callback")
    forbid(ui, 'firmwareRepository.unpack(', "firmware unpacking")
    forbid(ui, 'nxPrefs.writeKeys(', "key installation into the runtime")
    forbid(ui, 'copyDocument(this@MainActivity, Uri.parse(keysUri)', "protected key-file ingestion")

    require(ui, 'No es un paquete portable nx2ARM', "raw folders are not falsely reported as compiled packages")
    print("PASS: nx2ARM portable-pack import, validation, and launch gate are connected.")
    print("NOTE: this imports an already generated portable pack; it does not compile raw encrypted game dumps.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
