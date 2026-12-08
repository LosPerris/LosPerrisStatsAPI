<a id="history"></a>

### Historial (`history`)

English: [English](../../en/modules/history.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Guarda una foto diaria de las estadísticas de cada jugador para las gráficas de progreso.

#### Activar

- Activar: ``modules.history: true`` en `config.yml` o `/lpa modules enable history`
- Ajustes: `config.yml → history`

## Qué sí hace

- Guarda series temporales de estadísticas para gráficos.

## Qué no hace

- No es un log de chat ni de comandos.
- No sustituye backups de `data/`.

#### Detalle

Guarda una foto diaria de las estadísticas de cada jugador para las gráficas de progreso.

- Activar: `modules.history: true` en `config.yml` o `/lpa modules enable history` (por defecto: activo)
- Necesita: el módulo `stats`
- Ajustes: `config.yml → history` — `retention-days`: días que se guardan

## 10. Servidor y datos

---

Volver a la [guía](../GUIA.md).
