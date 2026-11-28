#!/usr/bin/env python3
"""Generate the human-readable GitHub Pages index from its template and charts."""

from html import escape
import os
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
CHARTS = sorted(ROOT.glob("charts/*/Chart.yaml"))
TEMPLATE = ROOT / "pages" / "index.html.template"
OUTPUT = ROOT / "pages" / "index.html"
START_MARKER = "<!-- charts:start -->"
END_MARKER = "<!-- charts:end -->"


def chart_rows() -> str:
    rows = []
    for chart_path in CHARTS:
        chart = yaml.safe_load(chart_path.read_text(encoding="utf-8")) or {}
        name = str(chart.get("name", chart_path.parent.name))
        version = str(chart.get("version", ""))
        app_version = str(chart.get("appVersion", ""))
        description = str(chart.get("description", ""))
        package = f"{name}-{version}.tgz"

        rows.append(
            "      <tr>\n"
            f'        <td><code>{escape(name)}</code></td>\n'
            f'        <td>{escape(version)}</td>\n'
            f'        <td>{escape(app_version)}</td>\n'
            f'        <td>{escape(description)}</td>\n'
            f'        <td><a href="{escape(package, quote=True)}">Download</a></td>\n'
            "      </tr>"
        )

    if not rows:
        return '      <tr><td colspan="5">No charts published yet.</td></tr>'
    return "\n".join(rows)


def main() -> None:
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(START_MARKER) != 1 or template.count(END_MARKER) != 1:
        raise ValueError(f"Template must contain exactly one {START_MARKER} and {END_MARKER} marker")

    start = template.index(START_MARKER) + len(START_MARKER)
    end = template.index(END_MARKER)
    if start > end:
        raise ValueError("Chart table markers are in the wrong order")

    generated = f"\n{chart_rows()}\n    "
    OUTPUT.write_text(template[:start] + generated + template[end:], encoding="utf-8")
    print(f"Generated {OUTPUT.relative_to(ROOT)} for {os.getenv('GITHUB_REPOSITORY', 'pavlozt/helminfra')}")


if __name__ == "__main__":
    main()

