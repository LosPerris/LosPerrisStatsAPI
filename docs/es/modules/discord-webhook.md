<a id="discord-webhook"></a>

### Webhook de Discord (`discord-webhook`)

English: [English](../../en/modules/discord-webhook.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Envía hitos y ganadores a un canal de Discord mediante un webhook. Viene apagado; sin `webhook-url` válida aparece como ⚠.

#### Activar

- Activar: ``modules.discord-webhook: true`` en `config.yml` o `/lpa modules enable discord-webhook`
- Ajustes: `settings/discord.yml → discord-webhook`

## Qué sí hace

- Envía embeds a un canal vía webhook (hitos, avisos, addons).

## Qué no hace

- No lee mensajes de Discord ni slash commands (eso es `discord-bot`).
- Sin URL válida no envía.

#### Detalle

Envía hitos y ganadores a un canal de Discord mediante un webhook. Viene apagado; sin `webhook-url` válida aparece como ⚠.

- Activar: `modules.discord-webhook: true` en `config.yml` o `/lpa modules enable discord-webhook` (por defecto: apagado)
- Necesita: el módulo `stats`
- Ajustes: `settings/discord.yml → discord-webhook` — `webhook-url`: la URL del webhook
- Variables: [discord-webhook.md](../variables/discord-webhook.md)

---

Volver a la [guía](../GUIA.md).
