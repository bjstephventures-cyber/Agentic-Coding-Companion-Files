"""Run the regression lab and enforce fail-then-pass evidence."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
TEST = ROOT / "tests" / "test_status_report.py"


def run(label: str, implementation: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["STATUS_REPORT_IMPL"] = str(implementation)
    command = [sys.executable, str(TEST), "-v"]
    print(f"\n[{label}] {' '.join(command)}")
    result = subprocess.run(command, env=env, text=True, capture_output=True, check=False)
    print(result.stdout, end="")
    print(result.stderr, end="")
    print(f"[{label}] exit_code={result.returncode}")
    return result


def main() -> int:
    starter = run("known-bad starter", ROOT / "starter" / "status_report.py")
    solution = run("corrected solution", ROOT / "solution" / "status_report.py")

    if starter.returncode == 0:
        print("FAIL: the regression suite did not detect the known-bad implementation")
        return 1
    if solution.returncode != 0:
        print("FAIL: the corrected implementation did not pass the regression suite")
        return 1

    print("PASS: known-bad failed and corrected solution passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

