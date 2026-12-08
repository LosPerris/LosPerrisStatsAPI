<a id="discord-bot"></a>

### Discord bot (`discord-bot`)

Español: [Español](../../es/modules/discord-bot.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Two-way Discord bot: `/stats`, `/top`, `/online`, chat bridge, account linking and roles. Uses DiscordSRV when installed; otherwise it needs a token. Ships off.

#### Enable

- Enable: ``modules.discord-bot: true`` in `config.yml` or `/lpa modules enable discord-bot`
- Settings: `settings/discord.yml → discord-bot`

#### Commands

| Command |
|---|
| `/lpa discord [status]` |

## What it does

- Bot with slash commands, panel and optional bridge.
- Can run filtered staff commands.

## What it does not

- Not a ticket bot or music bot.
- Discord `custom-commands` are not in-game Minecraft commands.

#### Details

Two-way Discord bot: `/stats`, `/top`, `/online`, chat bridge, account linking and roles. Uses DiscordSRV when installed; otherwise it needs a token. Ships off.

- Enable: `modules.discord-bot: true` in `config.yml` or `/lpa modules enable discord-bot` (default: off)
- Needs: the `stats` module
- Requires: DiscordSRV (optional)
- Settings: `settings/discord.yml → discord-bot` — `mode`: DiscordSRV or embedded; `token`: bot token (or the LPA_DISCORD_TOKEN variable)
- Commands: `/lpa discord [status]` (player)
- Variables: [discord-bot.md](../variables/discord-bot.md)

---

Back to the [guide](../GUIDE.md).
