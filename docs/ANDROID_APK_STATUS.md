# Estado del APK Android — OU-Odyssey

## Motor y APK completo

- Motor integrado: **nx2ARM**, upstream `zFitness/nx2arm`.
- Revisión fijada: `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Paquete Android: `com.lixmodz.ouodyssey`.
- ABI nativa: `arm64-v8a`.
- API mínima: 28; target SDK: 28, requisito deliberado del runtime nx2ARM para ejecutar sus herramientas Linux dentro del espacio privado de la app.
- El workflow `android-full-apk.yml` completó la compilación integral el 15-12-2026. El artefacto `ou-odyssey-full-nx2arm-apk` se publicó en el run `49662721732` (276,831,101 bytes como archivo de artefacto).

## Entorno y dependencias incluidas

El APK completo empaqueta:
- `payload.pkg`, el entorno ARM64 comprimido (rootfs y árbol de herramientas).
- `payload-stamp` y `manifest.json`, usados por la app para identificar y preparar el entorno.
- Toolchain ARM64 y utilidades del porter, incluyendo las herramientas auxiliares .NET.
- Biblioteca JNI `libadrenotools.so` para la ruta Vulkan/AdrenoTools.
- Fuentes y recursos Android nx2ARM, con la pantalla inicial OU vertical y el motor/juego en orientación horizontal.

En el primer uso, nx2ARM prepara el entorno dentro del almacenamiento privado de la app y comprueba el espacio necesario antes de extraerlo. La biblioteca y las tareas de preparación usan los permisos Android definidos por el upstream, incluidos acceso a archivos, red y servicio en primer plano.

## Validación añadida en Etapa 2

El script `scripts/validate_ou_odyssey_apk.py` verifica después de compilar:
- Presencia y tamaño del payload, sello y manifiesto.
- Tamaño desempaquetado declarado por el manifiesto.
- JNI y ABI arm64-v8a.
- applicationId, etiqueta, API mínima y permisos esenciales.

El workflow ejecuta esa validación antes de publicar el artefacto. Un resultado verde confirma el contrato de empaquetado; no sustituye la instalación ni la prueba en el teléfono.

## Lo que todavía no se ha demostrado

- Instalación y primer desempaquetado en el POCO F7 Ultra.
- Concesión real de permisos y espacio disponible suficiente en el dispositivo.
- Detección y funcionamiento Vulkan en el teléfono.
- Preparación local del contenido del juego y arranque de una partida.

No se han incluido archivos privados del juego, claves ni firmware en CI. No se afirma que el juego ya sea jugable hasta superar las pruebas en dispositivo.
