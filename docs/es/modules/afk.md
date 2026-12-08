<a id="afk"></a>

### AFK (`afk`)

English: [English](../../en/modules/afk.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Marca a los jugadores inactivos. Mientras están AFK no suman horas activas, hitos ni recompensas.

#### Activar

- Activar: ``modules.afk: true`` en `config.yml` o `/lpa modules enable afk`
- Ajustes: `settings/afk.yml`

## Qué sí hace

- Detecta jugadores AFK por movimiento/actividad.
- Puede excluir el tiempo AFK de otras mecánicas (p. ej. playtime del addon).
- Expone estado AFK a otros módulos del núcleo.

## Qué no hace

- No expulsa ni sanciona por AFK por sí solo (salvo que lo configure otro sistema).
- No sustituye plugins anti-AFK avanzados con captura de pantalla o tests.

#### Detalle

Marca a los jugadores inactivos. Mientras están AFK no suman horas activas, hitos ni recompensas.

- Activar: `modules.afk: true` en `config.yml` o `/lpa modules enable afk` (por defecto: activo)
- Ajustes: `settings/afk.yml` — `timeout`: tiempo sin moverse para pasar a AFK (por ejemplo "5m")

## 6. Hitos

---

Volver a la [guía](../GUIA.md).
