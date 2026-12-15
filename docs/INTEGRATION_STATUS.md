# Estado de integración — OU-Odyssey

## Motor objetivo

- Motor: **nx2ARM**, upstream `zFitness/nx2arm`.
- Revisión de referencia: `ac679f3aa1a3d6b41d590e409c692a04e8734bf5`.
- La referencia correcta para la adaptación es la arquitectura de ComT-Deluxe con nx2ARM.
- DroidPlay Core ya no es el motor objetivo y su antiguo constructor queda desactivado.

## Perfil de Super Mario Odyssey

- Title ID: `0100000000010000`.
- Perfil upstream disponible: `nxnative/dm/games/0100000000010000`.
- Estado upstream: `playable`.
- Perfil Android upstream: paquete `org.nx2a.supermarioodyssey`, orientación horizontal.
- La documentación upstream registra pruebas en Lenovo Legion Y700 con Snapdragon 8 Elite, Adreno 830 y Android 16, incluyendo Cap Kingdom, guardado/reanudación y funcionamiento a 60 FPS.
- Estos resultados pertenecen al upstream nx2ARM. No demuestran que la APK actual de OU-Odyssey ya integre ese runtime ni que se haya probado en el POCO F7 Ultra.

## Estado real de OU-Odyssey

- El perfil de juego local se ha alineado con el perfil upstream nx2ARM.
- La ficha Android local conserva la identificación y configuración upstream.
- La pantalla Android existente sigue siendo un importador provisional de carpeta preparada.
- **El servicio Android nx2ARM, su entorno, su coordinador de preparación y su ruta de lanzamiento todavía no están integrados en la APK OU-Odyssey.**
- La compilación anterior del launcher usaba DroidPlay Core y no debe considerarse una APK nx2ARM funcional.
- El workflow de esta revisión valida los perfiles; no publica una APK jugable.

## Siguiente integración

Trasladar y adaptar la app Android de ComT-Deluxe: `EnvironmentSetup`, `PortService`, `PortRunner`, `PortState`, `DriverRepository`, `FirmwareRepository`, el puente de inicio y el módulo de juego nx2ARM. Después adaptar el identificador del título y validar la compilación completa.

## Privacidad y archivos

Mantén los archivos personales del juego y los datos privados en el dispositivo. No los subas al repositorio ni a GitHub Actions. Esta integración no implementa descifrado ni evasión de protección de NSP/XCI.
