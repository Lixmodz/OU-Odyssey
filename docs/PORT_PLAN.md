# Plan técnico de port

## Fase 0 — Base del proyecto
- [x] Identificar Title ID `0100000000010000`.
- [x] Incorporar el perfil de juego DroidPlay Core 0.8.14.
- [x] Incorporar el perfil Android nx2arm rolling R1.
- [x] Añadir validación automática y CI de perfiles.
- [x] Publicar la base, perfiles, scripts y documentación en GitHub.
- [ ] Publicar el árbol fuente completo DroidPlay Core 0.8.14 en el repositorio.

## Fase 1 — Integración del runtime
- [x] Preparar localmente el código fuente DroidPlay Core 0.8.14.
- [x] Preparar wrapper de empaquetado Android para el Title ID de Odyssey.
- [x] Mantener separados los perfiles de fuentes/versiones distintas.
- [ ] Fijar commit upstream verificable y revisar diferencias antes de release.

## Fase 2 — Empaquetado
- [ ] Ejecutar el empaquetador oficial en Windows o Linux x86_64.
- [ ] Verificar base, actualización y archivos extraídos del dump propio.
- [ ] Traducir shaders y generar APK sin incluir datos del juego en el repositorio.
- [ ] Verificar ABI arm64-v8a, bibliotecas nativas, manifest, permisos y firma.

## Fase 3 — Pruebas en POCO F7 Ultra
1. Instalar y abrir la APK.
2. Alcanzar el menú/título repetidamente.
3. Iniciar partida.
4. Llegar a Cap Kingdom.
5. Verificar controles y lanzamiento de Cappy.
6. Guardar, cerrar y reanudar.
7. Revisar audio y estabilidad.

No se declara el port funcional solo porque compile.
