<a id="periods"></a>

### Tops semanal y mensual (`periods`)

English: [English](../../en/modules/periods.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Rankings de la semana y del mes. Al cerrar cada periodo anuncia a los ganadores y reparte premios.

#### Activar

- Activar: ``modules.periods: true`` en `config.yml` o `/lpa modules enable periods`
- Ajustes: `config.yml → periods`
- Permisos: `losperris.periods.admin`

#### Comandos

| Comando |
|---|
| `/lpa period [weekly|monthly]` |
| `/lpa period end <weekly|monthly>` |

## Qué sí hace

- Cierra periodos diario/semanal/mensual y anuncia podios.
- Puede dar recompensas por puesto y estadística.
- Se administra con `/lpa period`.

## Qué no hace

- Un jugador #1 en varias stats puede recibir varias recompensas (una por stat).
- No gestiona temporadas largas del addon (use `seasons` en Extras).
- No sustituye el historial gráfico (módulo `history`).

#### Detalle

Rankings de la semana y del mes. Al cerrar cada periodo anuncia a los ganadores y reparte premios.

- Activar: `modules.periods: true` en `config.yml` o `/lpa modules enable periods` (por defecto: activo)
- Necesita: el módulo `stats`
- Ajustes: `config.yml → periods` — `weekly / monthly`: qué periodos están activos; `rewards`: premios por puesto
- Comandos: `/lpa period [weekly|monthly]` (jugador), `/lpa period end <weekly|monthly>` (admin)
- Permisos: `losperris.periods.admin`
- Variables: [rewards.md](../variables/rewards.md)


## 8. En el juego

---

Volver a la [guía](../GUIA.md).
