# OU-Odyssey

Aplicación Android dedicada a **Super Mario Odyssey**, con integración del motor **nx2ARM** siguiendo la arquitectura de ComT-Deluxe.

## Estado actual

- Motor fijado a `zFitness/nx2arm` en `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Perfil de Odyssey: Title ID `0100000000010000`.
- **APK integral compilado y validado en CI**: [ejecución 49677583974](https://github.com/Lixmodz/OU-Odyssey/actions/runs/49677583974).
- Artefacto `ou-odyssey-full-nx2arm-apk`; SHA-256 `aee2baa56cb52f465a4f2bebe5363e37f2c29fb6da7a7722a4f74aa43f0afc14`.
- El launcher conserva la `MainActivity` real de nx2ARM y sus callbacks de biblioteca y ejecución.
- El launcher importa una carpeta portable ya exportada por nx2ARM: verifica `nx2a-data.json`, Title ID de Odyssey y `RomFS/`, la registra en la biblioteca y habilita JUGAR solo tras validarla.
- **Pendiente:** instalación de esta revisión, prueba de importación y primer arranque real en el teléfono.
- La importación portable no recopila archivos NSP/XCI sin preparar: la compilación de contenido fuente sigue siendo un flujo separado de nx2ARM y no se simula con una copia.

## Compilación y pruebas

El workflow `.github/workflows/android-full-apk.yml` construye la APK integral y valida el perfil, el manifiesto y el paquete final. Consulta `docs/INTEGRATION_STATUS.md` para el estado de las siguientes etapas.

## Privacidad

Los archivos personales del juego permanecen en el dispositivo. CI no recibe copias del juego, claves ni firmware. El proyecto no implementa descifrado ni evasión de protecciones de NSP/XCI.
