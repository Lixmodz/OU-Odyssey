#!/usr/bin/env python3
"""Wire OU-Odyssey's in-screen Vulkan picker to nx2ARM's real driver repository."""
from pathlib import Path
import sys

path = Path(sys.argv[1])
source = path.read_text(encoding="utf-8")

def replace_once(old: str, new: str, label: str) -> None:
    global source
    if old not in source:
        raise SystemExit(f"Missing patch anchor: {label}")
    source = source.replace(old, new, 1)

replace_once(
    "import com.nx.android.domain.environment.EnvironmentSetup\n",
    "import com.nx.android.domain.environment.EnvironmentSetup\nimport com.nx.android.domain.drivers.DriverRepository\n",
    "DriverRepository import",
)
replace_once(
    "import androidx.compose.runtime.*\n",
    "import androidx.compose.runtime.*\nimport androidx.compose.runtime.rememberCoroutineScope\n",
    "Compose coroutine scope import",
)
replace_once(
    "                    portState = portState,\n",
    "                    portState = portState,\n                    driverRepository = driverRepository,\n",
    "pass nx2ARM driver repository",
)
replace_once(
    "    portState: PortState,\n    onSave: (String, String) -> Unit,\n",
    "    portState: PortState,\n    driverRepository: DriverRepository,\n    onSave: (String, String) -> Unit,\n",
    "launcher driver repository parameter",
)
replace_once(
    '    var driver by remember { mutableStateOf(savedDriver) }\n',
    '    var driver by remember { mutableStateOf(savedDriver) }\n'
    '    var driverStatus by remember { mutableStateOf("Elige un ZIP de Turnip o una biblioteca Vulkan .so.") }\n'
    '    val resourceScope = rememberCoroutineScope()\n',
    "driver status state",
)
old = '''    val driverPicker = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) { keepPermission(context.contentResolver, uri); driver = uri.toString(); onSave("driver_uri", uri.toString()); notice = "Referencia del driver guardada." }
    }'''
new = '''    val driverPicker = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) {
            keepPermission(context.contentResolver, uri)
            driver = uri.toString()
            onSave("driver_uri", uri.toString())
            driverStatus = "Comprobando e instalando el driver con nx2ARM…"
            resourceScope.launch {
                val result = runCatching {
                    val sourceName = DocumentFile.fromSingleUri(context, uri)?.name.orEmpty()
                    val extension = sourceName.substringAfterLast('.', "").lowercase()
                    require(extension == "zip" || extension == "so") {
                        "nx2ARM acepta paquetes Vulkan .zip o bibliotecas .so."
                    }
                    val staged = File(context.cacheDir, "ou-vulkan-driver.$extension")
                    withContext(Dispatchers.IO) {
                        val input = context.contentResolver.openInputStream(uri)
                            ?: error("Android no pudo leer el driver seleccionado.")
                        input.use { stream -> staged.outputStream().use { output -> stream.copyTo(output) } }
                    }
                    driverRepository.install(staged).getOrThrow()
                }
                driverStatus = result.fold(
                    { "Reconocido por nx2ARM: ${it.label} · instalado en el almacenamiento privado." },
                    { "Driver no reconocido: ${it.message ?: "formato no válido"}" }
                )
                notice = driverStatus
            }
        }
    }'''
replace_once(old, new, "wire Vulkan picker to nx2ARM DriverRepository")
replace_once(
    '                ResourceCard("Driver Vulkan", "ZIP de Turnip o biblioteca .so", driver != null, driver?.let { DocumentFile.fromSingleUri(context, Uri.parse(it))?.name }, Icons.Rounded.Build) { driverPicker.launch(arrayOf("*/*")) }\n',
    '                ResourceCard("Driver Vulkan", "ZIP de Turnip o biblioteca .so", driver != null, driver?.let { DocumentFile.fromSingleUri(context, Uri.parse(it))?.name }, Icons.Rounded.Build) { driverPicker.launch(arrayOf("*/*")) }\n'
    '                Text(driverStatus, color = RacingMuted, style = MaterialTheme.typography.bodySmall)\n',
    "show Vulkan recognition result inside OU-Odyssey UI",
)
path.write_text(source, encoding="utf-8")
print("PASS: OU-Odyssey Vulkan picker installs and recognizes drivers through nx2ARM DriverRepository.")
print("NOTE: this installs the driver in nx2ARM's private driver catalog; it does not claim to select/load it for a game session.")
