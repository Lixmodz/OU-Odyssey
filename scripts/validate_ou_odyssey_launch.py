#!/usr/bin/env python3
"""Validate OU-Odyssey's UI handoff to the original nx2ARM BUILDS screen."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAUNCHER = ROOT / "app/src/main/java/com/lixmodz/ouodyssey/MainActivity.kt"
STAGER = ROOT / "scripts/stage_nx2arm_android_app.sh"


def require(source: str, token: str, label: str) -> None:
    if token not in source:
        raise SystemExit(f"FAIL: missing {label}: {token}")
    print(f"PASS: {label}")


def forbid(source: str, token: str, label: str) -> None:
    if token in source:
        raise SystemExit(f"FAIL: obsolete implementation remains ({label}): {token}")
    print(f"PASS: obsolete {label} removed")


def main() -> int:
    if not LAUNCHER.is_file() or not STAGER.is_file():
        raise SystemExit("FAIL: launcher source or nx2ARM staging script is missing")
    ui = LAUNCHER.read_text(encoding="utf-8")
    stage = STAGER.read_text(encoding="utf-8")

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
    require(ui, 'else "PREPARAR JUEGO"', "button keeps the OU-Odyssey label")
    require(ui, 'Nx2MainActivity.EXTRA_TAB, 1', "button requests the original nx2ARM BUILDS tab")
    require(ui, "Nx2MainActivity.EXTRA_PICK_GAME, true", "button requests the original nx2ARM game picker")
    require(stage, 'const val EXTRA_PICK_GAME = "pickGame"', "nx2ARM exposes the native game-picker handoff")
    require(stage, "openGamePicker = launchPickGame", "native AppRoot receives the picker request")
    require(stage, 'PickerMode.FILE, GAME_FILE_EXTENSIONS, File("/storage")', "handoff uses nx2ARM native game-file filter")
    require(stage, "buildsViewModel.setTarget(file)", "selected file enters the original BuildsViewModel flow")
    require(ui, 'Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP', "existing nx2ARM task is reused")
    require(ui, 'Abriendo el selector original de nx2ARM para iniciar la recopilación.', "UI reports the real navigation action")
    require(stage, 'var launchTab by mutableStateOf(0)', "warm-launch tab change triggers Compose recomposition")
    require(stage, 'if (intent.hasExtra(EXTRA_TAB))', "nx2ARM accepts tab-only warm-launch intents")
    require(stage, 'launchTab = intent.getIntExtra(EXTRA_TAB, launchTab)', "warm launch updates the selected tab")
    require(ui, 'Text("   JUGAR"', "dedicated JUGAR button remains in the UI")

    forbid(ui, 'copyDocumentTree(this@MainActivity, source, staging)', "custom game-folder copy pipeline")
    forbid(ui, 'LibraryFileScanner.portFromPack(prepared)', "portable-pack import substitute")
    forbid(ui, 'libraryState.importPack(prepared)', "portable-pack registration substitute")
    forbid(ui, 'private fun prepareAndLaunch(', "obsolete custom preparation routine")
    forbid(ui, 'No es un paquete portable nx2ARM', "old portable-pack-only error path")

    print("PASS: OU-Odyssey hands PREPARAR JUEGO to the original nx2ARM BUILDS screen.")
    print("NOTE: actual preparation and game launch still require on-device verification.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
