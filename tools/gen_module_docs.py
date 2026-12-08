# -*- coding: utf-8 -*-
"""One-shot generator: split GUIA/GUIDE into docs/{lang}/modules/<id>.md and rewrite short guides."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MODULES = [
    ("stats", "Estadísticas", "Statistics"),
    ("afk", "AFK", "AFK"),
    ("milestones", "Hitos", "Milestones"),
    ("periods", "Tops semanal y mensual", "Weekly and monthly tops"),
    ("scoreboard", "Scoreboard", "Scoreboard"),
    ("gui", "Menús", "Menus"),
    ("placeholders", "PlaceholderAPI", "PlaceholderAPI"),
    ("web", "Web", "Web"),
    ("public-page", "Página pública", "Public page"),
    ("web-console", "Consola web", "Web console"),
    ("heatmap", "Mapa de actividad", "Activity heatmap"),
    ("history", "Historial", "History"),
    ("backups", "Copias de seguridad", "Backups"),
    ("updates", "Actualizaciones", "Updates"),
    ("discord-webhook", "Webhook de Discord", "Discord webhook"),
    ("discord-bot", "Bot de Discord", "Discord bot"),
]

# Honest can / cannot derived from product behaviour
CAN_CANNOT = {
    "stats": {
        "es": (
            ["Lleva estadísticas configurables (kills, muertes, bloques, tiempo…).",
             "Muestra tops en juego con `/lpa top`.",
             "Permite resetear estadísticas con permiso de admin.",
             "Integra mundos deshabilitados y exclusiones."],
            ["No sustituye plugins de economía ni de protección.",
             "No guarda datos de mods Forge fuera del API Bukkit.",
             "No es un sistema de recompensas (eso son hitos / Extras)."],
        ),
        "en": (
            ["Tracks configurable stats (kills, deaths, blocks, playtime…).",
             "Shows in-game tops with `/lpa top`.",
             "Allows resetting stats with an admin permission.",
             "Supports disabled worlds and exclusions."],
            ["Does not replace economy or protection plugins.",
             "Does not store Forge-mod data outside the Bukkit API.",
             "Is not a reward system (use milestones / Extras)."],
        ),
    },
    "afk": {
        "es": (
            ["Detecta jugadores AFK por movimiento/actividad.",
             "Puede excluir el tiempo AFK de otras mecánicas (p. ej. playtime del addon).",
             "Expone estado AFK a otros módulos del núcleo."],
            ["No expulsa ni sanciona por AFK por sí solo (salvo que lo configure otro sistema).",
             "No sustituye plugins anti-AFK avanzados con captura de pantalla o tests."],
        ),
        "en": (
            ["Detects AFK players from movement/activity.",
             "Can exclude AFK time from other mechanics (e.g. Extras playtime).",
             "Exposes AFK state to other core modules."],
            ["Does not kick or punish AFK by itself (unless another system does).",
             "Does not replace advanced anti-AFK plugins with captchas or screenshots."],
        ),
    },
    "milestones": {
        "es": (
            ["Premia al cruzar umbrales de una estadística (mensaje, efectos, recompensas).",
             "Puede anunciar en Discord vía webhook.",
             "Incluye galería de rareza opcional.",
             "Persiste umbrales conseguidos en el JSON del jugador."],
            ["No vuelve a premiar un umbral ya guardado tras reconectar (1.6.2+).",
             "No es un calendario de eventos (use Extras calendar).",
             "No deduplica recompensas de periods/seasons: eso es otro módulo."],
        ),
        "en": (
            ["Rewards crossing a stat threshold (message, effects, rewards).",
             "Can announce on Discord via webhook.",
             "Optional rarity gallery.",
             "Persists unlocked thresholds in the player JSON."],
            ["Does not re-award a saved threshold after reconnect (1.6.2+).",
             "Is not an event calendar (use Extras calendar).",
             "Does not dedupe period/season rewards: that is another module."],
        ),
    },
    "periods": {
        "es": (
            ["Cierra periodos diario/semanal/mensual y anuncia podios.",
             "Puede dar recompensas por puesto y estadística.",
             "Se administra con `/lpa period`."],
            ["Un jugador #1 en varias stats puede recibir varias recompensas (una por stat).",
             "No gestiona temporadas largas del addon (use `seasons` en Extras).",
             "No sustituye el historial gráfico (módulo `history`)."],
        ),
        "en": (
            ["Closes daily/weekly/monthly periods and announces podiums.",
             "Can grant rewards by place and by stat.",
             "Managed with `/lpa period`."],
            ["A player #1 on several stats may get several reward bundles (one per stat).",
             "Does not manage long addon seasons (use Extras `seasons`).",
             "Does not replace the history charts (`history` module)."],
        ),
    },
    "scoreboard": {
        "es": (
            ["Sidebar configurable con variables del plugin.",
             "Se puede activar/desactivar por jugador con permiso."],
            ["No es un scoreboard de equipos de PvP ni de minijuegos.",
             "No renderiza placeholders de otros plugins salvo vía PlaceholderAPI."],
        ),
        "en": (
            ["Configurable sidebar with plugin variables.",
             "Players can toggle it with permission."],
            ["Not a PvP team or minigame scoreboard.",
             "Does not resolve other plugins' placeholders except via PlaceholderAPI."],
        ),
    },
    "gui": {
        "es": (
            ["Menús de inventario para ver estadísticas.",
             "Permite inspeccionar a otros con permiso."],
            ["No es un menú de tienda ni de kits.",
             "No crea GUIs arbitrarios desde YAML de terceros."],
        ),
        "en": (
            ["Inventory menus to browse stats.",
             "Inspect other players with permission."],
            ["Not a shop or kit menu.",
             "Does not build arbitrary third-party GUIs from YAML."],
        ),
    },
    "placeholders": {
        "es": (
            ["Expone placeholders a PlaceholderAPI.",
             "Sirve para scoreboards y plugins externos."],
            ["No funciona sin PlaceholderAPI instalado.",
             "No define placeholders de LosPerrisExtras (van en el addon)."],
        ),
        "en": (
            ["Exposes placeholders to PlaceholderAPI.",
             "Useful for scoreboards and external plugins."],
            ["Does nothing without PlaceholderAPI installed.",
             "Does not define LosPerrisExtras placeholders (those live in the addon)."],
        ),
    },
    "web": {
        "es": (
            ["Dashboard HTTP local con api-key.",
             "Base para página pública, consola y heatmap."],
            ["No es un hosting público en internet por sí solo (hay que exponer el puerto).",
             "No sustituye un panel tipo Pterodactyl."],
        ),
        "en": (
            ["Local HTTP dashboard with an api-key.",
             "Base for public page, console and heatmap."],
            ["Not public internet hosting by itself (you must expose the port).",
             "Does not replace a panel like Pterodactyl."],
        ),
    },
    "public-page": {
        "es": (
            ["Ranking público sin entrar al dashboard admin."],
            ["No autentica jugadores de Minecraft.",
             "No muestra datos de módulos del addon salvo que el núcleo los exponga."],
        ),
        "en": (
            ["Public ranking without the admin dashboard."],
            ["Does not authenticate Minecraft players.",
             "Does not show addon module data unless the core exposes it."],
        ),
    },
    "web-console": {
        "es": (
            ["Ejecuta comandos de consola filtrados desde la web."],
            ["Es peligroso si la api-key se filtra: use allow/deny estrictos.",
             "No es un terminal interactivo completo."],
        ),
        "en": (
            ["Runs filtered console commands from the web."],
            ["Dangerous if the api-key leaks: keep strict allow/deny lists.",
             "Not a full interactive terminal."],
        ),
    },
    "heatmap": {
        "es": (
            ["Visualiza actividad en el tiempo para el dashboard."],
            ["No es un mapa del mundo in-game.",
             "Depende de que `web` y el historial alimenten datos."],
        ),
        "en": (
            ["Visualizes activity over time on the dashboard."],
            ["Not an in-game world map.",
             "Needs `web` and history data feeding it."],
        ),
    },
    "history": {
        "es": (
            ["Guarda series temporales de estadísticas para gráficos."],
            ["No es un log de chat ni de comandos.",
             "No sustituye backups de `data/`."],
        ),
        "en": (
            ["Stores time series of stats for charts."],
            ["Not a chat or command log.",
             "Does not replace `data/` backups."],
        ),
    },
    "backups": {
        "es": (
            ["Copia periódica de datos del plugin.",
             "Comando admin `/lpa backup`."],
            ["No respalda el mundo entero ni plugins ajenos.",
             "No sustituye backups del hosting."],
        ),
        "en": (
            ["Periodic copies of plugin data.",
             "Admin command `/lpa backup`."],
            ["Does not back up the whole world or other plugins.",
             "Does not replace host-level backups."],
        ),
    },
    "updates": {
        "es": (
            ["Avisa de nuevas versiones del plugin."],
            ["No actualiza el JAR automáticamente.",
             "No gestiona updates de Extras (mirar releases del addon)."],
        ),
        "en": (
            ["Notifies about new plugin versions."],
            ["Does not auto-update the JAR.",
             "Does not manage Extras updates (see the addon releases)."],
        ),
    },
    "discord-webhook": {
        "es": (
            ["Envía embeds a un canal vía webhook (hitos, avisos, addons)."],
            ["No lee mensajes de Discord ni slash commands (eso es `discord-bot`).",
             "Sin URL válida no envía."],
        ),
        "en": (
            ["Sends embeds to a channel via webhook (milestones, notices, addons)."],
            ["Does not read Discord messages or slash commands (that is `discord-bot`).",
             "Sends nothing without a valid URL."],
        ),
    },
    "discord-bot": {
        "es": (
            ["Bot con slash commands, panel y puente opcional.",
             "Puede ejecutar comandos staff filtrados."],
            ["No es un ticket bot ni un bot de música.",
             "Los `custom-commands` de Discord no son comandos in-game de Minecraft."],
        ),
        "en": (
            ["Bot with slash commands, panel and optional bridge.",
             "Can run filtered staff commands."],
            ["Not a ticket bot or music bot.",
             "Discord `custom-commands` are not in-game Minecraft commands."],
        ),
    },
}

SETTINGS = {
    "stats": "config.yml → stats",
    "afk": "settings/afk.yml",
    "milestones": "settings/milestones.yml",
    "periods": "config.yml → periods",
    "scoreboard": "settings/scoreboard.yml",
    "gui": None,
    "placeholders": None,
    "web": "settings/web.yml",
    "public-page": "settings/public-page.yml",
    "web-console": "settings/web-console.yml",
    "heatmap": "settings/heatmap.yml",
    "history": "config.yml → history",
    "backups": "config.yml → backups",
    "updates": "config.yml → updates",
    "discord-webhook": "settings/discord.yml → discord-webhook",
    "discord-bot": "settings/discord.yml → discord-bot",
}

PERMS = {
    "stats": ["losperris.stats.reset"],
    "scoreboard": ["losperris.scoreboard"],
    "gui": ["losperris.inspect", "losperris.gui.admin"],
    "periods": ["losperris.periods.admin"],
    "backups": ["losperris.backups.admin"],
    "updates": ["losperris.updates.notify"],
}


def extract_section(text: str, mid: str) -> str:
    marker = f"(`{mid}`)"
    i = text.find(marker)
    if i < 0:
        return ""
    start = text.rfind("\n### ", 0, i)
    if start < 0:
        start = text.find("### ")
    # include preceding <a id>
    a = text.rfind("<a id=", 0, start if start >= 0 else i)
    if a >= 0 and (start < 0 or a < start):
        start = a
    if start < 0:
        start = 0
    end = text.find("\n<a id=", i + 1)
    if end < 0:
        end = text.find("\n## ", i + 1)
    if end < 0:
        end = len(text)
    return text[start:end].strip()


def bullets(items: list[str]) -> str:
    return "\n".join(f"- {x}" for x in items)


def build_page(lang: str, mid: str, title: str, body: str) -> str:
    es = lang == "es"
    sibling = f"../{'en/modules' if es else 'es/modules'}/{mid}.md"
    sib_label = "English" if es else "Español"
    index = "../GUIA.md" if es else "../GUIDE.md"
    can, cannot = CAN_CANNOT[mid][lang]
    settings = SETTINGS.get(mid)
    perms = PERMS.get(mid, [])

    # Pull activation lines from old body if present, else synthesize
    activate = f"`modules.{mid}: true`"
    lines = [
        f'<a id="{mid}"></a>',
        "",
        f"### {title} (`{mid}`)",
        "",
        f"{sib_label}: [{sib_label}]({sibling}) · " + ("Índice" if es else "Index") + f": [{index}]({index})",
        "",
    ]
    # Keep useful lines from old section (skip duplicate title/anchor)
    cleaned = []
    for line in body.splitlines():
        if line.startswith("<a id=") or line.startswith("### "):
            continue
        cleaned.append(line)
    old = "\n".join(cleaned).strip()

    lines.append("#### " + ("Resumen" if es else "Summary"))
    lines.append("")
    if old:
        # first non-empty paragraph as summary-ish
        lines.append(old.split("\n\n")[0].strip())
    else:
        lines.append(title + ("." if not title.endswith(".") else ""))
    lines.append("")
    lines.append("#### " + ("Activar" if es else "Enable"))
    lines.append("")
    lines.append(f"- " + ("Activar" if es else "Enable") + f": `{activate}` " + ("en `config.yml` o" if es else "in `config.yml` or") + f" `/lpa modules enable {mid}`")
    if settings:
        lines.append(f"- " + ("Ajustes" if es else "Settings") + f": `{settings}`")
    else:
        lines.append(f"- " + ("Ajustes" if es else "Settings") + f": " + ("sin archivo propio" if es else "no dedicated settings file"))
    if perms:
        lines.append(f"- " + ("Permisos" if es else "Permissions") + f": " + ", ".join(f"`{p}`" for p in perms))
    lines.append("")
    lines.append(can_header := ("## Qué sí hace" if es else "## What it does"))
    lines.append("")
    lines.append(bullets(can))
    lines.append("")
    lines.append(cannot_header := ("## Qué no hace" if es else "## What it does not"))
    lines.append("")
    lines.append(bullets(cannot))
    lines.append("")
    lines.append("#### " + ("Detalle" if es else "Details"))
    lines.append("")
    if old:
        lines.append(old)
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(("Volver a la" if es else "Back to the") + f" [{('guía' if es else 'guide')}]({index}).")
    lines.append("")
    return "\n".join(lines)


def short_guide(lang: str) -> str:
    es = lang == "es"
    other = "en/GUIDE.md" if es else "es/GUIA.md"
    other_l = "English" if es else "Español"
    rows = []
    for mid, es_t, en_t in MODULES:
        title = es_t if es else en_t
        rows.append(f"| `{mid}` | {title} | [{title}](modules/{mid}.md) |")
    table = "\n".join(rows)
    if es:
        return f"""# Guía de LosPerrisStatsAPI

{other_l}: [{other_l}](../{other})

Plugin de estadísticas para Paper/Spigot 1.20+. Esta guía es el **índice**: el detalle de cada módulo está en su propia página.

> Misiones, evolución, títulos, portales, sandbox, usage-limits… van en **[LosPerrisExtras](https://github.com/LosPerris/LosPerrisExtras)**.

## 1. Primeros minutos

1. Copie el JAR en `plugins/` y arranque el servidor.
2. Dashboard: `http://<ip>:25908/dashboard` (puerto en `settings/web.yml`).
3. `/lpa modules` · `/lpa help` · active solo lo que use: `/lpa modules enable <módulo>`.

## 2. Dónde está cada cosa

| Ruta | Para qué |
|---|---|
| `config.yml` | Idioma, zona, interruptores `modules.*`, secciones pequeñas del núcleo |
| `settings/<módulo>.yml` | Ajustes de módulos grandes (se crea al activarlos) |
| `lang/` | Textos del juego |
| `data/` | Datos de jugadores |
| `docs/` | Esta documentación (en el repo / GitHub) |

## 3. Permisos (admin)

| Permiso | Para qué |
|---|---|
| `losperris.admin` | Admin general del núcleo |
| `losperris.stats.reset` | Reset de estadísticas |
| `losperris.scoreboard` | Scoreboard |
| `losperris.inspect` | Inspeccionar a otros |
| `losperris.gui.admin` | Admin de menús |
| `losperris.periods.admin` | Periodos |
| `losperris.backups.admin` | Backups |
| `losperris.updates.notify` | Avisos de actualización |
| `losperris.modules` | Listar módulos |
| `losperris.modules.toggle` | Enable/disable módulos |
| `losperris.reload` | Reload |

## 4. Módulos

| Id | Nombre | Página |
|---|---|---|
{table}

## 5. Más documentación

- [API Reference](API_REFERENCE.md)
- [Arquitectura](ARQUITECTURA.md)
- [Discord setup](DISCORD_SETUP.md)
- [Variables](variables/README.md)
"""
    return f"""# LosPerrisStatsAPI Guide

{other_l}: [{other_l}](../{other})

Statistics plugin for Paper/Spigot 1.20+. This guide is the **index**: each module has its own detailed page.

> Quests, evolution, titles, portals, sandbox, usage-limits… live in **[LosPerrisExtras](https://github.com/LosPerris/LosPerrisExtras)**.

## 1. First minutes

1. Put the JAR in `plugins/` and start the server.
2. Dashboard: `http://<ip>:25908/dashboard` (port in `settings/web.yml`).
3. `/lpa modules` · `/lpa help` · enable only what you need: `/lpa modules enable <module>`.

## 2. Where things live

| Path | Purpose |
|---|---|
| `config.yml` | Language, timezone, `modules.*` switches, small core sections |
| `settings/<module>.yml` | Large module settings (created when enabled) |
| `lang/` | In-game texts |
| `data/` | Player data |
| `docs/` | This documentation (in the repo / GitHub) |

## 3. Permissions (admin)

| Permission | Purpose |
|---|---|
| `losperris.admin` | Core admin |
| `losperris.stats.reset` | Reset stats |
| `losperris.scoreboard` | Scoreboard |
| `losperris.inspect` | Inspect others |
| `losperris.gui.admin` | Menu admin |
| `losperris.periods.admin` | Periods |
| `losperris.backups.admin` | Backups |
| `losperris.updates.notify` | Update notices |
| `losperris.modules` | List modules |
| `losperris.modules.toggle` | Enable/disable modules |
| `losperris.reload` | Reload |

## 4. Modules

| Id | Name | Page |
|---|---|---|
{table}

## 5. More docs

- [API Reference](API_REFERENCE.md)
- [Architecture](ARCHITECTURE.md)
- [Discord setup](DISCORD_SETUP.md)
- [Variables](variables/README.md)
"""


def ensure_help_usages(page: str, lang: str, mid: str) -> str:
    """Append help usages from lang yml if missing (simple grep of help.cmd)."""
    # Usages are injected by reading lang file in a second pass below
    return page


def main() -> None:
    for lang, guide_name in (("es", "GUIA.md"), ("en", "GUIDE.md")):
        guide = (ROOT / "docs" / lang / guide_name).read_text(encoding="utf-8")
        out_dir = ROOT / "docs" / lang / "modules"
        out_dir.mkdir(parents=True, exist_ok=True)
        for mid, es_t, en_t in MODULES:
            title = es_t if lang == "es" else en_t
            body = extract_section(guide, mid)
            page = build_page(lang, mid, title, body)
            (out_dir / f"{mid}.md").write_text(page, encoding="utf-8", newline="\n")
            print("wrote", lang, mid)
        (ROOT / "docs" / lang / guide_name).write_text(short_guide(lang), encoding="utf-8", newline="\n")
        print("wrote short", guide_name)

if __name__ == "__main__":
    main()
