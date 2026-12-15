# Estado de integración — OU-Odyssey

## Motor objetivo

- Motor: **nx2ARM**, upstream `zFitness/nx2arm`.
- Revisión fijada: `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Arquitectura de referencia: ComT-Deluxe adaptado a nx2ARM.
- **No se usa DroidPlay Core ni Peanuts Native.** El workflow Android antiguo que descargaba DroidPlay fue reemplazado por uno que clona y compila la revisión fijada de nx2ARM.

## Perfil de Super Mario Odyssey

- Title ID: `0100000000010000`.
- Perfil upstream: `nxnative/dm/games/0100000000010000`.
- Estado declarado por upstream: `playable`.
- Perfil Android upstream: `org.nx2a.supermarioodyssey`, ejecución horizontal.
- Las pruebas upstream documentadas en otro dispositivo no demuestran compatibilidad de OU-Odyssey ni gameplay en el POCO F7 Ultra.

## Qué está integrado y verificado en OU-Odyssey

- El módulo Gradle `:app` usa el proyecto Android nx2ARM como base de compilación.
- El script `scripts/stage_nx2arm_android_app.sh` copia el árbol Java/Kotlin y recursos Android upstream y genera el manifiesto adaptado.
- La actividad de inicio OU se mantiene vertical y abre la actividad principal nx2ARM. La actividad de juego conserva la orientación horizontal definida por upstream.
- El perfil local de Odyssey conserva el Title ID `0100000000010000`.
- La compilación CI del 15-12-2026 terminó correctamente: validación de la revisión, staging, resolución Gradle y `:app:assembleDebug -PnoPayload`.
- El artefacto `ou-odyssey-debug-apk` fue publicado en el run `49651779215`.

## Qué falta antes de llamarlo jugable

La compilación anterior se hizo con `-PnoPayload`. Por tanto, **no incluye el entorno completo que necesita nx2ARM**. La integración de fuentes Android sí compila, pero todavía no se ha demostrado el arranque del porter ni la preparación y ejecución de Odyssey.

Faltan las piezas de empaquetado que upstream genera mediante `packaging/android-apk/build_apk.sh` y `build_assets.py`, entre ellas:

- Payload de entorno ARM64/rootfs y herramientas del porter.
- Toolchain ARM64 y herramientas auxiliares compiladas para Android.
- Runtime .NET y utilidades nativas que requiere el flujo upstream.
- Biblioteca JNI del cargador Vulkan/AdrenoTools y assets asociados.
- Perfiles y manifiestos de recursos en el formato que espera el runtime.

El workflow `.github/workflows/android-engine.yml` ahora valida y compila nx2ARM; no descarga ni integra DroidPlay. El APK que genera sigue siendo de integración sin payload.

## Próxima etapa técnica

1. Adaptar el empaquetado upstream para que produzca los assets y JNI que espera el módulo OU.
2. Integrar esos resultados en el APK sin subir archivos privados del juego.
3. Añadir validación explícita de entorno, perfil y resultado de preparación.
4. Conectar el botón de ejecución únicamente cuando exista un paquete de salida válido.
5. Verificar instalación, preparación y lanzamiento real en dispositivo. Una compilación verde no cuenta como prueba de gameplay.

## Orientación y privacidad

La interfaz de biblioteca/recopilación debe permanecer vertical; la ejecución del juego debe poder pasar a horizontal. Los archivos personales del juego y los datos privados permanecen en el dispositivo. Esta integración no implementa descifrado ni evasión de protección de NSP/XCI.
