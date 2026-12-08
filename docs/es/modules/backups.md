<a id="backups"></a>

### Copias de seguridad (`backups`)

English: [English](../../en/modules/backups.md) · Índice: [../GUIA.md](../GUIA.md)

#### Resumen

Copia diaria en zip de los datos del plugin; guarda las últimas `keep`.

#### Activar

- Activar: ``modules.backups: true`` en `config.yml` o `/lpa modules enable backups`
- Ajustes: `config.yml → backups`
- Permisos: `losperris.backups.admin`

#### Comandos

| Comando |
|---|
| `/lpa backup [now|list]` |

## Qué sí hace

- Copia periódica de datos del plugin.
- Comando admin `/lpa backup`.

## Qué no hace

- No respalda el mundo entero ni plugins ajenos.
- No sustituye backups del hosting.

#### Detalle

Copia diaria en zip de los datos del plugin; guarda las últimas `keep`.

- Activar: `modules.backups: true` en `config.yml` o `/lpa modules enable backups` (por defecto: activo)
- Ajustes: `config.yml → backups` — `time`: hora de la copia; `keep`: cuántas copias guardar
- Comandos: `/lpa backup [now|list]` (admin)
- Permisos: `losperris.backups.admin`

---

Volver a la [guía](../GUIA.md).
