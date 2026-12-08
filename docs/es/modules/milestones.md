<a id="milestones"></a>

### Hitos (`milestones`)

English: [English](../../en/modules/milestones.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Mensajes, efectos y recompensas cuando un jugador llega a un valor (por ejemplo 100 kills).

#### Activar

- Activar: ``modules.milestones: true`` en `config.yml` o `/lpa modules enable milestones`
- Ajustes: `settings/milestones.yml`

## Qué sí hace

- Premia al cruzar umbrales de una estadística (mensaje, efectos, recompensas).
- Puede anunciar en Discord vía webhook.
- Incluye galería de rareza opcional.
- Persiste umbrales conseguidos en el JSON del jugador.

## Qué no hace

- No vuelve a premiar un umbral ya guardado tras reconectar (1.6.2+).
- No es un calendario de eventos (use Extras calendar).
- No deduplica recompensas de periods/seasons: eso es otro módulo.

#### Detalle

Mensajes, efectos y recompensas cuando un jugador llega a un valor (por ejemplo 100 kills).

- Activar: `modules.milestones: true` en `config.yml` o `/lpa modules enable milestones` (por defecto: apagado)
- Necesita: el módulo `stats`
- Ajustes: `settings/milestones.yml` — `stats`: los hitos de cada estadística y sus recompensas; `sound / firework / title`: efectos al conseguirlo; `gallery`: galería de logros
- Galería de logros (antes el módulo `achievements`): cada hito es un logro con su rareza (% de jugadores que lo tiene, umbrales en `gallery.tiers`); página «Logros» en `/lpa menu` y en la web, y `%losperrisapi_achievements_obtained|total|percent%`
- Lista: al final de `settings/milestones.yml`, debajo de los ajustes
- Variables: [milestones.md](../variables/milestones.md), [rewards.md](../variables/rewards.md)


## 7. Tops por periodo

---

Volver a la [guía](../GUIA.md).
