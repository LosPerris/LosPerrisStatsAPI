<a id="milestones"></a>

### Milestones (`milestones`)

Español: [Español](../../es/modules/milestones.md) · Index: [../GUIDE.md](../GUIDE.md)

#### Summary

Messages, effects and rewards when a player reaches a value (for example 100 kills).

#### Enable

- Enable: ``modules.milestones: true`` in `config.yml` or `/lpa modules enable milestones`
- Settings: `settings/milestones.yml`

## What it does

- Rewards crossing a stat threshold (message, effects, rewards).
- Can announce on Discord via webhook.
- Optional rarity gallery.
- Persists unlocked thresholds in the player JSON.

## What it does not

- Does not re-award a saved threshold after reconnect (1.6.2+).
- Is not an event calendar (use Extras calendar).
- Does not dedupe period/season rewards: that is another module.

#### Details

Messages, effects and rewards when a player reaches a value (for example 100 kills).

- Enable: `modules.milestones: true` in `config.yml` or `/lpa modules enable milestones` (default: off)
- Needs: the `stats` module
- Settings: `settings/milestones.yml` — `stats`: the milestones per statistic and their rewards; `sound / firework / title`: effects when reached; `gallery`: achievements gallery
- Achievements gallery (formerly the `achievements` module): every milestone is an achievement with its rarity (% of players who own it, thresholds in `gallery.tiers`); "Achievements" page in `/lpa menu` and on the web, and `%losperrisapi_achievements_obtained|total|percent%`
- List: at the end of `settings/milestones.yml`, below the settings
- Variables: [milestones.md](../variables/milestones.md), [rewards.md](../variables/rewards.md)


## 7. Period leaderboards

---

Back to the [guide](../GUIDE.md).
