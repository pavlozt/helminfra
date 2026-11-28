#!/usr/bin/env python

from pathlib import Path
import os
import yaml

root = Path(__file__).resolve().parents[1]
repo = os.getenv("GITHUB_REPOSITORY", "pavlozt/helminfra")
charts = sorted(root.glob("charts/*/Chart.yaml"))

rows = [
    "| Chart | Version | App version | Description | vars |",
    "| --- | --- | --- | --- | --- |",
]
for path in charts:
    chart = yaml.safe_load(path.read_text())
    values_path = path.parent / "values.yaml"
    values_link = values_path.relative_to(root).as_posix()

    rows.append(
        f"| `{chart['name']}` | `{chart['version']}` | "
        f"`{chart.get('appVersion', '')}` | {chart.get('description', '')} | "
        f"[values]({values_link}) |"
    )

readme = root / "README.md"
text = readme.read_text()
start_marker = "<!-- chart-packages:start -->"
end_marker = "<!-- chart-packages:end -->"

start = text.index(start_marker) + len(start_marker)
end = text.index(end_marker)
text = text[:start] + "\n" + "\n".join(rows) + "\n" + text[end:]

readme.write_text(text)
