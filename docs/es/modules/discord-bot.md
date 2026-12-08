<a id="discord-bot"></a>

### Bot de Discord (`discord-bot`)

English: [English](../../en/modules/discord-bot.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Bot de Discord bidireccional: `/stats`, `/top`, `/online`, puente de chat, vinculación de cuentas y roles. Usa DiscordSRV si está instalado; si no, necesita un token. Viene apagado.

#### Activar

- Activar: ``modules.discord-bot: true`` en `config.yml` o `/lpa modules enable discord-bot`
- Ajustes: `settings/discord.yml → discord-bot`

#### Comandos

| Comando |
|---|
| `/lpa discord [status]` |

## Qué sí hace

- Bot con slash commands, panel y puente opcional.
- Puede ejecutar comandos staff filtrados.

## Qué no hace

- No es un ticket bot ni un bot de música.
- Los `custom-commands` de Discord no son comandos in-game de Minecraft.

#### Detalle

Bot de Discord bidireccional: `/stats`, `/top`, `/online`, puente de chat, vinculación de cuentas y roles. Usa DiscordSRV si está instalado; si no, necesita un token. Viene apagado.

- Activar: `modules.discord-bot: true` en `config.yml` o `/lpa modules enable discord-bot` (por defecto: apagado)
- Necesita: el módulo `stats`
- Requiere: DiscordSRV (opcional)
- Ajustes: `settings/discord.yml → discord-bot` — `mode`: DiscordSRV o integrado; `token`: token del bot (o la variable LPA_DISCORD_TOKEN)
- Comandos: `/lpa discord [status]` (jugador)
- Variables: [discord-bot.md](../variables/discord-bot.md)

---

Volver a la [guía](../GUIA.md).
