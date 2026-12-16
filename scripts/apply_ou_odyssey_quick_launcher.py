#!/usr/bin/env python3
"""Replace the nx2ARM library landing page with the dedicated OU-Odyssey home."""
from __future__ import annotations
import pathlib, sys

MARKER = "// OU-ODYSSEY DEDICATED HOME"
BOX_ANCHOR = '            Box(Modifier.weight(1f)) {\n                when (Tab.entries[tab]) {'
CLOSE_ANCHOR = '                }\n            }\n            if (port.running || buildsViewModel.gameInfo.reading) {'
HOME = """            // OU-ODYSSEY DEDICATED HOME
            if (Tab.entries[tab] == Tab.LIBRARY) {
                val chosen = lib.visible().getOrNull(lib.heroIndex)
                val titleId = chosen?.titleId.orEmpty()
                var sources by remember { mutableStateOf<List<java.io.File>>(emptyList()) }
                var showSources by remember { mutableStateOf(false) }
                Column(
                    Modifier.fillMaxSize().padding(horizontal = 18.dp, vertical = 12.dp),
                    verticalArrangement = Arrangement.spacedBy(14.dp),
                ) {
                    Column(
                        Modifier.fillMaxWidth().clip(RoundedCornerShape(24.dp))
                            .background(Color(0xFF302044)).padding(18.dp),
                        verticalArrangement = Arrangement.spacedBy(8.dp),
                    ) {
                        Text("SUPER MARIO ODYSSEY", style = MaterialTheme.typography.headlineSmall,
                            fontWeight = FontWeight.Black, color = Color.White)
                        Text("0100000000010000  ·  MOTOR nx2ARM",
                            style = MaterialTheme.typography.labelMedium, color = Color(0xFFD9C6F5))
                        Text(
                            when {
                                port.running -> "Preparando: ${port.stageName} · ${port.stageStep}"
                                chosen?.pack != null -> "Preparación completada"
                                else -> "Selecciona los archivos de tu juego para comenzar"
                            },
                            color = Color(0xFFE9DDF8), style = MaterialTheme.typography.bodyMedium,
                        )
                    }
                    Text("MI JUEGO", style = MaterialTheme.typography.titleMedium,
                        fontWeight = FontWeight.Bold, color = MaterialTheme.colorScheme.onBackground)
                    Column(
                        Modifier.fillMaxWidth().clip(RoundedCornerShape(20.dp))
                            .background(Color(0xFF241A32)).padding(12.dp),
                        verticalArrangement = Arrangement.spacedBy(8.dp),
                    ) {
                        TextButton(
                            modifier = Modifier.fillMaxWidth(),
                            onClick = {
                                onRequest(PickerRequest(PickerMode.DIR, emptySet(), java.io.File("/storage"),
                                    "Selecciona la carpeta con los archivos del juego",
                                    onPicked = { folder ->
                                        sources = folder.walkTopDown().maxDepth(2)
                                            .filter { it.isFile && GAME_FILE_EXTENSIONS.any { ext ->
                                                it.name.endsWith(".$ext", ignoreCase = true)
                                            } }.take(100).toList()
                                        showSources = true
                                    }))
                            }) { Text("📁  CARPETA DEL JUEGO") }
                        TextButton(modifier = Modifier.fillMaxWidth(), onClick = {
                            onRequest(PickerRequest(PickerMode.FILE, emptySet(), null,
                                locale.str(R.string.onb_choose_prod_keys),
                                onPicked = { f -> actions.onSetKeys(f.path) }))
                        }) { Text("🔑  PROD KEYS") }
                        TextButton(modifier = Modifier.fillMaxWidth(), onClick = {
                            onRequest(PickerRequest(PickerMode.FILE, setOf("zip"), null,
                                locale.str(R.string.fw_pick),
                                onPicked = { f -> actions.onImportFirmware(f) }))
                        }) { Text("📦  FIRMWARE") }
                        TextButton(modifier = Modifier.fillMaxWidth(), onClick = onDrivers) {
                            Text("🎮  DRIVER VULKAN")
                        }
                    }
                    if (chosen?.pack == null) {
                        TextButton(
                            modifier = Modifier.fillMaxWidth(),
                            enabled = !port.running,
                            onClick = {
                                buildsViewModel.setTarget(lib.buildsTarget)
                                tab = Tab.BUILDS.ordinal
                            },
                        ) { Text("RECOPILAR JUEGO") }
                    }
                    Spacer(Modifier.weight(1f))
                    androidx.compose.material3.Button(
                        modifier = Modifier.fillMaxWidth().height(58.dp),
                        enabled = chosen?.pack != null && titleId.isNotBlank() && !port.running,
                        onClick = { actions.onRunByTitleId(titleId) },
                        shape = RoundedCornerShape(18.dp),
                    ) {
                        Text(if (port.running) "INICIANDO…" else "PLAY",
                            style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.Black)
                    }
                }
                if (showSources) {
                    AlertDialog(
                        onDismissRequest = { showSources = false },
                        title = { Text("Archivos compatibles encontrados") },
                        text = {
                            Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
                                if (sources.isEmpty()) Text("No se encontraron archivos compatibles.")
                                else {
                                    Text("Elige el archivo principal que se enviará al flujo de nx2ARM:")
                                    sources.take(20).forEach { source ->
                                        TextButton(onClick = {
                                            buildsViewModel.setTarget(source)
                                            showSources = false
                                            tab = Tab.BUILDS.ordinal
                                        }) { Text(source.name, maxLines = 1) }
                                    }
                                }
                            }
                        },
                        confirmButton = { TextButton(onClick = { showSources = false }) { Text("Cerrar") } },
                    )
                }
            } else {
"""
def main() -> int:
    if len(sys.argv) != 2: raise SystemExit("usage: apply_ou_odyssey_quick_launcher.py AppRoot.kt")
    path = pathlib.Path(sys.argv[1])
    source = path.read_text(encoding="utf-8")
    if MARKER in source:
        print("PASS: dedicated OU-Odyssey home already applied")
        return 0
    if source.count(BOX_ANCHOR) != 1:
        raise SystemExit(f"expected one main content anchor, found {source.count(BOX_ANCHOR)}")
    if source.count(CLOSE_ANCHOR) != 1:
        raise SystemExit(f"expected one main content closing anchor, found {source.count(CLOSE_ANCHOR)}")
    updated = source.replace(BOX_ANCHOR, HOME + BOX_ANCHOR, 1)
    updated = updated.replace(CLOSE_ANCHOR,
        '                }\n            }\n            }\n            if (port.running || buildsViewModel.gameInfo.reading) {', 1)
    # Remove the desktop-style tab labels while preserving settings, refresh, help and environment actions.
    updated = updated.replace("        Tab.entries.forEachIndexed { i, t ->",
                              "        if (false) Tab.entries.forEachIndexed { i, t ->", 1)
    checks = ["actions.onSetKeys(f.path)", "actions.onImportFirmware(f)", "onDrivers",
              "actions.onRunByTitleId(titleId)", "chosen?.pack != null", "Tab.BUILDS.ordinal"]
    missing = [x for x in checks if x not in updated]
    if missing: raise SystemExit(f"home wiring validation failed: {missing}")
    path.write_text(updated, encoding="utf-8")
    print("PASS: dedicated portrait-friendly home UI wired to nx2ARM callbacks")
    return 0
if __name__ == "__main__": raise SystemExit(main())
