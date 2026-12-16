#!/usr/bin/env python3
"""Install the dedicated portrait OU-Odyssey launcher over nx2ARM's real app shell."""
from __future__ import annotations
import pathlib, sys

MARKER = "// OU-ODYSSEY DEDICATED HOME"
BOX_ANCHOR = '            Box(Modifier.weight(1f)) {\n                when (Tab.entries[tab]) {'
CLOSE_ANCHOR = '                }\n            }\n            if (port.running || buildsViewModel.gameInfo.reading) {'
TOPBAR = """            TopBar(
                selected = tab,
                onSelect = { tab = it.ordinal },
                onRefresh = { lib.rescan() },
                onImportPack = { importPackHelp = true },
                onSettings = { settingsOpen = true },
                onFaq = { faqOpen = true },
                chip = environmentCheckUiState.chip,
                onChip = onEnvCheck,
            )"""
HEADER = """            Row(
                Modifier.fillMaxWidth().padding(horizontal = 22.dp, vertical = 14.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween,
            ) {
                Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
                    Text("OU-ODYSSEY", style = MaterialTheme.typography.headlineSmall,
                        fontWeight = FontWeight.Black, color = Color(0xFF7C6CFF))
                    Text("SUPER MARIO ODYSSEY  ·  ANDROID",
                        style = MaterialTheme.typography.labelMedium, color = Color(0xFF8994AA))
                }
                Text("OD", modifier = Modifier.clip(RoundedCornerShape(12.dp))
                    .background(Color(0xFF251F45)).padding(horizontal = 16.dp, vertical = 10.dp),
                    color = Color(0xFF7C6CFF), fontWeight = FontWeight.Black)
            }"""
HOME = """            // OU-ODYSSEY DEDICATED HOME
            if (Tab.entries[tab] == Tab.LIBRARY) {
                var chosenSource by remember { mutableStateOf<java.io.File?>(null) }
                var selectedFolder by remember { mutableStateOf("") }
                var sources by remember { mutableStateOf<List<java.io.File>>(emptyList()) }
                var showSources by remember { mutableStateOf(false) }
                val chosen = lib.visible().firstOrNull { it.titleId.equals("0100000000010000", true) }
                val titleId = "0100000000010000"
                Column(Modifier.fillMaxSize().padding(horizontal = 18.dp, vertical = 8.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(26.dp))
                        .background(Color(0xFF151D30)).padding(20.dp),
                        verticalArrangement = Arrangement.spacedBy(14.dp)) {
                        Text("✦  TU JUEGO", color = Color(0xFF7C6CFF),
                            style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold)
                        Text("Super Mario Odyssey", color = Color(0xFFEAF2FF),
                            style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Black)
                        Text("Una experiencia dedicada. Un solo juego. Tu biblioteca siempre lista.",
                            color = Color(0xFF8994AA), style = MaterialTheme.typography.bodyLarge)
                        androidx.compose.material3.Button(
                            modifier = Modifier.fillMaxWidth().height(58.dp),
                            onClick = {
                                onRequest(PickerRequest(PickerMode.DIR, emptySet(), java.io.File("/storage"),
                                    "Selecciona la carpeta del juego",
                                    onPicked = { folder ->
                                        selectedFolder = folder.absolutePath
                                        sources = folder.walkTopDown().maxDepth(2)
                                            .filter { it.isFile && GAME_FILE_EXTENSIONS.any { ext ->
                                                it.name.endsWith(".$ext", ignoreCase = true)
                                            } }.take(100).toList()
                                        chosenSource = sources.singleOrNull()
                                        showSources = sources.size > 1
                                    }))
                            }, shape = RoundedCornerShape(16.dp),
                            colors = androidx.compose.material3.ButtonDefaults.buttonColors(
                                containerColor = Color(0xFF7C6CFF), contentColor = Color(0xFFFFFFFF))) {
                            Text("▢   FOLDER GAME", fontWeight = FontWeight.Black)
                        }
                        androidx.compose.material3.Button(
                            modifier = Modifier.fillMaxWidth().height(58.dp),
                            enabled = chosenSource != null && !port.running,
                            onClick = { chosenSource?.let { buildsViewModel.setTarget(it); tab = Tab.BUILDS.ordinal } },
                            shape = RoundedCornerShape(16.dp),
                            colors = androidx.compose.material3.ButtonDefaults.buttonColors(
                                containerColor = Color(0xFF7C6CFF), contentColor = Color(0xFFFFFFFF),
                                disabledContainerColor = Color(0xFF29313D),
                                disabledContentColor = Color(0xFF687383))) {
                            Text("PREPARAR JUEGO", fontWeight = FontWeight.Black)
                        }
                        Row(verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                            Text("▱", color = Color(0xFF8994AA))
                            Text(when {
                                chosenSource != null -> chosenSource!!.name
                                selectedFolder.isNotBlank() -> "Carpeta seleccionada; elige el archivo principal"
                                else -> "Aún no has seleccionado el juego"
                            }, color = Color(0xFF8994AA), style = MaterialTheme.typography.bodyMedium,
                                maxLines = 2)
                        }
                        if (chosen?.pack != null) {
                            Text("Preparación completada", color = Color(0xFF7C6CFF),
                                fontWeight = FontWeight.SemiBold)
                            androidx.compose.material3.Button(
                                modifier = Modifier.fillMaxWidth().height(54.dp),
                                onClick = { actions.onRunByTitleId(titleId) },
                                shape = RoundedCornerShape(16.dp),
                                colors = androidx.compose.material3.ButtonDefaults.buttonColors(
                                    containerColor = Color(0xFF7C6CFF), contentColor = Color(0xFFFFFFFF))) {
                                Text("PLAY", fontWeight = FontWeight.Black)
                            }
                        }
                    }
                    Text("RECURSOS", color = Color(0xFF7C6CFF),
                        style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold)
                    Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(22.dp))
                        .background(Color(0xFF151D30)).padding(horizontal = 14.dp, vertical = 6.dp)) {
                        TextButton(modifier = Modifier.fillMaxWidth(), onClick = {
                            onRequest(PickerRequest(PickerMode.FILE, emptySet(), null,
                                locale.str(R.string.onb_choose_prod_keys),
                                onPicked = { f -> actions.onSetKeys(f.path) }))
                        }) {
                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween,
                                verticalAlignment = Alignment.CenterVertically) {
                                Text("🔑   PROD KEYS", color = Color(0xFFEAF0F7))
                                Text("Añadir", color = Color(0xFF7C6CFF), fontWeight = FontWeight.SemiBold)
                            }
                        }
                        TextButton(modifier = Modifier.fillMaxWidth(), onClick = {
                            onRequest(PickerRequest(PickerMode.FILE, setOf("zip"), null,
                                locale.str(R.string.fw_pick),
                                onPicked = { f -> actions.onImportFirmware(f) }))
                        }) {
                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween,
                                verticalAlignment = Alignment.CenterVertically) {
                                Text("📦   FIRMWARE", color = Color(0xFFEAF0F7))
                                Text("Añadir", color = Color(0xFF7C6CFF), fontWeight = FontWeight.SemiBold)
                            }
                        }
                        TextButton(modifier = Modifier.fillMaxWidth(), onClick = onDrivers) {
                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween,
                                verticalAlignment = Alignment.CenterVertically) {
                                Text("🎮   DRIVER VULKAN", color = Color(0xFFEAF0F7))
                                Text("Añadir", color = Color(0xFF7C6CFF), fontWeight = FontWeight.SemiBold)
                            }
                        }
                    }
                    Text(if (port.running) "Preparación en curso…" else "INICIO DIRECTO",
                        color = Color(0xFF8994AA), style = MaterialTheme.typography.bodySmall)
                }
                if (showSources) {
                    AlertDialog(onDismissRequest = { showSources = false },
                        title = { Text("Selecciona el archivo principal") },
                        text = { Column { sources.take(20).forEach { source ->
                            TextButton(onClick = { chosenSource = source; showSources = false }) {
                                Text(source.name, maxLines = 1)
                            }
                        } } },
                        confirmButton = { TextButton(onClick = { showSources = false }) { Text("Cerrar") } })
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
    if source.count(TOPBAR) != 1: raise SystemExit("expected one upstream TopBar call")
    updated = source.replace(TOPBAR, HEADER + "\n            " + TOPBAR, 1)
    updated = updated.replace(BOX_ANCHOR, HOME + BOX_ANCHOR, 1)
    updated = updated.replace(CLOSE_ANCHOR,
        '                }\n            }\n            }\n            if (port.running || buildsViewModel.gameInfo.reading) {', 1)
    checks = ["OU-ODYSSEY", "SUPER MARIO ODYSSEY  ·  ANDROID", "TU JUEGO",
              "FOLDER GAME", "PREPARAR JUEGO", "RECURSOS", "INICIO DIRECTO",
              "Selecciona la carpeta del juego",
              "Carpeta seleccionada; elige el archivo principal",
              "Aún no has seleccionado el juego",
              "Selecciona el archivo principal", "Preparación completada",
              "Preparación en curso…", "PLAY",
              "actions.onSetKeys(f.path)", "actions.onImportFirmware(f)", "onDrivers",
              'Text("🔑   PROD KEYS"', 'Text("📦   FIRMWARE"', 'Text("🎮   DRIVER VULKAN"',
              'Text("Añadir"', "Arrangement.SpaceBetween",
              "actions.onRunByTitleId(titleId)", "chosenSource != null", "Tab.BUILDS.ordinal",
              "onSelect = { tab = it.ordinal }", "onRefresh = { lib.rescan() }",
              "onSettings = { settingsOpen = true }", "onFaq = { faqOpen = true }"]
    missing = [x for x in checks if x not in updated]
    if missing: raise SystemExit(f"home wiring validation failed: {missing}")
    if updated.count(TOPBAR) != 1 or updated.index(HEADER) > updated.index(TOPBAR):
        raise SystemExit("navigation validation failed: expected one original TopBar below OU-Odyssey header")
    if updated.count(HEADER) != 1 or updated.count(MARKER) != 1:
        raise SystemExit("branding validation failed: expected one OU-Odyssey header and one dedicated home")
    if "sources.take(20)" not in updated or "sources.singleOrNull()" not in updated:
        raise SystemExit("file selection validation failed: expected single-file auto-select and multi-file chooser")
    if "enabled = chosenSource != null && !port.running" not in updated:
        raise SystemExit("prepare button validation failed: expected source and running-state guard")
    path.write_text(updated, encoding="utf-8")
    print("PASS: dedicated WAA-style portrait home wired to nx2ARM callbacks")
    return 0
if __name__ == "__main__": raise SystemExit(main())
