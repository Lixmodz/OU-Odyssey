# Estado de integración — OU-Odyssey

## Motor objetivo
- Motor: **nx2ARM**, upstream `zFitness/nx2arm`.
- Revisión fijada: `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- Arquitectura de referencia: ComT-Deluxe adaptado a nx2ARM.
- Title ID de Super Mario Odyssey: `0100000000010000`.

## Estado real del flujo
- La APK de integración compila el código Android original de nx2ARM bajo el mismo paquete.
- La pantalla principal conserva la interfaz propia de OU-Odyssey.
- **PREPARAR JUEGO** abre `com.nx.android.MainActivity` con `EXTRA_TAB=1`, que lleva a la pestaña BUILDS.
- Esa navegación no demuestra que el botón haya pasado la carpeta elegida, los recursos o una solicitud de preparación al motor.
- La preparación automática desde el mismo botón, el seguimiento de estado/notificaciones y el retorno a OU-Odyssey aún no están conectados ni verificados.
- No se usa un copiador de archivos ni un importador portable como sustituto del motor original.

## Verificación
- **Validación de integración:** correcta en el workflow de integración.
- **Compilación Android sin runtime payload:** correcta; genera una APK de integración, no un paquete completo listo para preparar/ejecutar el juego.
- **Preparación real y arranque en dispositivo:** no verificados.
- El éxito de CI solo acredita compilación y validaciones estáticas; no acredita la recopilación desde el botón.

## Siguiente trabajo permitido
- Mantener la UI propia y corregir la navegación/estado para que no anuncie funciones aún no conectadas.
- Se puede trabajar en permisos, selección de carpetas, manejo de errores y notificaciones genéricas de tareas no relacionadas con descifrado o extracción de dumps protegidos.
- No se implementará ni automatizará descifrado/extracción de contenido protegido.
