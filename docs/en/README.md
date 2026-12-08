# LosPerrisStatsAPI documentation

Español: [../es/README.md](../es/README.md)

## Contents

- [Guide (index)](GUIDE.md): install, folders, permissions and module list.
- [Modules](modules/): **one page per module** (what it does / does not, commands, limits).
- [API reference](API_REFERENCE.md): commands, permissions, placeholders, HTTP API and Java API.
- [Discord bot](DISCORD_SETUP.md)
- [Variables](variables/README.md)
- [Architecture](ARCHITECTURE.md)
- [Changelog](../../CHANGELOG.md)

Extras (quests, portals, sandbox, usage-limits…): [LosPerrisExtras](https://github.com/LosPerris/LosPerrisExtras).

## On the server

The plugin does not copy this documentation to the server. YAML files and `/lpa modules <id>` link to the published GitHub pages (`modules/<id>.md`).

## Maintenance

- `variables/` is regenerated with `mvn test -Ddocs.update=true`.
- Each page exists in ES and EN with the same structure; `ModuleDocsTest` and `BilingualDocsTest` check that.
