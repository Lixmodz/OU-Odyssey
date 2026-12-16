# OU-Odyssey

Aplicación Android dedicada a **Super Mario Odyssey**, con integración del motor **nx2ARM** siguiendo la arquitectura de ComT-Deluxe.

## Estado actual
- Motor fijado a `zFitness/nx2arm` en `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Perfil de Odyssey: Title ID `0100000000010000`.
- La APK compila el código Android original de nx2ARM en el mismo paquete.
- La interfaz propia de OU-Odyssey se conserva como pantalla principal.
- **PREPARAR JUEGO** abre la pantalla **BUILDS** original de nx2ARM; la recopilación se ejecuta desde el motor original, no mediante un copiador de archivos ni importando un paquete portable.
- Al terminar, se vuelve a OU-Odyssey para continuar con la experiencia dedicada.
- La compilación de CI no sustituye la prueba real de recopilación y arranque en el teléfono.

## Compilación y pruebas
El workflow `.github/workflows/android-full-apk.yml` construye la APK integral. Consulta `docs/INTEGRATION_STATUS.md` para conocer el estado verificado.

## Privacidad
Los archivos personales del juego permanecen en el dispositivo. CI no recibe copias del juego, claves ni firmware.
