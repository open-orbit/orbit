"""Run repository checks and unit tests."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    commands = (
        ["tools/validate.py"],
        ["tools/validate_ecosystem.py"],
        ["tools/check_agent_contracts.py"],
        ["tools/render_progress.py", "--check"],
        ["-m", "unittest", "discover", "-s", "tests", "-v"],
    )
    results = [
        subprocess.run([sys.executable, *command], cwd=ROOT, check=False)
        for command in commands
    ]
    return int(any(result.returncode != 0 for result in results))


if __name__ == "__main__":
    raise SystemExit(main())
