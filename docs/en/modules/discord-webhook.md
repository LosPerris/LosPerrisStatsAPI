<a id="discord-webhook"></a>

### Discord webhook (`discord-webhook`)

Español: [Español](../../es/modules/discord-webhook.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Sends milestones and winners to a Discord channel through a webhook. Ships off; without a valid `webhook-url` it shows as ⚠.

#### Enable

- Enable: ``modules.discord-webhook: true`` in `config.yml` or `/lpa modules enable discord-webhook`
- Settings: `settings/discord.yml → discord-webhook`

## What it does

- Sends embeds to a channel via webhook (milestones, notices, addons).

## What it does not

- Does not read Discord messages or slash commands (that is `discord-bot`).
- Sends nothing without a valid URL.

#### Details

Sends milestones and winners to a Discord channel through a webhook. Ships off; without a valid `webhook-url` it shows as ⚠.

- Enable: `modules.discord-webhook: true` in `config.yml` or `/lpa modules enable discord-webhook` (default: off)
- Needs: the `stats` module
- Settings: `settings/discord.yml → discord-webhook` — `webhook-url`: the webhook URL
- Variables: [discord-webhook.md](../variables/discord-webhook.md)

---

Back to the [guide](../GUIDE.md).
