# Compilación real: requisitos y bloqueo actual

## Comprobaciones previas

El empaquetador DroidPlay Core 0.8.14 requiere dependencias Python, .NET SDK y herramientas Android. En el entorno anterior faltaban Capstone, ZBic, PySide6, backports.zstd, .NET SDK 10, Android SDK y ADB.

## Por qué no se puede producir una APK aquí

La APK necesita archivos locales de una copia propia del juego y una ruta local a `prod.keys`. Esos archivos no deben subirse al repositorio, al workflow de CI ni al ZIP compartido.

El flujo documentado de compilación utiliza un anfitrión x86_64. El teléfono Android ARM64 es el dispositivo de destino y prueba, no se debe asumir que compila nativamente el proyecto.

## Pasos de compilación local

1. Obtén el árbol fuente DroidPlay Core 0.8.14 desde el archivo original suministrado y colócalo en `vendor/droidplay-core/`.
2. Ejecuta `python3 vendor/droidplay-core/scripts/build_android_from_nsp.py --check` y resuelve las dependencias reportadas.
3. Conserva localmente la carpeta del dump de tu propia copia del juego y `prod.keys`.
4. Ejecuta:

   ```bash
   ./scripts/build_odyssey_android.sh "/ruta/local/a/tu-dump" "/ruta/local/a/prod.keys"
   ```

5. Inspecciona la APK y el log resultantes antes de instalar.

No compartas el dump ni las claves. El script no debe añadirlos al repositorio.

## Pruebas pendientes

Instalación, primer arranque, partida nueva, controles, Cappy, Cap Kingdom, audio y guardar/reanudar.
