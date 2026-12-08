# Documentación de LosPerrisStatsAPI

English: [../en/README.md](../en/README.md)

## Contenido

- [Guía (índice)](GUIA.md): instalación, carpetas, permisos y lista de módulos.
- [Módulos](modules/): **una página por módulo** (qué sí / qué no hace, comandos, límites).
- [Referencia de la API](API_REFERENCE.md): comandos, permisos, placeholders, API HTTP y API Java.
- [Bot de Discord](DISCORD_SETUP.md)
- [Variables](variables/README.md)
- [Arquitectura](ARQUITECTURA.md)
- [Registro de cambios](../../REGISTRO_DE_CAMBIOS.md)

Extras (misiones, portales, sandbox, usage-limits…): [LosPerrisExtras](https://github.com/LosPerris/LosPerrisExtras).

## En el servidor

El plugin no copia esta documentación al servidor. Los YAML y `/lpa modules <id>` enlazan a la versión publicada en GitHub (`modules/<id>.md`).

## Mantenimiento

- `variables/` se regenera con `mvn test -Ddocs.update=true`.
- Cada página existe en ES y EN con la misma estructura; `ModuleDocsTest` y `BilingualDocsTest` lo comprueban.
