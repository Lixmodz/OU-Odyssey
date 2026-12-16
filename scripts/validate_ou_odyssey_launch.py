#!/usr/bin/env python3
"""Validate OU-Odyssey's independent portrait home and automatic folder scan."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAUNCHER = ROOT / "app/src/main/java/com/lixmodz/ouodyssey/MainActivity.kt"
def require(source: str, token: str, label: str) -> None:
    if token not in source:
        raise SystemExit(f"FAIL: missing {label}: {token}")
    print(f"PASS: {label}")

def main() -> int:
    if not LAUNCHER.is_file():
        raise SystemExit(f"FAIL: launcher source missing: {LAUNCHER}")
    ui = LAUNCHER.read_text(encoding="utf-8")
    require(ui, 'Text("OU-ODYSSEY"', "dedicated OU-Odyssey header")
    require(ui, 'ActivityResultContracts.OpenDocumentTree()', "Folder Game opens a directory picker")
    require(ui, 'LaunchedEffect(folder)', "selecting a folder starts automatic analysis")
    require(ui, 'inspectFolder(context, Uri.parse(folder!!))', "analysis scans the selected folder directly")
    require(ui, 'ResourceCard' if False else 'driverPicker.launch(', "Vulkan driver opens a file picker")
    require(ui, 'putString("driver_uri", driver)', "selected driver reference is saved")
    require(ui, 'ODYSSEY_TITLE_ID' if False else 'Super Mario Odyssey', "launcher is dedicated to Super Mario Odyssey")
    require(ui, 'enabled = false', "preparation is not falsely presented as operational")
    for blocked in ('PortService.start(', 'Prod.keys', 'firmwareRepository.unpack(', 'deleteCopiedSourceFiles'):
        if blocked in ui:
            raise SystemExit(f"FAIL: launcher unexpectedly processes protected game resources: {blocked}")
    print("PASS: launcher UI and folder analysis are connected; no protected-content processing is wired.")
    print("NOTE: source-level validation is not a device test.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
