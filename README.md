# OU-Odyssey

Aplicación Android dedicada a **Super Mario Odyssey**, con integración del motor **nx2ARM** siguiendo la arquitectura de ComT-Deluxe.

## Estado actual
- Motor fijado a `zFitness/nx2arm` en `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Perfil de Odyssey: Title ID `0100000000010000`.
- La APK compila el código Android original de nx2ARM en el mismo paquete.
- La interfaz propia de OU-Odyssey se conserva como pantalla principal.
- **PREPARAR JUEGO** actualmente solo abre la pestaña **BUILDS** de nx2ARM. Todavía no transfiere la carpeta y los recursos seleccionados ni dispara automáticamente la preparación desde ese mismo botón.
- La conexión directa del botón con el flujo de preparación original, el seguimiento de progreso/notificaciones y el retorno a OU-Odyssey siguen pendientes; no se presentan como funciones terminadas.
- La compilación de CI no sustituye la prueba real de recopilación y arranque en el teléfono.

## Compilación y pruebas
El workflow `.github/workflows/android-full-apk.yml` construye la APK integral. Consulta `docs/INTEGRATION_STATUS.md` para conocer el estado verificado.

## Privacidad
Los archivos personales del juego permanecen en el dispositivo. CI no recibe copias del juego, claves ni firmware.
