<a id="scoreboard"></a>

### Scoreboard (`scoreboard`)

English: [English](../../en/modules/scoreboard.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Scoreboard lateral con estadísticas y tops. Cada jugador puede ocultarlo con `/lpa sb`.

#### Activar

- Activar: ``modules.scoreboard: true`` en `config.yml` o `/lpa modules enable scoreboard`
- Ajustes: `settings/scoreboard.yml`
- Permisos: `losperris.scoreboard`

#### Comandos

| Comando |
|---|
| `/lpa sb` |

## Qué sí hace

- Sidebar configurable con variables del plugin.
- Se puede activar/desactivar por jugador con permiso.

## Qué no hace

- No es un scoreboard de equipos de PvP ni de minijuegos.
- No renderiza placeholders de otros plugins salvo vía PlaceholderAPI.

#### Detalle

Scoreboard lateral con estadísticas y tops. Cada jugador puede ocultarlo con `/lpa sb`.

- Activar: `modules.scoreboard: true` en `config.yml` o `/lpa modules enable scoreboard` (por defecto: activo)
- Necesita: el módulo `stats`
- Ajustes: `settings/scoreboard.yml` — `lines`: las líneas y sus variables; `event-lines`: líneas durante un evento de LosPerrisExtras
- Comandos: `/lpa sb` (jugador)
- Permisos: `losperris.scoreboard`
- Variables: [scoreboard.md](../variables/scoreboard.md)

---

Volver a la [guía](../GUIA.md).
