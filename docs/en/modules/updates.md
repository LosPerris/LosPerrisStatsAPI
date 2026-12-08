<a id="updates"></a>

### Updates (`updates`)

Español: [Español](../../es/modules/updates.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Checks for a new version in the background and tells the admins.

#### Enable

- Enable: ``modules.updates: true`` in `config.yml` or `/lpa modules enable updates`
- Settings: `config.yml → updates`
- Permissions: `losperris.updates.notify`

## What it does

- Notifies about new plugin versions.

## What it does not

- Does not auto-update the JAR.
- Does not manage Extras updates (see the addon releases).

#### Details

Checks for a new version in the background and tells the admins.

- Enable: `modules.updates: true` in `config.yml` or `/lpa modules enable updates` (default: on)
- Settings: `config.yml → updates` — `source / id`: where to look (GitHub, Modrinth or Spigot)
- Permissions: `losperris.updates.notify`

## 11. Discord

---

Back to the [guide](../GUIDE.md).
