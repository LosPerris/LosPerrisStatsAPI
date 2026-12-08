<a id="stats"></a>

### Estadísticas (`stats`)

English: [English](../../en/modules/stats.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Es la base de casi todo: cuenta kills, muertes, horas, bloques, menas, saltos, distancia, peces, comercios y daño, y precalcula los rankings en segundo plano.

#### Activar

- Activar: ``modules.stats: true`` en `config.yml` o `/lpa modules enable stats`
- Ajustes: `config.yml → stats`
- Permisos: `losperris.stats.reset`

#### Comandos

| Comando |
|---|
| `/lpa top <tipo>` |
| `/lpa reset <jugador>` |

## Qué sí hace

- Lleva estadísticas configurables (kills, muertes, bloques, tiempo…).
- Muestra tops en juego con `/lpa top`.
- Permite resetear estadísticas con permiso de admin.
- Integra mundos deshabilitados y exclusiones.

## Qué no hace

- No sustituye plugins de economía ni de protección.
- No guarda datos de mods Forge fuera del API Bukkit.
- No es un sistema de recompensas (eso son hitos / Extras).

#### Detalle

Es la base de casi todo: cuenta kills, muertes, horas, bloques, menas, saltos, distancia, peces, comercios y daño, y precalcula los rankings en segundo plano.

- Activar: `modules.stats: true` en `config.yml` o `/lpa modules enable stats` (por defecto: activo)
- Ajustes: `config.yml → stats` — `tracked`: qué estadísticas se registran; `leaderboard-cache`: cada cuánto se recalculan los rankings
- Comandos: `/lpa top <tipo>` (jugador), `/lpa reset <jugador>` (admin)
- Permisos: `losperris.stats.reset`

---

Volver a la [guía](../GUIA.md).
