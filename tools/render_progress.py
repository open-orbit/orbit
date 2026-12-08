"""Generate the README milestone list and progress graphic from progress.json."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- progress:start -->"
END = "<!-- progress:end -->"


def outputs():
    data = json.loads((ROOT / "progress.json").read_text())
    items = data["milestones"]
    labels = {"planned": "Remaining", "in-review": "In review", "done": "Completed milestones"}
    if not items or len({item["id"] for item in items}) != len(items):
        raise ValueError("Milestone IDs must be unique and the list must not be empty.")
    for item in items:
        if item["status"] not in labels or not (ROOT / item["reference"]).is_file():
            raise ValueError(f"Invalid milestone status or reference: {item['id']}")
    total = len(items)
    done = sum(item["status"] == "done" for item in items)
    fraction = f"{done} of {total} milestones complete"
    file = ROOT / "docs/figures/progress.svg"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="112" viewBox="0 0 900 112" role="img" aria-labelledby="title">
<title id="title">{fraction}</title>
<rect width="900" height="112" rx="15" fill="#102638"/>
<g font-family="system-ui, sans-serif">
<text x="25" y="37" fill="#effbf9" font-size="24" font-weight="650">{fraction}</text>
<rect x="25" y="55" width="850" height="15" rx="7.5" fill="#375466"/>
<rect x="25" y="55" width="{850 * done / total:g}" height="15" rx="7.5" fill="#59e7d0"/>
<text x="25" y="94" fill="#c7dce4" font-size="15">Tracked delivery milestones · See the roadmap for scope and dependencies</text>
</g>
</svg>
'''
    lines = [f"![{fraction}](docs/figures/progress.svg)", ""]
    for state, label in labels.items():
        entries = [f"- [{item['title']}]({item['reference']})" for item in items if item["status"] == state]
        if entries and state == "done":
            lines += ["<details>", f"<summary>{label}</summary>", "", *entries, "", "</details>", ""]
        elif entries:
            lines += [f"**{label}**", "", *entries, ""]
    readme = ROOT / "README.md"
    before, remainder = readme.read_text().split(START, 1)
    _, after = remainder.split(END, 1)
    return {file: svg, readme: before + START + "\n\n" + "\n".join(lines) + "\n" + END + after}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, content in outputs().items():
        if args.check:
            if not path.is_file() or path.read_text() != content:
                raise SystemExit(f"Regenerate {path.relative_to(ROOT)} with python tools/render_progress.py.")
        else:
            path.write_text(content)


if __name__ == "__main__":
    main()
