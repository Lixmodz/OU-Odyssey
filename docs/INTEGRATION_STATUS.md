# Estado de integración — OU-Odyssey

## Motor objetivo

- Motor: **nx2ARM**, upstream `zFitness/nx2arm`.
- Revisión fijada: `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Arquitectura de referencia: ComT-Deluxe adaptado a nx2ARM.
- No se usa Peanuts Native ni DroidPlay.
- Title ID de Super Mario Odyssey: `0100000000010000`.

## Etapa 1 — Motor Android y APK completo

**Estado: corrección del launcher validada en el staging; APK integral en reconstrucción**

- El módulo Gradle usa las fuentes Android y recursos Android de nx2ARM.
- El manifiesto conserva como entrada real la `MainActivity` upstream y su filtro MAIN/LAUNCHER. Se eliminó una referencia a una `SetupActivity` sintética que no existe en el árbol Android upstream.
- El script de staging conserva la `MainActivity` real y comprueba MAIN/LAUNCHER. Un segundo validador (`scripts/validate_ou_odyssey_manifest.py`) comprueba después del staging que haya exactamente una actividad MAIN/LAUNCHER exportada y que exista su fuente Kotlin/Java.
- Se corrigieron cinco secuencias `\\n` literales que habían quedado dentro del YAML del workflow; ahora las rutas y el paso de validación son líneas YAML reales.
- El workflow integral construyó el payload, toolchain ARM64, herramientas auxiliares .NET y biblioteca JNI AdrenoTools en una ejecución anterior.
- Run completo exitoso anterior: `49665210989`, commit `10c229a573c099a7ea60f5ff374f556e360e4cf6`. Esta APK se generó antes de la corrección del launcher; no contiene la corrección más reciente.
- Artefacto publicado: `ou-odyssey-full-nx2arm-apk`.

## Etapa 2 — Entorno Android y dependencias

**Estado: empaquetado validado en CI anterior; reinstalación y primer arranque pendientes**

- El APK contiene `assets/payload.pkg`, `assets/payload-stamp` y `assets/manifest.json`.
- Incluye la JNI `libadrenotools.so` para `arm64-v8a`.
- La app conserva el contrato upstream: API mínima 28, almacenamiento privado ejecutable para las herramientas Linux y permisos de almacenamiento/red/servicio en primer plano.
- nx2ARM prepara el entorno en el primer uso y valida el espacio antes de extraerlo.
- Se añadió `scripts/validate_ou_odyssey_apk.py` y se conectó al workflow para comprobar el APK real después de Gradle y antes de subirlo.
- La validación de perfil de Odyssey y la validación de empaquetado se ejecutan en el workflow integral.
- Nueva ejecución integral `49670468858` (workflow `OU-Odyssey full Android APK`, run 15): validación de perfil, staging y validador del manifiesto pasaron; el payload ARM64 se está ensamblando. Aún no hay APK nueva publicada.
- La etapa base Android `49670523186` terminó con éxito; la compilación del módulo en `49670523098` sigue en curso.

## Flujo local de biblioteca/importación

La revisión fijada de nx2ARM ya incluye `LibraryFileScanner`, `LibraryOperationCoordinator` y el registro de paquetes portables. La importación upstream valida una carpeta de port terminado con `nx2a-data.json` y sus archivos de juego `RomFS/`; no equivale a importar directamente un NSP/XCI cifrado ni a descifrar base/update en el teléfono. Los archivos del usuario se mantienen localmente y la app puede registrar/olvidar una carpeta importada sin borrar su contenido.

La interfaz upstream sí expone el flujo: el botón `+` abre una explicación y después un selector de directorio (`PickerMode.DIR`); `AppRoot` llama a `LibraryState.importPack` en IO y muestra el resultado. `PortablePack.validate` rechaza carpetas sin manifiesto, con Title ID inválido o sin `RomFS/`. La prueba upstream `PortablePackTest` cubre estos casos. Falta comprobarlo en la APK instalada. No se añadirá una ruta que extraiga o descifre contenido protegido.

## Launcher simplificado OU-Odyssey

Se añadió una capa ligera durante el staging de nx2ARM (`scripts/apply_ou_odyssey_quick_launcher.py`), insertada en la pantalla de biblioteca del `AppRoot.kt` upstream. No sustituye `MainActivity`, `LibraryState`, navegación, servicios ni motor. Los accesos rápidos llaman a los callbacks existentes: carpeta portable (`LibraryState.importPack`), selección de archivo Prod Keys (`actions.onSetKeys`), importación del ZIP de firmware (`actions.onImportFirmware`) y pantalla de drivers (`DriverRoute`). Se añadió `RECOPILAR JUEGO`, que abre la pestaña `BUILDS` real de nx2ARM: allí se selecciona el archivo base y el motor toma también las actualizaciones y DLC que estén junto a él, ejecuta el pipeline local y genera el paquete de datos para la biblioteca. El botón `JUGAR` solo aparece cuando el elemento seleccionado tiene un paquete registrado y un Title ID; invoca `actions.onRunByTitleId` y queda deshabilitado mientras el motor está ocupado. El estado de preparación utiliza el progreso real de `PortState`. La compilación Android y la prueba en dispositivo siguen pendientes para esta revisión.

## Perfil del juego

- Perfil local: `profiles/0100000000010000`.
- Perfil Android upstream: `org.nx2a.supermarioodyssey`, orientación horizontal.
- El upstream documenta pruebas en Lenovo Legion Y700 con Snapdragon 8 Elite / Adreno 830 / Android 16. Eso es evidencia del upstream, no una prueba de OU-Odyssey en el POCO F7 Ultra.

## Etapa siguiente

1. Esperar a que termine `49670468858` y comprobar la APK integral y su artefacto.
2. Instalar la APK recién compilada y comprobar primer arranque, extracción del entorno, permisos y espacio libre.
3. Revisar diagnósticos de Vulkan/Adreno.
4. Completar el flujo local de preparación/importación y validar sus entradas sin cargar contenido privado a CI.
5. Habilitar el lanzamiento solo cuando exista un paquete de salida válido y probar una partida real.

## Privacidad y límites

Los archivos del juego y otros datos privados permanecen en el dispositivo del usuario. CI solo construye el motor y el entorno público; no recibe copias del juego, claves ni firmware. No se implementa descifrado ni evasión de protecciones de NSP/XCI.
