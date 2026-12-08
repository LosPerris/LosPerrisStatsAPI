<a id="stats"></a>

### Statistics (`stats`)

Español: [Español](../../es/modules/stats.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

The base for almost everything: counts kills, deaths, hours, blocks, ores, jumps, distance, fish, trades and damage, and precomputes the rankings in the background.

#### Enable

- Enable: ``modules.stats: true`` in `config.yml` or `/lpa modules enable stats`
- Settings: `config.yml → stats`
- Permissions: `losperris.stats.reset`

#### Commands

| Command |
|---|
| `/lpa top <type>` |
| `/lpa reset <player>` |

## What it does

- Tracks configurable stats (kills, deaths, blocks, playtime…).
- Shows in-game tops with `/lpa top`.
- Allows resetting stats with an admin permission.
- Supports disabled worlds and exclusions.

## What it does not

- Does not replace economy or protection plugins.
- Does not store Forge-mod data outside the Bukkit API.
- Is not a reward system (use milestones / Extras).

#### Details

The base for almost everything: counts kills, deaths, hours, blocks, ores, jumps, distance, fish, trades and damage, and precomputes the rankings in the background.

- Enable: `modules.stats: true` in `config.yml` or `/lpa modules enable stats` (default: on)
- Settings: `config.yml → stats` — `tracked`: which statistics are tracked; `leaderboard-cache`: how often rankings are recomputed
- Commands: `/lpa top <type>` (player), `/lpa reset <player>` (admin)
- Permissions: `losperris.stats.reset`

---

Back to the [guide](../GUIDE.md).
