<a id="history"></a>

### History (`history`)

Español: [Español](../../es/modules/history.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Saves a daily snapshot of each player's statistics for the progress charts.

#### Enable

- Enable: ``modules.history: true`` in `config.yml` or `/lpa modules enable history`
- Settings: `config.yml → history`

## What it does

- Stores time series of stats for charts.

## What it does not

- Not a chat or command log.
- Does not replace `data/` backups.

#### Details

Saves a daily snapshot of each player's statistics for the progress charts.

- Enable: `modules.history: true` in `config.yml` or `/lpa modules enable history` (default: on)
- Needs: the `stats` module
- Settings: `config.yml → history` — `retention-days`: days kept

## 10. Server and data

---

Back to the [guide](../GUIDE.md).
