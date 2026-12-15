# Estado de integración — OU-Odyssey

## Motor fijado

- Motor: DroidPlay Core `v0.8.14`.
- Repositorio upstream: `enjoyerofslop/droidplay-core`.
- Commit fijado: `f9c4792d9a86ba67381562739c069f40d037943f`.
- El script `scripts/fetch_droidplay_core.sh` descarga esa revisión exacta y comprueba su SHA antes de continuar.
- El wrapper de compilación y el preflight descargan el motor automáticamente si todavía no existe en `vendor/droidplay-core/`.

## Perfil del juego

- Super Mario Odyssey — Title ID: `0100000000010000`.
- Se mantienen separados el perfil de juego de DroidPlay y el perfil Android de nx2arm.
- El perfil nx2arm es una referencia de compatibilidad; no se aplica como parche automático al motor upstream.

## Estado real

- La integración del motor está automatizada y fijada a una revisión reproducible.
- GitHub Actions valida perfiles, sintaxis de scripts y la revisión upstream fijada.
- CI no compila una APK del juego y no contiene datos del usuario.
- No se ha generado una APK en este entorno ni se ha probado el juego en el POCO F7 Ultra.

## Compilación

En un host compatible Windows 10/11 o Linux x86_64:
```bash
./scripts/fetch_droidplay_core.sh
./scripts/preflight_odyssey.sh
./scripts/build_odyssey_android.sh "/ruta/a/tu/copia-del-juego" "/ruta/local/prod.keys"
```

El comprobador upstream indica los componentes de compilación que falten. Mantén la copia del juego y las claves en local; nunca las subas al repositorio, CI o chat.

## Pruebas pendientes

Registrar por separado: APK generada, instalación, arranque, título, partida nueva, Cap Kingdom, controles, audio, guardado/reanudación y estabilidad. Un build correcto no demuestra que el juego sea jugable.
