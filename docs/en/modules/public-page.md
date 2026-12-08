<a id="public-page"></a>

### Public page (`public-page`)

Español: [Español](../../es/modules/public-page.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Read-only public page and API, without an api-key (`/?public`, `/api/public/*`). Ships off.

#### Enable

- Enable: ``modules.public-page: true`` in `config.yml` or `/lpa modules enable public-page`
- Settings: `settings/public-page.yml`

## What it does

- Public ranking without the admin dashboard.

## What it does not

- Does not authenticate Minecraft players.
- Does not show addon module data unless the core exposes it.

#### Details

Read-only public page and API, without an api-key (`/?public`, `/api/public/*`). Ships off.

- Enable: `modules.public-page: true` in `config.yml` or `/lpa modules enable public-page` (default: off)
- Needs: the `web` module
- Settings: `settings/public-page.yml` — `sections`: which sections are published; `rate-limit`: requests per IP

---

Back to the [guide](../GUIDE.md).
