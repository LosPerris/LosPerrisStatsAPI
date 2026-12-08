<a id="placeholders"></a>

### PlaceholderAPI (`placeholders`)

Español: [Español](../../es/modules/placeholders.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

`%losperrisapi_...%` expansion for PlaceholderAPI. Needs PlaceholderAPI; without it it shows as ⚠. It has no file of its own.

#### Enable

- Enable: ``modules.placeholders: true`` in `config.yml` or `/lpa modules enable placeholders`
- Settings: no dedicated settings file

## What it does

- Exposes placeholders to PlaceholderAPI.
- Useful for scoreboards and external plugins.

## What it does not

- Does nothing without PlaceholderAPI installed.
- Does not define LosPerrisExtras placeholders (those live in the addon).

#### Details

`%losperrisapi_...%` expansion for PlaceholderAPI. Needs PlaceholderAPI; without it it shows as ⚠. It has no file of its own.

- Enable: `modules.placeholders: true` in `config.yml` or `/lpa modules enable placeholders` (default: on)
- Needs: the `stats` module
- Requires: PlaceholderAPI
- Settings: no settings of its own
- Variables: [placeholderapi.md](../variables/placeholderapi.md)

## 9. Web

---

Back to the [guide](../GUIDE.md).
