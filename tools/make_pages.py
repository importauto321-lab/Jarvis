#!/usr/bin/env python3
"""Make one web page per person from docs/index.html. Run after every change to index.html.

Each page is the same app; ``data-who`` tells app.js to keep that person's settings,
memory, notes and sign-ins apart from everyone else's.
"""

from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
PEOPLE = {"nicole": "Nicole", "keisha": "Keisha"}


def page(who: str, name: str, html: str) -> str:
    for old, new in (
        ('<html lang="en">', f'<html lang="en" data-who="{who}">'),
        ('content="Jarvis">', f'content="{name} Jarvis">'),
        ("<title>Jarvis</title>", f"<title>{name} Jarvis</title>"),
        ("<h1>Jarvis</h1>", f"<h1>{name}'s Jarvis</h1>"),
        ("Hello, I'm Jarvis.", f"Hello {name}, I'm Jarvis."),
    ):
        if html.count(old) != 1:
            raise SystemExit(f"index.html changed: expected exactly one {old!r}")
        html = html.replace(old, new)
    return html


def main() -> None:
    html = (DOCS / "index.html").read_text(encoding="utf-8")
    for who, name in PEOPLE.items():
        (DOCS / f"{who}.html").write_text(page(who, name, html), encoding="utf-8")


if __name__ == "__main__":
    main()
