"""Known-bad implementation for the Chapter 14–15 regression lab."""

from __future__ import annotations

VALID_STATUSES = {"todo", "in_progress", "blocked", "done"}


def summarize(tasks: list[dict[str, str]]) -> dict[str, float | int]:
    """Return task counts and a percentage completed.

    This starter contains an intentional denominator defect. Do not use it as
    the solution implementation.
    """
    for task in tasks:
        status = task.get("status")
        if status not in VALID_STATUSES:
            raise ValueError(f"unknown status: {status!r}")

    completed = sum(task["status"] == "done" for task in tasks)
    blocked = sum(task["status"] == "blocked" for task in tasks)

    # Intentional bug: blocked work is excluded from the denominator.
    denominator = len(tasks) - blocked
    completion_rate = 0.0 if denominator == 0 else round(completed / denominator * 100, 1)

    return {
        "total": len(tasks),
        "completed": completed,
        "blocked": blocked,
        "completion_rate": completion_rate,
    }

