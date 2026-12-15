# OU-Odyssey

Aplicación Android dedicada a **Super Mario Odyssey**, con objetivo de integración del motor **nx2ARM** siguiendo la arquitectura de ComT-Deluxe.

## Estado actual

- Perfil de Odyssey alineado con la revisión upstream de nx2ARM `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- El perfil upstream identifica el título `0100000000010000` y declara estado `playable`; esto describe el perfil upstream, no una prueba de esta aplicación.
- El importador Android de este repositorio sigue siendo provisional.
- El motor Android nx2ARM, su entorno de ejecución, el flujo de preparación y el lanzamiento todavía no están integrados en OU-Odyssey.
- El workflow actual valida el perfil; **no compila una APK nx2ARM ni demuestra que el juego arranque**.

## Objetivo de integración

Usar la aplicación Android de ComT-Deluxe como base real del flujo nx2ARM: preparar el entorno en el dispositivo, importar y validar los recursos admitidos, ejecutar el servicio de portabilidad y abrir el título mediante el launcher nx2ARM. La adaptación debe usar el Title ID de Odyssey, su perfil y sus metadatos, sin conservar validaciones específicas de Mario Kart.

## Datos del título

- Juego: Super Mario Odyssey
- Title ID: `0100000000010000`
- Arquitectura Android: ARM64
- Renderizado: Vulkan
- Orientación del juego: horizontal

## Compilación y pruebas

Todavía no hay un workflow de APK completa configurado para OU-Odyssey. La siguiente fase consiste en integrar la aplicación y el runtime reales de ComT/nx2ARM, adaptar las referencias específicas de Mario Kart y después ejecutar una compilación reproducible en GitHub Actions.

Los resultados de Actions deberán distinguirse entre validación de perfil, compilación de APK, instalación, autodiagnóstico del motor y prueba real de Odyssey en el dispositivo. Una compilación exitosa por sí sola no demuestra compatibilidad de juego.

## Privacidad

Los archivos personales del juego y cualquier dato privado deben permanecer en el dispositivo. No se deben subir juegos, claves, firmware ni datos propietarios a GitHub, CI o al chat. Esta integración no implementa descifrado ni evasión de protecciones de NSP/XCI.
