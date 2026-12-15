#!/usr/bin/env bash
set -euo pipefail
cat >&2 <<'MSG'
OU-Odyssey ya no utiliza el constructor de DroidPlay Core.
El perfil de Super Mario Odyssey se basa en nx2ARM, pero el runtime Android
de nx2ARM aún debe integrarse en la APK OU-Odyssey antes de poder preparar
o iniciar el juego desde esta aplicación.

Este script se conserva como aviso para evitar generar una APK falsa con
el backend anterior. No procesa NSP/XCI, claves ni firmware.
Consulta docs/INTEGRATION_STATUS.md.
MSG
exit 2
