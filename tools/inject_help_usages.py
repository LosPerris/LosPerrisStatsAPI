# -*- coding: utf-8 -*-
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

# module -> help.cmd keys
HELP = {
    "stats": ["top", "reset"],
    "gui": ["menu", "view", "admin"],
    "scoreboard": ["sb"],
    "periods": ["period", "period-end"],
    "discord-bot": ["discord"],
    "backups": ["backup"],
}


def load_usages(lang: str) -> dict[str, str]:
    text = (ROOT / "src/main/resources/lang" / f"{lang}.yml").read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"(?m)^    ([a-z0-9-]+):\n      usage: \"([^\"]+)\"", text):
        out[m.group(1)] = m.group(2)
    return out


def main() -> None:
    for lang in ("es", "en"):
        usages = load_usages(lang)
        heading = "#### Comandos" if lang == "es" else "#### Commands"
        for mid, keys in HELP.items():
            path = ROOT / "docs" / lang / "modules" / f"{mid}.md"
            text = path.read_text(encoding="utf-8")
            lines = [heading, "", "| " + ("Comando" if lang == "es" else "Command") + " |", "|---|"]
            for k in keys:
                u = usages.get(k)
                if not u:
                    raise SystemExit(f"missing usage {lang} {k}")
                lines.append(f"| `{u}` |")
            block = "\n".join(lines) + "\n"
            if heading in text:
                # replace existing commands section if any
                text = re.sub(rf"{re.escape(heading)}\n.*?(?=\n## |\n#### |\Z)", block, text, count=1, flags=re.S)
            else:
                # insert before ## Qué / ## What
                text = re.sub(r"\n## (Qué sí hace|What it does)\n", "\n" + block + "\n## \\1\n", text, count=1)
            path.write_text(text, encoding="utf-8", newline="\n")
            print("injected", path)


if __name__ == "__main__":
    main()
