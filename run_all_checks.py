#!/usr/bin/env python3
"""Run every check in this package and print one line per project.

Uses only the Python standard library. The Git lab also needs git and bash.
"""

import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent / "assets" / "code_examples"
PYTHON = [sys.executable, "-W", "error::ResourceWarning"]
UNITTEST = PYTHON + ["-m", "unittest", "discover", "-s", "tests"]
CHECKS = [
    ("Contact cleanup", "project_01_contact_cleanup", UNITTEST),
    ("Landing page", "project_landing_page", UNITTEST),
    ("Internal tracker", "project_internal_tracker", UNITTEST),
    ("Safe notes MCP lab", "project_mcp_safe_notes", UNITTEST),
    ("Safe notes client probe", "project_mcp_safe_notes", PYTHON + ["src/client_probe.py"]),
    ("Debugging lab", "project_debugging_regression_lab", [sys.executable, "run_lab_checks.py"]),
]


def main() -> int:
    if sys.version_info < (3, 10):
        print("FAIL: Python 3.10 or later is needed; this is", sys.version.split()[0])
        return 1
    checks = list(CHECKS)
    if os.name != "nt" and shutil.which("bash") and shutil.which("git"):
        checks.append(("Git control lab", "batch_1_control_lab", ["bash", "run_git_control_lab.sh"]))
    else:
        print("SKIP: Git control lab (needs git and bash on Linux or macOS)")
    failed = 0
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    for name, folder, command in checks:
        result = subprocess.run(
            command, cwd=ROOT / folder, env=environment, capture_output=True, text=True
        )
        print("PASS:" if result.returncode == 0 else "FAIL:", name)
        if result.returncode != 0:
            failed += 1
            print(result.stdout + result.stderr)
    print(f"{len(checks) - failed} of {len(checks)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
