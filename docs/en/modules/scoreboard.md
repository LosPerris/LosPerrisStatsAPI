<a id="scoreboard"></a>

### Scoreboard (`scoreboard`)

Español: [Español](../../es/modules/scoreboard.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Sidebar scoreboard with statistics and tops. Each player can hide it with `/lpa sb`.

#### Enable

- Enable: ``modules.scoreboard: true`` in `config.yml` or `/lpa modules enable scoreboard`
- Settings: `settings/scoreboard.yml`
- Permissions: `losperris.scoreboard`

#### Commands

| Command |
|---|
| `/lpa sb` |

## What it does

- Configurable sidebar with plugin variables.
- Players can toggle it with permission.

## What it does not

- Not a PvP team or minigame scoreboard.
- Does not resolve other plugins' placeholders except via PlaceholderAPI.

#### Details

Sidebar scoreboard with statistics and tops. Each player can hide it with `/lpa sb`.

- Enable: `modules.scoreboard: true` in `config.yml` or `/lpa modules enable scoreboard` (default: on)
- Needs: the `stats` module
- Settings: `settings/scoreboard.yml` — `lines`: the lines and their variables; `event-lines`: lines during a LosPerrisExtras event
- Commands: `/lpa sb` (player)
- Permissions: `losperris.scoreboard`
- Variables: [scoreboard.md](../variables/scoreboard.md)

---

Back to the [guide](../GUIDE.md).
