# Guía de LosPerrisStatsAPI

English: [English](../en/GUIDE.md)

Plugin de estadísticas para Paper/Spigot 1.20+. Esta guía es el **índice**: el detalle de cada módulo está en su propia página.

> Misiones, evolución, títulos, portales, sandbox, usage-limits… van en **[LosPerrisExtras](https://github.com/LosPerris/LosPerrisExtras)**.

## 1. Primeros minutos

1. Copie el JAR en `plugins/` y arranque el servidor.
2. Dashboard: `http://<ip>:25908/dashboard` (puerto en `settings/web.yml`).
3. `/lpa modules` · `/lpa help` · active solo lo que use: `/lpa modules enable <módulo>`.

## 2. Dónde está cada cosa

| Ruta | Para qué |
|---|---|
| `config.yml` | Idioma, zona, interruptores `modules.*`, secciones pequeñas del núcleo |
| `settings/<módulo>.yml` | Ajustes de módulos grandes (se crea al activarlos) |
| `lang/` | Textos del juego |
| `data/` | Datos de jugadores |
| `docs/` | Esta documentación (en el repo / GitHub) |

## 3. Permisos (admin)

| Permiso | Para qué |
|---|---|
| `losperris.admin` | Admin general del núcleo |
| `losperris.stats.reset` | Reset de estadísticas |
| `losperris.scoreboard` | Scoreboard |
| `losperris.inspect` | Inspeccionar a otros |
| `losperris.gui.admin` | Admin de menús |
| `losperris.periods.admin` | Periodos |
| `losperris.backups.admin` | Backups |
| `losperris.updates.notify` | Avisos de actualización |
| `losperris.modules` | Listar módulos |
| `losperris.modules.toggle` | Enable/disable módulos |
| `losperris.reload` | Reload |
| `losperris.timings` | Timings del plugin |

## 4. Módulos

| Id | Nombre | Página |
|---|---|---|
| `stats` | Estadísticas | [Estadísticas](modules/stats.md) |
| `afk` | AFK | [AFK](modules/afk.md) |
| `milestones` | Hitos | [Hitos](modules/milestones.md) |
| `periods` | Tops semanal y mensual | [Tops semanal y mensual](modules/periods.md) |
| `scoreboard` | Scoreboard | [Scoreboard](modules/scoreboard.md) |
| `gui` | Menús | [Menús](modules/gui.md) |
| `placeholders` | PlaceholderAPI | [PlaceholderAPI](modules/placeholders.md) |
| `web` | Web | [Web](modules/web.md) |
| `public-page` | Página pública | [Página pública](modules/public-page.md) |
| `web-console` | Consola web | [Consola web](modules/web-console.md) |
| `heatmap` | Mapa de actividad | [Mapa de actividad](modules/heatmap.md) |
| `history` | Historial | [Historial](modules/history.md) |
| `backups` | Copias de seguridad | [Copias de seguridad](modules/backups.md) |
| `updates` | Actualizaciones | [Actualizaciones](modules/updates.md) |
| `discord-webhook` | Webhook de Discord | [Webhook de Discord](modules/discord-webhook.md) |
| `discord-bot` | Bot de Discord | [Bot de Discord](modules/discord-bot.md) |

## 5. Más documentación

- [API Reference](API_REFERENCE.md)
- [Arquitectura](ARQUITECTURA.md)
- [Discord setup](DISCORD_SETUP.md)
- [Variables](variables/README.md)
