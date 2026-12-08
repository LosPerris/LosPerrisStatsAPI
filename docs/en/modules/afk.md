<a id="afk"></a>

### AFK (`afk`)

Español: [Español](../../es/modules/afk.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Marks idle players. While AFK they earn no active hours, milestones or rewards.

#### Enable

- Enable: ``modules.afk: true`` in `config.yml` or `/lpa modules enable afk`
- Settings: `settings/afk.yml`

## What it does

- Detects AFK players from movement/activity.
- Can exclude AFK time from other mechanics (e.g. Extras playtime).
- Exposes AFK state to other core modules.

## What it does not

- Does not kick or punish AFK by itself (unless another system does).
- Does not replace advanced anti-AFK plugins with captchas or screenshots.

#### Details

Marks idle players. While AFK they earn no active hours, milestones or rewards.

- Enable: `modules.afk: true` in `config.yml` or `/lpa modules enable afk` (default: on)
- Settings: `settings/afk.yml` — `timeout`: time without moving before going AFK (for example "5m")

## 6. Milestones

---

Back to the [guide](../GUIDE.md).
