<a id="web-console"></a>

### Web console (`web-console`)

Español: [Español](../../es/modules/web-console.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Live server console inside the dashboard, admins only, with filtered commands.

#### Enable

- Enable: ``modules.web-console: true`` in `config.yml` or `/lpa modules enable web-console`
- Settings: `settings/web-console.yml`

## What it does

- Runs filtered console commands from the web.

## What it does not

- Dangerous if the api-key leaks: keep strict allow/deny lists.
- Not a full interactive terminal.

#### Details

Live server console inside the dashboard, admins only, with filtered commands.

- Enable: `modules.web-console: true` in `config.yml` or `/lpa modules enable web-console` (default: on)
- Needs: the `web` module
- Settings: `settings/web-console.yml` — `allow / deny`: which commands are allowed; `hide-ips`: hide IPs in the log

---

Back to the [guide](../GUIDE.md).
