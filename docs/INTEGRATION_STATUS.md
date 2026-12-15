# Estado de integración — OU-Odyssey

## Motor objetivo

- Motor: **nx2ARM**, upstream `zFitness/nx2arm`.
- Revisión fijada: `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Arquitectura de referencia: ComT-Deluxe adaptado a nx2ARM.
- No se usa Peanuts Native ni DroidPlay.
- Title ID de Super Mario Odyssey: `0100000000010000`.

## Etapa 1 — Motor Android y APK completo

<badge>Completada en CI</badge>

- El módulo Gradle usa las fuentes Android y recursos de nx2ARM.
- `scripts/stage_nx2arm_android_app.sh` genera el manifiesto OU y mantiene la pantalla inicial vertical; el motor conserva su orientación horizontal.
- El workflow integral construyó el payload, toolchain ARM64, herramientas auxiliares .NET y biblioteca JNI AdrenoTools.
- Run completo exitoso: `49662721732`, commit `61d92e00d1328aea2a2587a98b782566fd73e686`.
- Artefacto publicado: `ou-odyssey-full-nx2arm-apk`.

## Etapa 2 — Entorno Android y dependencias

<badge color="success">Implementación de validación añadida</badge>

- El APK contiene `assets/payload.pkg`, `assets/payload-stamp` y `assets/manifest.json`.
- Incluye la JNI `libadrenotools.so` para `arm64-v8a`.
- La app conserva el contrato upstream: API mínima 28, almacenamiento privado ejecutable para las herramientas Linux y permisos de almacenamiento/red/servicio en primer plano.
- nx2ARM prepara el entorno en el primer uso y valida el espacio antes de extraerlo.
- Se añadió `scripts/validate_ou_odyssey_apk.py` y se conectó al workflow para comprobar el APK real después de Gradle y antes de subirlo.
- La nueva validación de CI está pendiente de ejecutarse tras este cambio.

## Perfil del juego

- Perfil local: `profiles/0100000000010000`.
- Perfil Android upstream: `org.nx2a.supermarioodyssey`, orientación horizontal.
- El upstream documenta pruebas en Lenovo Legion Y700 con Snapdragon 8 Elite / Adreno 830 / Android 16. Eso es evidencia del upstream, no una prueba de OU-Odyssey en el POCO F7 Ultra.

## Etapa siguiente

1. Verificar que el workflow nuevo pase la validación del APK final.
2. Instalar el APK en el teléfono y comprobar el primer arranque, extracción del entorno, permisos y espacio libre.
3. Revisar los diagnósticos de Vulkan/Adreno y corregir cualquier fallo real.
4. Continuar con el flujo local de preparación/importación del juego y verificarlo sin cargar contenido privado a CI.
5. Habilitar el lanzamiento solo cuando exista un paquete de salida válido y probar una partida real.

## Privacidad y límites

Los archivos del juego y otros datos privados permanecen en el dispositivo del usuario. CI solo construye el motor y el entorno público; no recibe copias del juego, claves ni firmware. No se implementa descifrado ni evasión de protecciones de NSP/XCI.
