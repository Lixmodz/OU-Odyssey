# Estado de APK Android — OU-Odyssey

## Motor nativo verificado

El workflow `android-engine.yml` compila el motor Android ARM64 del upstream DroidPlay Core fijado en:
- Repositorio: `enjoyerofslop/droidplay-core`
- Commit: `f9c4792d9a86ba67381562739c069f40d037943f`
- Title ID del perfil: `0100000000010000`

El artefacto `ou-odyssey-android-arm64-engine` se descargó y se inspeccionó. Contiene cinco bibliotecas ELF64 AArch64 para Android API 29: el host de Odyssey, el loader, libadrenotools y sus dos hooks.

## APK shell

El workflow `android-launcher-shell.yml` intenta empaquetar las bibliotecas con el empaquetador oficial `dm/android/tools/build_apk.py`, las clases Java y el módulo sintético de autoprueba de DroidPlay Core.

Si termina correctamente, `OU-Odyssey-Launcher-Shell.apk` será una APK instalable de prueba del launcher/runtime. **No contiene los datos del juego, módulos reescritos ni shaders de Super Mario Odyssey**, así que no debe presentarse como una versión jugable del juego. Sirve para validar instalación, apertura del launcher y autoprueba del runtime.

## Lo que todavía falta para jugar

El empaquetador oficial `scripts/build_android_from_nsp.py` necesita preparar localmente los archivos del juego: extraer la versión elegida, reescribir los módulos para Android, traducir shaders a SPIR-V y organizar RomFS/DLC. El workflow público no recibe ni almacena copias del juego, claves, firmware o archivos privados.

La siguiente fase es una ruta de preparación local en Android y una forma segura de importar el resultado al launcher. No se debe afirmar compatibilidad jugable hasta probar el arranque y una partida en un dispositivo real.
