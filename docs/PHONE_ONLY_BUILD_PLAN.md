# Plan de compilación desde Android — OU-Odyssey

## Objetivo
Administrar y avanzar OU-Odyssey desde el teléfono, sin exigir una PC. GitHub Actions puede compilar código público, pero nunca debe recibir el dump del juego, prod.keys, firmware ni archivos propietarios.

## Descubrimiento técnico
La revisión fijada de DroidPlay Core sí incluye un backend Android ARM64 en `dm/android/CMakeLists.txt`. Este backend genera, entre otros, el host nativo específico del perfil (`libdmhost_0100000000010000.so`), el loader y las bibliotecas de soporte Vulkan/Adreno. Por eso añadimos un workflow de GitHub Actions que intenta compilar esos componentes usando Android NDK y el perfil público de Odyssey.

## Qué hace el nuevo workflow
- Descarga exactamente el commit fijado de DroidPlay Core.
- Copia solo el perfil público de Odyssey a un directorio temporal del runner.
- Configura CMake para `arm64-v8a` y Android API 29.
- Compila el host nativo, loader y bibliotecas de soporte.
- Publica las bibliotecas como artifact de Actions, si todas las etapas terminan correctamente.

Ese artifact no es un APK ni contiene el juego. Es un componente real del motor Android que podremos integrar en el empaquetador final.

## Lo que todavía falta para un APK jugable
El empaquetador upstream `scripts/build_android_from_nsp.py` prepara el juego en un equipo de escritorio x86_64: extrae los módulos, los reescribe para Android, traduce shaders a SPIR-V y genera los archivos de juego que el host necesita. El workflow nuevo no realiza esos pasos ni recibe archivos del usuario.

1. Verificar y corregir la compilación ARM64 de CI.
2. Crear el proyecto/launcher Android de OU-Odyssey y su importación local mediante SAF.
3. Portar o sustituir extracción, parcheo de módulos y traducción de shaders para Android ARM64.
4. Integrar las bibliotecas nativas compiladas con los datos de juego preparados localmente.
5. Añadir progreso real por etapa, cancelación, diagnóstico y limpieza de temporales.
6. Probar instalación y ejecución en el POCO F7 Ultra; separar claramente compilación, instalación y compatibilidad real.

## Protección de los archivos del usuario
El dump, prod.keys, firmware y los datos extraídos deben permanecer en el almacenamiento local del dispositivo. Nunca se deben subir a GitHub, Actions, issues, logs ni chat.

## Estado que no se debe confundir
- Perfil y scripts validados: sí.
- Workflow de compilación del motor Android ARM64: añadido; resultado pendiente de CI.
- Bibliotecas nativas compiladas: solo cuando el workflow termine en verde y publique el artifact.
- APK de OU-Odyssey: todavía no verificado.
- Juego arrancando en el POCO F7 Ultra: todavía no probado.
