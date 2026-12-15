# Investigación de portabilidad del recopilador a Android

## Resultado de la inspección

El flujo oficial fijado en DroidPlay Core `f9c4792d9a86ba67381562739c069f40d037943f` no es un importador que pueda ejecutarse desde la pantalla Android actual.

El script `scripts/build_android_from_nsp.py` coordina tareas de construcción de escritorio:
- `nx_extract` para extraer NSP/XCI/NUP y resolver contenido/actualizaciones.
- `dm/tools/patch_nso.py` para reescribir los módulos para Android.
- `dm/android/tools/spv_build.py` para traducir shaders a SPIR-V.
- CMake + Android NDK para construir el host nativo del juego y empaquetar la aplicación.
- Copia final de los módulos, RomFS, shaders y metadatos a `files/games/<title-id>/`.

La propia documentación del script exige Python y paquetes nativos, .NET SDK 10, Android SDK/NDK, CMake, build-tools, ADB y JDK. El script invoca herramientas del host mediante subprocess y no es una API de biblioteca Android.

## Estado real de OU-Odyssey

- La pantalla vertical permite seleccionar archivos/carpetas usando SAF.
- La validación comprueba acceso y reconoce extensiones/estructuras.
- La importación del driver Vulkan guarda una biblioteca en almacenamiento privado y configura `DM_VK_DRIVER`.
- El workflow compila bibliotecas ARM64 del motor y el APK shell con datos sintéticos.
- No existe todavía un extractor NSP/XCI Android, ni la etapa NSO, ni el traductor SPIR-V integrado en la app.
- La selección y validación no crean un juego instalable. El APK shell no contiene el contenido de Odyssey.

## Diseño de implementación necesario

### Fase A — backend de preparación Android
1. Definir una interfaz de etapas con eventos estructurados: `inspect`, `extract`, `patch_modules`, `translate_shaders`, `assemble`, `verify`.
2. Ejecutar todo con SAF/ContentResolver y almacenamiento privado; no convertir URI SAF en rutas falsas.
3. Resolver primero la compatibilidad de `nx_extract`: evaluar si LibHac puede compilarse como biblioteca .NET para Android ARM64 con el runtime disponible. Si no, identificar/portar sus dependencias criptográficas y de contenedor a una biblioteca nativa.
4. Portar el procesamiento de NSO y SPIR-V a bibliotecas ARM64 invocables desde JNI. No intentar ejecutar los scripts Python de escritorio sin sus dependencias/ABI.
5. Limitar temporales, espacio disponible, tamaños y rutas de salida; soportar cancelación y reanudación segura.

### Fase B — integración con el motor
1. Generar exactamente el layout esperado por DroidPlay: `files/games/0100000000010000/`.
2. Verificar manifiesto, módulos parcheados, RomFS, shaders, icono, controles, `defaults.txt` y `game.json`.
3. Invocar el flujo de inicio del launcher/loader upstream, no lanzar un proceso arbitrario.
4. Ejecutar self-test sintético antes de habilitar el botón Jugar.

### Fase C — pruebas
- Pruebas unitarias con fixtures sintéticos no propietarios para el lector de contenedores, extracción y escritura.
- Pruebas de memoria/espacio y cancelación.
- Prueba local del usuario con su copia propia, sin cargar archivos del juego ni claves a CI.
- Registrar por separado: reconocimiento, preparación completa, self-test, detección por launcher y arranque real.

## Restricciones de seguridad y privacidad

El NSP/XCI/NUP, prod.keys, firmware, módulos extraídos, RomFS y shaders del usuario deben permanecer en el teléfono. GitHub Actions solo puede compilar código público y fixtures sintéticos. Nunca solicitar ni registrar el contenido de prod.keys.

## Criterio para declarar recopilación funcional

Solo se puede mostrar “Recopilación completada” si existen y pasan las comprobaciones de todos los artefactos requeridos por el perfil y el motor. Copiar el contenedor original, validar su extensión o mostrar progreso no cumple ese criterio.
