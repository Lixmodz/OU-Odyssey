# OU-Odyssey

Aplicación Android dedicada a **Super Mario Odyssey**, con integración del motor **nx2ARM** siguiendo la arquitectura de ComT-Deluxe.

## Estado actual

- Motor fijado a `zFitness/nx2arm` en la revisión `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Perfil de Odyssey: Title ID `0100000000010000`, package de perfil `org.nx2a.supermarioodyssey`.
- La app empaqueta las fuentes Android upstream y un payload ARM64 completo en el workflow integral.
- La `MainActivity` real de nx2ARM se conserva como launcher; el workflow valida el manifiesto generado antes de compilar.
- La última APK integral confirmada es anterior a la corrección del launcher. La nueva compilación todavía debe confirmarse.
- No se ha verificado instalación, primer arranque ni una partida real en el POCO F7 Ultra. Una compilación exitosa no demuestra compatibilidad jugable.

## Compilación y pruebas

El workflow `.github/workflows/android-full-apk.yml` construye la APK completa en GitHub Actions y ejecuta validaciones del perfil, del manifiesto y del paquete final. Revisa `docs/INTEGRATION_STATUS.md` para los commits y estados de CI.

## Privacidad

Los archivos personales del juego y cualquier dato privado permanecen en el dispositivo. CI no recibe copias del juego, claves ni firmware. La aplicación no implementa descifrado ni evasión de protecciones de NSP/XCI.
