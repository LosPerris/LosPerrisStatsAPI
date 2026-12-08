<a id="web"></a>

### Web (`web`)

English: [English](../../en/modules/web.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

API HTTP y dashboard web en `http://<ip>:<puerto>/dashboard`. La api-key de administración se genera sola la primera vez.

#### Activar

- Activar: ``modules.web: true`` en `config.yml` o `/lpa modules enable web`
- Ajustes: `settings/web.yml`

## Qué sí hace

- Dashboard HTTP local con api-key.
- Base para página pública, consola y heatmap.

## Qué no hace

- No es un hosting público en internet por sí solo (hay que exponer el puerto).
- No sustituye un panel tipo Pterodactyl.

#### Detalle

API HTTP y dashboard web en `http://<ip>:<puerto>/dashboard`. La api-key de administración se genera sola la primera vez.

- Activar: `modules.web: true` en `config.yml` o `/lpa modules enable web` (por defecto: activo)
- Necesita: el módulo `stats`
- Ajustes: `settings/web.yml` — `port / bind-address`: dónde escucha; `security`: api-key, intentos fallidos y CORS

---

Volver a la [guía](../GUIA.md).
