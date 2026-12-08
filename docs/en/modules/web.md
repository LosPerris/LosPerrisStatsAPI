<a id="web"></a>

### Web (`web`)

Español: [Español](../../es/modules/web.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

HTTP API and web dashboard at `http://<ip>:<port>/dashboard`. The admin api-key is generated automatically the first time.

#### Enable

- Enable: ``modules.web: true`` in `config.yml` or `/lpa modules enable web`
- Settings: `settings/web.yml`

## What it does

- Local HTTP dashboard with an api-key.
- Base for public page, console and heatmap.

## What it does not

- Not public internet hosting by itself (you must expose the port).
- Does not replace a panel like Pterodactyl.

#### Details

HTTP API and web dashboard at `http://<ip>:<port>/dashboard`. The admin api-key is generated automatically the first time.

- Enable: `modules.web: true` in `config.yml` or `/lpa modules enable web` (default: on)
- Needs: the `stats` module
- Settings: `settings/web.yml` — `port / bind-address`: where it listens; `security`: api-key, failed attempts and CORS

---

Back to the [guide](../GUIDE.md).
