# Deterministic Debugging and Regression Lab

This lab supports Chapters 14–16. It demonstrates the required evidence sequence:

1. the same suite fails against a known-bad implementation;
2. the failure identifies a completion-rate defect;
3. the suite passes against the corrected implementation.

## Run

From this directory:

```bash
python3 run_lab_checks.py
```

Expected final line:

```text
PASS: known-bad failed and corrected solution passed
```

The known-bad run should report one failure and three passes. The solution run should report four passes.

## Cleanup

None needed. The lab writes no application data.

## Learning objective

The starter excludes blocked tasks from the denominator. With one completed, one in-progress, and one blocked task, it reports 50.0% instead of 33.3%. The regression test calculates the expected result independently and catches the defect.

The lab uses only the Python standard library, performs no network access, reads no credentials, and writes no application data.
