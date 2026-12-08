<a id="gui"></a>

### Menús (`gui`)

English: [English](../../en/modules/gui.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Menús de inventario: estadísticas propias (`/lpa menu`), de otro jugador (`/lpa view`) y de administración (`/lpa admin`). No tiene archivo propio.

#### Activar

- Activar: ``modules.gui: true`` en `config.yml` o `/lpa modules enable gui`
- Ajustes: sin archivo propio
- Permisos: `losperris.inspect`, `losperris.gui.admin`

#### Comandos

| Comando |
|---|
| `/lpa menu` |
| `/lpa view <jugador>` |
| `/lpa admin <jugador>` |

## Qué sí hace

- Menús de inventario para ver estadísticas.
- Permite inspeccionar a otros con permiso.

## Qué no hace

- No es un menú de tienda ni de kits.
- No crea GUIs arbitrarios desde YAML de terceros.

#### Detalle

Menús de inventario: estadísticas propias (`/lpa menu`), de otro jugador (`/lpa view`) y de administración (`/lpa admin`). No tiene archivo propio.

- Activar: `modules.gui: true` en `config.yml` o `/lpa modules enable gui` (por defecto: activo)
- Necesita: el módulo `stats`
- Ajustes: no tiene ajustes propios
- Comandos: `/lpa menu` (jugador), `/lpa view <jugador>` (admin), `/lpa admin <jugador>` (admin)
- Permisos: `losperris.inspect`, `losperris.gui.admin`

---

Volver a la [guía](../GUIA.md).
