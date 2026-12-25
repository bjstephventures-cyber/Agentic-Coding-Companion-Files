from __future__ import annotations

import csv
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "src" / "tracker.py"
SPEC = importlib.util.spec_from_file_location("tracker", MODULE_PATH)
assert SPEC and SPEC.loader
tracker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tracker)


class TrackerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.db = self.root / "tracker.db"
        tracker.init_database(self.db)

    def tearDown(self) -> None:
        self.tempdir.cleanup()

    def test_init_creates_database(self) -> None:
        self.assertTrue(self.db.exists())

    def test_add_and_list_item(self) -> None:
        item_id = tracker.add_item(self.db, "Review intake", "Jordan", "planned", "")
        rows = tracker.list_items(self.db)
        self.assertEqual(item_id, 1)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["title"], "Review intake")

    def test_update_status(self) -> None:
        item_id = tracker.add_item(self.db, "Review intake", "Jordan", "planned", "")
        tracker.update_item(self.db, item_id, "done")
        self.assertEqual(tracker.list_items(self.db)[0]["status"], "done")

    def test_missing_item_raises(self) -> None:
        with self.assertRaises(LookupError):
            tracker.update_item(self.db, 999, "done")

    def test_export_csv(self) -> None:
        tracker.add_item(self.db, "Review intake", "Jordan", "active", "Check required fields")
        output = self.root / "items.csv"
        count = tracker.export_items(self.db, output)
        self.assertEqual(count, 1)
        with output.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(rows[0]["owner"], "Jordan")
        self.assertEqual(rows[0]["status"], "active")

    def test_cli_workflow(self) -> None:
        cli_db = self.root / "cli.db"
        commands = [
            ["--db", str(cli_db), "init"],
            ["--db", str(cli_db), "add", "--title", "Prepare brief", "--owner", "Morgan"],
            ["--db", str(cli_db), "update", "--id", "1", "--status", "done"],
            ["--db", str(cli_db), "list"],
        ]
        outputs = []
        for args in commands:
            result = subprocess.run(
                [sys.executable, str(MODULE_PATH), *args],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            outputs.append(result.stdout)
        self.assertIn("done\tMorgan\tPrepare brief", outputs[-1])


if __name__ == "__main__":
    unittest.main()
