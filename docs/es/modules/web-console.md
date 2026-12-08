<a id="web-console"></a>

### Consola web (`web-console`)

English: [English](../../en/modules/web-console.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Consola del servidor en vivo dentro del dashboard, solo para administradores, con comandos filtrados.

#### Activar

- Activar: ``modules.web-console: true`` en `config.yml` o `/lpa modules enable web-console`
- Ajustes: `settings/web-console.yml`

## Qué sí hace

- Ejecuta comandos de consola filtrados desde la web.

## Qué no hace

- Es peligroso si la api-key se filtra: use allow/deny estrictos.
- No es un terminal interactivo completo.

#### Detalle

Consola del servidor en vivo dentro del dashboard, solo para administradores, con comandos filtrados.

- Activar: `modules.web-console: true` en `config.yml` o `/lpa modules enable web-console` (por defecto: activo)
- Necesita: el módulo `web`
- Ajustes: `settings/web-console.yml` — `allow / deny`: qué comandos se permiten; `hide-ips`: ocultar IPs en el registro

---

Volver a la [guía](../GUIA.md).
