#!/usr/bin/env python3
"""Static contract check for OU-Odyssey's real nx2ARM launch path."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app/src/main/java/com/nx/android/app/AppRoot.kt"
ACTIVITY = ROOT / "app/src/main/java/com/nx/android/MainActivity.kt"

def require(source: str, token: str, label: str) -> None:
    if token not in source:
        raise SystemExit(f"FAIL: missing {label}: {token}")
    print(f"PASS: {label}")

def main() -> int:
    for path in (APP, ACTIVITY):
        if not path.is_file():
            raise SystemExit(f"FAIL: staged source missing: {path}")
    app = APP.read_text(encoding="utf-8")
    activity = ACTIVITY.read_text(encoding="utf-8")

    require(app, 'Text("OU-ODYSSEY",', "launcher uses the dedicated OU-Odyssey brand header")
    require(app, 'FOLDER GAME', "launcher exposes the folder-first game flow")
    require(app, 'actions.onRunByTitleId(titleId)', "PLAY delegates to nx2ARM action")
    require(app, 'if (chosen?.pack != null)', "PLAY is only rendered for a registered prepared pack")
    require(app, 'enabled = chosenSource != null && !port.running',
            "preparation requires a selected source and idle runtime")
    require(activity, 'onRunByTitleId = { titleId ->', "MainActivity handles title-ID launch")
    require(activity, 'ActivityInfo.SCREEN_ORIENTATION_PORTRAIT', "launcher is locked to portrait")
    require(activity, 'prefs.put(PrefsStore.OB_COMPLETED, true)', "nx2ARM welcome wizard is bypassed in favor of launcher UI")
    require(activity, 'library.games.firstOrNull { it.titleId.equals(titleId, ignoreCase = true) }?.pack',
            "launch resolves the registered game pack by title ID")
    require(activity, 'else runGate(ported.pack, ported.name)', "launch enters the shared run gate")
    require(activity, 'LibraryFileScanner.portFromPack(pack)', "run gate validates portable pack structure")
    require(activity, 'LaunchDecision.START -> launchStart(ported, name, rebuild, config)',
            "run gate enforces process/busy decision")
    require(activity, 'Player.run(this, ported, name, rebuild, config)', "launch hands the pack to nx2ARM Player")
    print("PASS: static nx2ARM launch contract is connected end-to-end")
    print("NOTE: this is a source-level check, not a device/gameplay test.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
