# LosPerrisStatsAPI Guide

Español: [Español](../es/GUIA.md)

Statistics plugin for Paper/Spigot 1.20+. This guide is the **index**: each module has its own detailed page.

> Quests, evolution, titles, portals, sandbox, usage-limits… live in **[LosPerrisExtras](https://github.com/LosPerris/LosPerrisExtras)**.

## 1. First minutes

1. Put the JAR in `plugins/` and start the server.
2. Dashboard: `http://<ip>:25908/dashboard` (port in `settings/web.yml`).
3. `/lpa modules` · `/lpa help` · enable only what you need: `/lpa modules enable <module>`.

## 2. Where things live

| Path | Purpose |
|---|---|
| `config.yml` | Language, timezone, `modules.*` switches, small core sections |
| `settings/<module>.yml` | Large module settings (created when enabled) |
| `lang/` | In-game texts |
| `data/` | Player data |
| `docs/` | This documentation (in the repo / GitHub) |

## 3. Permissions (admin)

| Permission | Purpose |
|---|---|
| `losperris.admin` | Core admin |
| `losperris.stats.reset` | Reset stats |
| `losperris.scoreboard` | Scoreboard |
| `losperris.inspect` | Inspect others |
| `losperris.gui.admin` | Menu admin |
| `losperris.periods.admin` | Periods |
| `losperris.backups.admin` | Backups |
| `losperris.updates.notify` | Update notices |
| `losperris.modules` | List modules |
| `losperris.modules.toggle` | Enable/disable modules |
| `losperris.reload` | Reload |
| `losperris.timings` | Plugin timings |

## 4. Modules

| Id | Name | Page |
|---|---|---|
| `stats` | Statistics | [Statistics](modules/stats.md) |
| `afk` | AFK | [AFK](modules/afk.md) |
| `milestones` | Milestones | [Milestones](modules/milestones.md) |
| `periods` | Weekly and monthly tops | [Weekly and monthly tops](modules/periods.md) |
| `scoreboard` | Scoreboard | [Scoreboard](modules/scoreboard.md) |
| `gui` | Menus | [Menus](modules/gui.md) |
| `placeholders` | PlaceholderAPI | [PlaceholderAPI](modules/placeholders.md) |
| `web` | Web | [Web](modules/web.md) |
| `public-page` | Public page | [Public page](modules/public-page.md) |
| `web-console` | Web console | [Web console](modules/web-console.md) |
| `heatmap` | Activity heatmap | [Activity heatmap](modules/heatmap.md) |
| `history` | History | [History](modules/history.md) |
| `backups` | Backups | [Backups](modules/backups.md) |
| `updates` | Updates | [Updates](modules/updates.md) |
| `discord-webhook` | Discord webhook | [Discord webhook](modules/discord-webhook.md) |
| `discord-bot` | Discord bot | [Discord bot](modules/discord-bot.md) |

## 5. More docs

- [API Reference](API_REFERENCE.md)
- [Architecture](ARCHITECTURE.md)
- [Discord setup](DISCORD_SETUP.md)
- [Variables](variables/README.md)
