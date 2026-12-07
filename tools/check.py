"""Run the repository validator and its tests."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    validation = subprocess.run([sys.executable, "tools/validate.py"], cwd=ROOT, check=False)
    tests = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=ROOT,
        check=False,
    )
    return int(validation.returncode != 0 or tests.returncode != 0)


if __name__ == "__main__":
    raise SystemExit(main())
