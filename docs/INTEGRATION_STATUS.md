# Estado de integración — OU-Odyssey

## Motor objetivo
- Motor: **nx2ARM**, upstream `zFitness/nx2arm`.
- Revisión fijada: `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Arquitectura de referencia: ComT-Deluxe adaptado a nx2ARM.
- No se usa Peanuts Native ni DroidPlay.
- Title ID de Super Mario Odyssey: `0100000000010000`.

## Etapa 1 — APK integral
<badge>COMPLETADA EN CI</badge>

- Ejecución integral: [GitHub Actions 49677583974](https://github.com/Lixmodz/OU-Odyssey/actions/runs/49677583974).
- Commit construido: `b16226abacae1db17a361ce55f40a8d2fad7afda`.
- Resultado: `full-apk` terminó con `success`; pasaron staging, compilación Gradle, ensamblado del payload y validación del APK.
- Artefacto: `ou-odyssey-full-nx2arm-apk` (276,833,753 bytes).
- SHA-256: `aee2baa56cb52f465a4f2bebe5363e37f2c29fb6da7a7722a4f74aa43f0afc14`.
- [Descargar artefacto desde GitHub Actions](https://api.github.com/repos/Lixmodz/OU-Odyssey/actions/artifacts/16943673339/zip). Caduca el 29 de diciembre de 2026.

Esto confirma que se construyó el APK y se empaquetó el runtime. No demuestra todavía que el entorno se extraiga correctamente en el teléfono ni que el juego arranque.

## Etapa 2 — Verificación de instalación y entorno
<badge color="warning">PENDIENTE EN DISPOSITIVO</badge>

1. Instalar el artefacto de la ejecución indicada.
2. Abrir la app y comprobar extracción del payload, permisos y espacio disponible.
3. Revisar la detección Vulkan/Adreno y la selección del driver.
4. Guardar el registro de diagnóstico si aparece un fallo.

## Etapa 3 — Preparación y ejecución del juego
<badge color="warning">PENDIENTE DE PRUEBA REAL</badge>

- El acceso `RECOPILAR JUEGO` abre la pantalla BUILDS real de nx2ARM.
- En la revisión fijada, `BuildsViewModel.setTarget(file)` recibe un único archivo. Por tanto, no está implementado ni verificado un selector de carpeta que descubra y asocie automáticamente base, actualización y DLC.
- OU-Odyssey ahora copia y verifica la carpeta seleccionada, valida `nx2a-data.json`, exige el Title ID `0100000000010000` y la estructura `RomFS/` mediante las rutinas de nx2ARM; después registra el paquete con `LibraryState.importPack`.
- La selección de recursos (driver/keys/firmware) ya no bloquea la importación de un paquete portable, porque no son necesarios para importar un paquete que ya fue generado.
- Una carpeta de archivos fuente NSP/XCI no se considera un paquete portable ni se anuncia como recopilada. El flujo de recopilación de contenido fuente no se ha implementado en esta revisión.
- El botón `JUGAR` solo se habilita cuando `PortablePack.validate` confirma la carpeta registrada, el manifiesto y `RomFS/`; el lanzamiento sigue pasando por el callback oficial de nx2ARM `GameShortcuts.ACTION` / `EXTRA_TITLE_ID`. Falta probar ese recorrido en el POCO F7 Ultra.
- El progreso visible usa el estado real `PortState`; no es una simulación.

## Criterio para dar la etapa por terminada
La etapa se considera completada solo cuando la app instalada registra correctamente el paquete preparado, inicia nx2ARM desde `JUGAR` y se confirma el arranque del juego en el dispositivo. La compilación de CI, por sí sola, no cuenta como prueba de ejecución.

## Perfil del juego
- Perfil local: `profiles/0100000000010000`.
- Perfil Android upstream: `org.nx2a.supermarioodyssey`.
- El upstream documenta pruebas en Lenovo Legion Y700 con Snapdragon 8 Elite / Adreno 830 / Android 16. Eso no sustituye una prueba de OU-Odyssey en el POCO F7 Ultra.

## Privacidad y límites
Los archivos personales del juego permanecen en el dispositivo. CI solo construye el motor y el entorno público; no recibe juegos, claves ni firmware. El proyecto no añadirá funciones para descifrar o evadir protecciones de archivos NSP/XCI.
