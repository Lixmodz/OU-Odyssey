#!/usr/bin/env python3
"""Apply OU-Odyssey's compact quick-launch controls to the real nx2ARM shell."""
from __future__ import annotations

import pathlib
import sys

MARKER = "// OU-ODYSSEY QUICK LAUNCH CONTROLS"
ANCHOR = "            Box(Modifier.weight(1f)) {"
INSERT = """            // OU-ODYSSEY QUICK LAUNCH CONTROLS
            // Keep nx2ARM's real library, environment, driver and game-run callbacks.
            if (Tab.entries[tab] == Tab.LIBRARY) {
                val selectedEntry = lib.visible().getOrNull(lib.heroIndex)
                val selectedTitleId = selectedEntry?.titleId.orEmpty()
                Column(
                    Modifier.fillMaxWidth().padding(horizontal = 12.dp, vertical = 4.dp),
                    verticalArrangement = Arrangement.spacedBy(2.dp),
                ) {
                    Row(
                        Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.SpaceEvenly,
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        TextButton(onClick = { importPackHelp = true }) {
                            Text("CARPETA")
                        }
                        TextButton(onClick = {
                            onRequest(PickerRequest(
                                PickerMode.FILE, emptySet(), null,
                                locale.str(R.string.onb_choose_prod_keys),
                                onPicked = { file -> actions.onSetKeys(file.path) },
                            ))
                        }) {
                            Text("PROD KEYS")
                        }
                        TextButton(onClick = {
                            onRequest(PickerRequest(
                                PickerMode.FILE, setOf("zip"), null,
                                locale.str(R.string.fw_pick),
                                onPicked = { file -> actions.onImportFirmware(file) },
                            ))
                        }) {
                            Text("FIRMWARE")
                        }
                        TextButton(onClick = onDrivers) {
                            Text("VULKAN")
                        }
                    }
                    Row(
                        Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.Center,
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        TextButton(
                            enabled = !port.running,
                            onClick = { tab = Tab.BUILDS.ordinal },
                        ) {
                            Text("RECOPILAR JUEGO")
                        }
                    }
                    Row(
                        Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.Center,
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        if (selectedEntry?.pack != null && selectedTitleId.isNotBlank()) {
                            TextButton(
                                enabled = !port.running,
                                onClick = { actions.onRunByTitleId(selectedTitleId) },
                            ) {
                                Text(if (port.running) "PREPARANDO…" else "JUGAR")
                            }
                        } else {
                            Text(
                                if (port.running) "Preparando: ${port.stageName} · ${port.stageStep}"
                                else "Selecciona un juego preparado en la biblioteca",
                                style = MaterialTheme.typography.labelSmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                            )
                        }
                    }
                }
            }
            // END OU-ODYSSEY QUICK LAUNCH CONTROLS

"""
def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: apply_ou_odyssey_quick_launcher.py AppRoot.kt")
    path = pathlib.Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"AppRoot source not found: {path}")
    source = path.read_text(encoding="utf-8")
    if MARKER in source:
        print("PASS: quick-launch controls already applied")
        return 0
    if source.count(ANCHOR) != 1:
        raise SystemExit(f"expected one MainScreen insertion point, found {source.count(ANCHOR)}")
    updated = source.replace(ANCHOR, INSERT + ANCHOR, 1)
    required = [
        "actions.onSetKeys(file.path)",
        "actions.onImportFirmware(file)",
        "onDrivers",
        "actions.onRunByTitleId(selectedTitleId)",
        "selectedEntry?.pack != null",
        "tab = Tab.BUILDS.ordinal",
        "Text(\"RECOPILAR JUEGO\")",
    ]
    missing = [token for token in required if token not in updated]
    if missing:
        raise SystemExit(f"quick-launch callback validation failed: {missing}")
    path.write_text(updated, encoding="utf-8")
    print("PASS: quick-launch controls are wired to nx2ARM's existing callbacks")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
