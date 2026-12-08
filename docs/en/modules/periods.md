<a id="periods"></a>

### Weekly and monthly tops (`periods`)

Español: [Español](../../es/modules/periods.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Weekly and monthly rankings. When each period closes it announces the winners and hands out rewards.

#### Enable

- Enable: ``modules.periods: true`` in `config.yml` or `/lpa modules enable periods`
- Settings: `config.yml → periods`
- Permissions: `losperris.periods.admin`

#### Commands

| Command |
|---|
| `/lpa period [weekly|monthly]` |
| `/lpa period end <weekly|monthly>` |

## What it does

- Closes daily/weekly/monthly periods and announces podiums.
- Can grant rewards by place and by stat.
- Managed with `/lpa period`.

## What it does not

- A player #1 on several stats may get several reward bundles (one per stat).
- Does not manage long addon seasons (use Extras `seasons`).
- Does not replace the history charts (`history` module).

#### Details

Weekly and monthly rankings. When each period closes it announces the winners and hands out rewards.

- Enable: `modules.periods: true` in `config.yml` or `/lpa modules enable periods` (default: on)
- Needs: the `stats` module
- Settings: `config.yml → periods` — `weekly / monthly`: which periods are active; `rewards`: rewards per rank
- Commands: `/lpa period [weekly|monthly]` (player), `/lpa period end <weekly|monthly>` (admin)
- Permissions: `losperris.periods.admin`
- Variables: [rewards.md](../variables/rewards.md)


## 8. In game

---

Back to the [guide](../GUIDE.md).
