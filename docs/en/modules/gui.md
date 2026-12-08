<a id="gui"></a>

### Menus (`gui`)

Español: [Español](../../es/modules/gui.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Inventory menus: own statistics (`/lpa menu`), another player's (`/lpa view`) and admin (`/lpa admin`). It has no file of its own.

#### Enable

- Enable: ``modules.gui: true`` in `config.yml` or `/lpa modules enable gui`
- Settings: no dedicated settings file
- Permissions: `losperris.inspect`, `losperris.gui.admin`

#### Commands

| Command |
|---|
| `/lpa menu` |
| `/lpa view <player>` |
| `/lpa admin <player>` |

## What it does

- Inventory menus to browse stats.
- Inspect other players with permission.

## What it does not

- Not a shop or kit menu.
- Does not build arbitrary third-party GUIs from YAML.

#### Details

Inventory menus: own statistics (`/lpa menu`), another player's (`/lpa view`) and admin (`/lpa admin`). It has no file of its own.

- Enable: `modules.gui: true` in `config.yml` or `/lpa modules enable gui` (default: on)
- Needs: the `stats` module
- Settings: no settings of its own
- Commands: `/lpa menu` (player), `/lpa view <player>` (admin), `/lpa admin <player>` (admin)
- Permissions: `losperris.inspect`, `losperris.gui.admin`

---

Back to the [guide](../GUIDE.md).
