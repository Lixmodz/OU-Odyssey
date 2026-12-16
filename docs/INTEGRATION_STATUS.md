# Estado de integración — OU-Odyssey

## Motor objetivo
- Motor: **nx2ARM**, upstream `zFitness/nx2arm`.
- Revisión fijada: `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Arquitectura de referencia: ComT-Deluxe adaptado a nx2ARM.
- Title ID de Super Mario Odyssey: `0100000000010000`.

## Integración de recopilación
- La APK incluye el código Android original de nx2ARM bajo el mismo paquete.
- La pantalla principal mantiene la interfaz propia de OU-Odyssey.
- El botón **PREPARAR JUEGO** abre `com.nx.android.MainActivity` con `EXTRA_TAB=1`, que selecciona la pestaña BUILDS original.
- Se eliminó del recorrido del botón la sustitución anterior que copiaba una carpeta, validaba un paquete portable y registraba ese paquete como si fuera la recopilación.
- El motor original nx2ARM es el responsable del flujo BUILDS; OU-Odyssey no implementa un motor de recopilación alternativo.

## Estado de verificación
- **Código conectado:** confirmado por revisión de la llamada a la actividad original y su constante `EXTRA_TAB`.
- **Compilación de esta modificación:** pendiente de CI.
- **Recopilación real y arranque en dispositivo:** pendientes de prueba en el POCO F7 Ultra. No se declaran completados hasta probarlos.

## Perfil del juego
- Perfil local: `profiles/0100000000010000`.
- Title ID: `0100000000010000`.
