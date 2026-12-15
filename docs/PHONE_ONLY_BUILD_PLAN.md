# Plan de compilación desde Android — OU-Odyssey

## Objetivo
Administrar y compilar OU-Odyssey desde el teléfono del usuario, sin exigir una PC. GitHub Actions puede compilar componentes públicos y verificables, pero no debe recibir el dump del juego, prod.keys, firmware ni archivos propietarios.

## Estado comprobado
- La validación de perfiles, sintaxis de scripts, descarga de DroidPlay Core v0.8.14 y contrato de CLI pasó en GitHub Actions.
- El empaquetador upstream `scripts/build_android_from_nsp.py` crea una aplicación Android específica del juego, pero el flujo documentado requiere herramientas de escritorio x86_64.
- El proceso necesita los archivos de juego y las claves localmente para extraer, reescribir módulos, traducir shaders y construir el host nativo del Title ID.
- El upstream no ofrece en esta revisión un flujo Android que convierta el dump en el host enteramente en el teléfono.

## Por qué no se debe crear un APK falso
Compilar solo una interfaz o un launcher vacío no integra el host nativo de Super Mario Odyssey. No se debe etiquetar ese resultado como port jugable ni afirmar que el juego arranca.

## Trabajo necesario para una ruta 100 % teléfono
1. Crear el módulo Android de OU-Odyssey y la interfaz de importación local.
2. Portar o sustituir las etapas de extracción, parcheo, traducción de shaders y generación del host para ejecutarse en Android ARM64.
3. Empaquetar las herramientas nativas compatibles con Android y comprobar memoria, almacenamiento temporal y permisos SAF.
4. Mantener el dump, prod.keys y los archivos extraídos dentro del almacenamiento privado/local del dispositivo; nunca en GitHub Actions.
5. Añadir diagnóstico de cada etapa, progreso real, cancelación y limpieza segura de temporales.
6. Probar el APK en el POCO F7 Ultra; separar claramente compilación, instalación y compatibilidad del juego.

## Ruta temporal disponible
GitHub Actions puede compilar y validar código público, producir artefactos de componentes genéricos y ejecutar pruebas estáticas. Eso no sustituye el empaquetado específico del juego. La ruta de empaquetado completa solo se habilitará cuando exista una implementación Android local y verificable.

## No prometer todavía
No hay todavía una APK jugable de OU-Odyssey. El perfil de compatibilidad upstream es una referencia, no una garantía de funcionamiento en el POCO F7 Ultra.
