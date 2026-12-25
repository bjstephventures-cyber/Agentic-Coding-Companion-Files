"""Tests shared by the known-bad starter and corrected solution."""

from __future__ import annotations

import copy
import importlib.util
import os
from pathlib import Path
import unittest


def load_implementation():
    implementation = os.environ.get("STATUS_REPORT_IMPL")
    if not implementation:
        raise RuntimeError("STATUS_REPORT_IMPL must point to status_report.py")
    path = Path(implementation).resolve()
    spec = importlib.util.spec_from_file_location("status_report_under_test", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load implementation: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


status_report = load_implementation()


class StatusReportTests(unittest.TestCase):
    def test_mixed_statuses_use_all_tasks_as_denominator(self):
        tasks = [
            {"title": "Draft", "status": "done"},
            {"title": "Review", "status": "in_progress"},
            {"title": "Approve", "status": "blocked"},
        ]
        self.assertEqual(
            status_report.summarize(tasks),
            {"total": 3, "completed": 1, "blocked": 1, "completion_rate": 33.3},
        )

    def test_empty_collection_is_zero_percent(self):
        self.assertEqual(
            status_report.summarize([]),
            {"total": 0, "completed": 0, "blocked": 0, "completion_rate": 0.0},
        )

    def test_unknown_status_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown status"):
            status_report.summarize([{"title": "Mystery", "status": "unknown"}])

    def test_input_is_not_mutated(self):
        tasks = [{"title": "Draft", "status": "done"}]
        before = copy.deepcopy(tasks)
        status_report.summarize(tasks)
        self.assertEqual(tasks, before)


if __name__ == "__main__":
    unittest.main()

