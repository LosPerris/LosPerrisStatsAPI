<a id="backups"></a>

### Backups (`backups`)

Español: [Español](../../es/modules/backups.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Daily zip backup of the plugin data; keeps the last `keep`.

#### Enable

- Enable: ``modules.backups: true`` in `config.yml` or `/lpa modules enable backups`
- Settings: `config.yml → backups`
- Permissions: `losperris.backups.admin`

#### Commands

| Command |
|---|
| `/lpa backup [now|list]` |

## What it does

- Periodic copies of plugin data.
- Admin command `/lpa backup`.

## What it does not

- Does not back up the whole world or other plugins.
- Does not replace host-level backups.

#### Details

Daily zip backup of the plugin data; keeps the last `keep`.

- Enable: `modules.backups: true` in `config.yml` or `/lpa modules enable backups` (default: on)
- Settings: `config.yml → backups` — `time`: backup time; `keep`: how many backups to keep
- Commands: `/lpa backup [now|list]` (admin)
- Permissions: `losperris.backups.admin`

---

Back to the [guide](../GUIDE.md).
