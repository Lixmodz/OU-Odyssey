# Estado de integración — OU-Odyssey

## Integración preparada localmente

- DroidPlay Core 0.8.14 fue integrado en el paquete de trabajo local.
- Se preparó un wrapper para crear una APK Android independiente desde una carpeta local de dump propio.
- El wrapper fija el Title ID de Super Mario Odyssey: `0100000000010000`.
- Los perfiles `game.tsv` de DroidPlay y `android.tsv` de nx2arm se conservan separados.

## Estado de este repositorio GitHub

Este commit publica la base del proyecto, perfiles, scripts y documentación. El árbol fuente completo de DroidPlay Core no está incluido todavía en este repositorio; permanece en el paquete ZIP de trabajo. Por eso el workflow de GitHub valida los perfiles y scripts, pero no afirma que el empaquetador esté disponible aquí.

## No demostrado

- No se ha generado una APK en este entorno.
- No se ha ejecutado el juego en un teléfono desde este entorno.
- El perfil nx2arm es una referencia de compatibilidad y no se aplica como parche automáticamente al código 0.8.14.
- No se declara funcionalidad hasta probar título, partida nueva, Cap Kingdom, Cappy y guardado/reanudación.

## Requisitos para una compilación real

PC Windows 10/11 o Linux x86_64 compatible, Android SDK/NDK, JDK y dependencias indicadas por el comprobador de la versión upstream. El dump propio y las claves deben permanecer locales y fuera del repositorio.
