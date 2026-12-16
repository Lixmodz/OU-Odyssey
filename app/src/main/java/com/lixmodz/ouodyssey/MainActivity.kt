package com.lixmodz.ouodyssey

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.FolderOpen
import androidx.compose.material.icons.rounded.Build
import androidx.compose.material.icons.rounded.Settings
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.documentfile.provider.DocumentFile
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.util.zip.ZipInputStream

private val OdysseyBg = Color(0xFF090D12)
private val OdysseyPanel = Color(0xFF151D26)
private val OdysseyLime = Color(0xFFB8F34A)
private val OdysseyMuted = Color(0xFF9AA7B5)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme(colorScheme = darkColorScheme(
                primary = OdysseyLime,
                onPrimary = Color(0xFF17200A),
                background = OdysseyBg,
                surface = OdysseyPanel,
                onSurface = Color(0xFFF3F6F8),
                onSurfaceVariant = OdysseyMuted
            )) {
                OdysseyHome()
            }
        }
    }
}

@Composable
private fun OdysseyHome() {
    val context = androidx.compose.ui.platform.LocalContext.current
    val prefs = remember { context.getSharedPreferences("ou_odyssey", 0) }
    var folder by remember { mutableStateOf(prefs.getString("game_folder", null)) }
    var driver by remember { mutableStateOf(prefs.getString("driver_uri", null)) }
    var driverName by remember { mutableStateOf(prefs.getString("driver_name", null)) }
    var driverStatus by remember { mutableStateOf(prefs.getString("driver_status", "Sin validar") ?: "Sin validar") }
    var resolution by remember { mutableStateOf(prefs.getString("resolution_mode", "720p") ?: "720p") }
    var folderSummary by remember { mutableStateOf("Aún no se ha analizado ninguna carpeta.") }
    var notice by remember { mutableStateOf("Selecciona Folder Game para analizar su contenido automáticamente.") }

    val folderPicker = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocumentTree()) { uri ->
        if (uri != null) {
            try {
                context.contentResolver.takePersistableUriPermission(
                    uri, Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_GRANT_WRITE_URI_PERMISSION
                )
            } catch (_: SecurityException) {
                runCatching { context.contentResolver.takePersistableUriPermission(uri, Intent.FLAG_GRANT_READ_URI_PERMISSION) }
            }
            folder = uri.toString()
            prefs.edit().putString("game_folder", uri.toString()).apply()
            notice = "Carpeta seleccionada. Analizando automáticamente…"
        }
    }
    val driverPicker = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) {
            try {
                context.contentResolver.takePersistableUriPermission(uri, Intent.FLAG_GRANT_READ_URI_PERMISSION)
            } catch (_: SecurityException) { }
            driver = uri.toString()
            driverName = DocumentFile.fromSingleUri(context, uri)?.name ?: "Driver seleccionado"
            driverStatus = "Analizando ZIP…"
            prefs.edit().putString("driver_uri", driver).putString("driver_name", driverName).putString("driver_status", driverStatus).apply()
            notice = "Archivo seleccionado. Comprobando su estructura…"
        }
    }

    LaunchedEffect(folder) {
        folderSummary = if (folder.isNullOrBlank()) {
            "Aún no se ha analizado ninguna carpeta."
        } else {
            withContext(Dispatchers.IO) { inspectFolder(context, Uri.parse(folder!!)) }
        }
    }

    LaunchedEffect(driver) {
        if (!driver.isNullOrBlank()) {
            driverStatus = withContext(Dispatchers.IO) { inspectDriverArchive(context, Uri.parse(driver!!)) }
            prefs.edit().putString("driver_status", driverStatus).apply()
            notice = driverStatus
        }
    }

    Scaffold(containerColor = OdysseyBg) { insets ->
        Column(
            modifier = Modifier.fillMaxSize().padding(insets).background(OdysseyBg)
                .verticalScroll(rememberScrollState()).padding(horizontal = 18.dp, vertical = 16.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
                    Text("OU-ODYSSEY", style = MaterialTheme.typography.titleLarge,
                        fontWeight = FontWeight.Black, color = OdysseyLime)
                    Text("SUPER MARIO ODYSSEY  •  ANDROID",
                        style = MaterialTheme.typography.labelSmall, color = OdysseyMuted)
                }
                Text("OD", modifier = Modifier.background(Color(0xFF21172D), RoundedCornerShape(14.dp))
                    .padding(horizontal = 18.dp, vertical = 12.dp),
                    color = OdysseyLime, fontWeight = FontWeight.Black)
            }

            Card(colors = CardDefaults.cardColors(containerColor = OdysseyPanel),
                shape = RoundedCornerShape(26.dp), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(20.dp), verticalArrangement = Arrangement.spacedBy(13.dp)) {
                    Text("✦  TU JUEGO", color = OdysseyLime, fontWeight = FontWeight.Bold)
                    Text("Super Mario Odyssey", style = MaterialTheme.typography.headlineMedium,
                        fontWeight = FontWeight.ExtraBold)
                    Text("Una experiencia dedicada. Un solo juego. Tu biblioteca siempre lista.",
                        color = OdysseyMuted, style = MaterialTheme.typography.bodyMedium)
                    Button(onClick = { folderPicker.launch(null) },
                        modifier = Modifier.fillMaxWidth().height(56.dp),
                        shape = RoundedCornerShape(16.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = OdysseyLime,
                            contentColor = Color(0xFF17200A))) {
                        Icon(Icons.Rounded.FolderOpen, contentDescription = null)
                        Text("   FOLDER GAME", fontWeight = FontWeight.ExtraBold)
                    }
                    Text(if (folder.isNullOrBlank()) "Aún no has seleccionado el juego."
                        else "Carpeta seleccionada y guardada.",
                        color = OdysseyMuted, style = MaterialTheme.typography.bodySmall)
                    Button(onClick = { notice = "La carpeta fue analizada. La preparación del juego no está conectada en esta versión." },
                        enabled = false, modifier = Modifier.fillMaxWidth().height(52.dp),
                        shape = RoundedCornerShape(16.dp),
                        colors = ButtonDefaults.buttonColors(disabledContainerColor = Color(0xFF29313D),
                            disabledContentColor = Color(0xFF687383))) {
                        Text("PREPARAR Y JUGAR", fontWeight = FontWeight.Bold)
                    }
                }
            }

            Card(colors = CardDefaults.cardColors(containerColor = OdysseyPanel),
                shape = RoundedCornerShape(18.dp), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text("ANÁLISIS DE FOLDER GAME", color = OdysseyLime, fontWeight = FontWeight.Bold)
                    Text(folderSummary, color = OdysseyMuted, style = MaterialTheme.typography.bodySmall)
                    Text("El análisis identifica archivos por nombre; no descifra ni modifica el contenido.",
                        color = OdysseyMuted, style = MaterialTheme.typography.labelSmall)
                }
            }

            Text("RECURSOS", color = OdysseyLime, fontWeight = FontWeight.Bold)
            Card(colors = CardDefaults.cardColors(containerColor = OdysseyPanel),
                shape = RoundedCornerShape(18.dp), modifier = Modifier.fillMaxWidth()) {
                Row(Modifier.fillMaxWidth().padding(15.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                    Surface(shape = RoundedCornerShape(12.dp), color = Color(0xFF26351B)) {
                        Icon(Icons.Rounded.Build, contentDescription = null, tint = OdysseyLime,
                            modifier = Modifier.padding(12.dp))
                    }
                    Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(3.dp)) {
                        Text("Driver Vulkan", fontWeight = FontWeight.Bold)
                        Text(driverName ?: "Selecciona tu archivo de controlador",
                            color = OdysseyMuted, style = MaterialTheme.typography.bodySmall, maxLines = 2)
                        Text(driverStatus, color = if (driverStatus.startsWith("ZIP válido")) OdysseyLime else OdysseyMuted,
                            style = MaterialTheme.typography.labelSmall, maxLines = 3)
                    }
                    OutlinedButton(onClick = { driverPicker.launch(arrayOf("application/zip", "application/octet-stream")) }) {
                        Text(if (driver == null) "Añadir" else "Cambiar")
                    }
                }
            }

            Card(colors = CardDefaults.cardColors(containerColor = OdysseyPanel),
                shape = RoundedCornerShape(18.dp), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        Icon(Icons.Rounded.Settings, contentDescription = null, tint = OdysseyLime)
                        Text("AJUSTES", fontWeight = FontWeight.Bold)
                    }
                    Text("Resolución de salida", color = OdysseyMuted, style = MaterialTheme.typography.bodySmall)
                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        listOf("720p", "1080p").forEach { mode ->
                            if (resolution == mode) {
                                Button(onClick = { resolution = mode; prefs.edit().putString("resolution_mode", mode).apply() },
                                    modifier = Modifier.weight(1f)) { Text(if (mode == "720p") "720p · 1280×720" else "1080p · 1920×1080") }
                            } else {
                                OutlinedButton(onClick = { resolution = mode; prefs.edit().putString("resolution_mode", mode).apply() },
                                    modifier = Modifier.weight(1f)) { Text(if (mode == "720p") "720p · 1280×720" else "1080p · 1920×1080") }
                            }
                        }
                    }
                    Text("Seleccionado: $resolution", color = OdysseyMuted, style = MaterialTheme.typography.labelSmall)
                }
            }
            Text(notice, color = MaterialTheme.colorScheme.secondary, style = MaterialTheme.typography.labelSmall)
            Text("OU-Odyssey  •  nx2ARM", color = OdysseyMuted, style = MaterialTheme.typography.labelSmall,
                modifier = Modifier.align(Alignment.CenterHorizontally))
        }
    }
}

private fun inspectDriverArchive(context: android.content.Context, uri: Uri): String {
    return try {
        val input = context.contentResolver.openInputStream(uri)
            ?: return "No se pudo leer el archivo seleccionado."
        input.use { stream ->
            ZipInputStream(stream).use { zip ->
                var entries = 0
                var libraries = 0
                var metadata = false
                while (true) {
                    val entry = zip.nextEntry ?: break
                    entries++
                    val name = entry.name.lowercase()
                    if (name.endsWith(".so") && (name.contains("vulkan") || name.contains("freedreno") || name.contains("adreno") || name.contains("turnip"))) libraries++
                    if (name.endsWith(".json") && (name.contains("meta") || name.contains("driver") || name.contains("manifest"))) metadata = true
                    zip.closeEntry()
                    if (entries >= 50000) break
                }
                when {
                    entries == 0 -> "ZIP vacío o ilegible."
                    libraries > 0 -> "ZIP válido: $libraries biblioteca(s) Vulkan/Adreno detectada(s). Aún falta conectarlo al cargador nx2ARM."
                    metadata -> "ZIP legible: contiene metadata de driver, pero no se confirmó una biblioteca Vulkan."
                    else -> "ZIP legible, pero no se reconoció una estructura de driver Vulkan."
                }
            }
        }
    } catch (e: Exception) {
        "No se pudo validar como ZIP: " + (e.message ?: "formato no compatible")
    }
}
private fun inspectFolder(context: android.content.Context, uri: Uri): String {
    val root = DocumentFile.fromTreeUri(context, uri)
        ?: return "No se pudo abrir la carpeta seleccionada. Vuelve a elegirla."
    var files = 0
    var gameFiles = 0
    val stack = ArrayDeque<Pair<DocumentFile, Int>>()
    stack.add(root to 0)
    while (stack.isNotEmpty() && files < 20000) {
        val (directory, depth) = stack.removeLast()
        if (depth > 12) continue
        val children = runCatching { directory.listFiles() }.getOrDefault(emptyArray())
        for (child in children) {
            if (child.isDirectory) stack.add(child to depth + 1)
            else if (child.isFile) {
                files++
                val name = child.name?.lowercase().orEmpty()
                if (name.endsWith(".nsp") || name.endsWith(".xci") ||
                    name.endsWith(".nsz") || name.endsWith(".xcz") ||
                    name.endsWith(".nca")) gameFiles++
            }
            if (files >= 20000) break
        }
    }
    val cap = if (files >= 20000) " (límite de 20 000 archivos)" else ""
    return if (gameFiles > 0)
        "Revisión automática: $files archivos encontrados; $gameFiles con extensiones de juego reconocidas$cap."
    else
        "Revisión automática: $files archivos encontrados; no se reconocieron extensiones de juego compatibles$cap."
}
