"""Materialize the public implementation repositories at their recorded commits."""

import argparse
import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    lock = json.loads((ROOT / "agent/implementation-lock.json").read_text(encoding="utf-8"))
    args.directory.mkdir(parents=True, exist_ok=True)
    for name, entry in lock["repositories"].items():
        if not re.fullmatch(r"orbit-[a-z]+", name) or not re.fullmatch(r"[0-9a-f]{40}", entry["revision"]):
            raise ValueError(f"Invalid reference repository or revision: {name}")
        local = (args.directory / name).resolve()
        local.mkdir()
        subprocess.run(["git", "init", "--quiet"], cwd=local, check=True)
        subprocess.run(["git", "fetch", "--no-tags", "--depth=1", f"https://github.com/open-orbit/{name}.git", entry["revision"]],
                       cwd=local, check=True)
        subprocess.run(["git", "checkout", "--quiet", "--detach", "FETCH_HEAD"], cwd=local, check=True)


if __name__ == "__main__":
    main()
