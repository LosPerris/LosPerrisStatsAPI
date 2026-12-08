<a id="public-page"></a>

### Página pública (`public-page`)

English: [English](../../en/modules/public-page.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Página y API públicas de solo lectura, sin api-key (`/?public`, `/api/public/*`). Viene apagado.

#### Activar

- Activar: ``modules.public-page: true`` en `config.yml` o `/lpa modules enable public-page`
- Ajustes: `settings/public-page.yml`

## Qué sí hace

- Ranking público sin entrar al dashboard admin.

## Qué no hace

- No autentica jugadores de Minecraft.
- No muestra datos de módulos del addon salvo que el núcleo los exponga.

#### Detalle

Página y API públicas de solo lectura, sin api-key (`/?public`, `/api/public/*`). Viene apagado.

- Activar: `modules.public-page: true` en `config.yml` o `/lpa modules enable public-page` (por defecto: apagado)
- Necesita: el módulo `web`
- Ajustes: `settings/public-page.yml` — `sections`: qué secciones se publican; `rate-limit`: peticiones por IP

---

Volver a la [guía](../GUIA.md).
