# Estado de integración — OU-Odyssey

## Motor objetivo

- Motor: **nx2ARM**, upstream `zFitness/nx2arm`.
- Revisión de referencia: `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- La referencia correcta para la adaptación es la arquitectura de ComT-Deluxe con nx2ARM.
- DroidPlay Core y Peanuts Native no forman parte del motor objetivo.

## Perfil de Super Mario Odyssey

- Title ID: `0100000000010000`.
- Perfil upstream disponible: `nxnative/dm/games/0100000000010000`.
- Estado upstream: `playable`.
- Perfil Android upstream: paquete `org.nx2a.supermarioodyssey`, orientación horizontal.
- La documentación upstream registra pruebas en Lenovo Legion Y700 con Snapdragon 8 Elite, Adreno 830 y Android 16.
- Estos resultados pertenecen al upstream nx2ARM. No demuestran que OU-Odyssey integre el runtime ni que se haya probado en el POCO F7 Ultra.

## Arquitectura real de ComT-Deluxe verificada

La integración no consiste en copiar unas pocas clases Kotlin. ComT usa el proyecto Gradle Android de nx2ARM como raíz y apunta el módulo `:app` a su propia aplicación. El código de nx2ARM se compila dentro de una sola APK.

Componentes y requisitos observados en la revisión fijada:

- `NxApp` y el grafo Hilt de nx2ARM.
- `MainActivity`, `PortService`, `PortRunner` y `PortState`.
- `EnvironmentSetup` y `GuestProcessLauncher` para preparar y ejecutar el entorno invitado.
- `DriverRepository` y `FirmwareRepository` para administrar los recursos correspondientes.
- Manifiesto upstream con servicios, actividad de juego, permisos y proveedores requeridos.
- Payload Android generado por `packaging/android-apk/build_assets.py`, rootfs ARM64, toolchain, herramientas .NET/nx_extract y biblioteca nativa AdrenoTools.
- El flujo de compilación de ComT prepara el payload y copia fuentes, recursos y JNI antes de ejecutar Gradle.

La actividad principal upstream está configurada en horizontal. Para OU-Odyssey se debe mantener la interfaz de biblioteca/recopilación en vertical y permitir horizontal únicamente durante la ejecución del juego, sin alterar la configuración interna del host.

## Estado real de OU-Odyssey

- El perfil de juego local se ha alineado con el perfil upstream nx2ARM.
- La pantalla Android existente sigue siendo un importador provisional de carpeta preparada y no está conectada al motor.
- **El servicio Android nx2ARM, su entorno, el coordinador de preparación y la ruta de lanzamiento todavía no están integrados en la APK OU-Odyssey.**
- La compilación anterior del launcher usaba DroidPlay Core y no debe considerarse una APK nx2ARM funcional.
- El workflow actual valida los perfiles; no publica una APK jugable.

## Siguiente integración

Adaptar el proyecto Gradle y el workflow de compilación de ComT para OU-Odyssey, integrando el módulo Android upstream completo y su payload. Después se debe sustituir el importador provisional por el flujo real de preparación, conectar el Title ID `0100000000010000` y comprobar que el pack generado existe antes de habilitar JUGAR.

No se debe reutilizar el identificador ni el perfil de Mario Kart 8 Deluxe. Tampoco se debe dar por hecho que una APK compilada equivale a una preparación correcta o a gameplay confirmado.

## Privacidad y archivos

Los archivos personales del juego y los datos privados permanecen en el dispositivo. No se suben a GitHub Actions. Esta integración no implementa descifrado ni evasión de protección de NSP/XCI.
