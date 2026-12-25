from __future__ import annotations

import csv
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "src"))

from clean_contacts import normalize_email, normalize_name, run, validate_row  # noqa: E402


class ContactCleanupTests(unittest.TestCase):
    def test_normalization(self) -> None:
        self.assertEqual(normalize_name("  ada   lovelace "), "Ada Lovelace")
        self.assertEqual(normalize_email(" ADA@EXAMPLE.COM "), "ada@example.com")

    def test_valid_row(self) -> None:
        cleaned, reasons = validate_row({
            "name": "  grace hopper ",
            "email": " GRACE@EXAMPLE.COM ",
            "status": " ACTIVE ",
        })
        self.assertEqual(reasons, [])
        self.assertEqual(cleaned, {
            "name": "Grace Hopper",
            "email": "grace@example.com",
            "status": "active",
        })

    def test_invalid_row_reports_multiple_reasons(self) -> None:
        cleaned, reasons = validate_row({"name": "", "email": "bad", "status": "unknown"})
        self.assertEqual(cleaned["email"], "bad")
        self.assertEqual(reasons, ["missing name", "invalid email format", "unsupported status"])

    def test_end_to_end_matches_fixtures_and_preserves_input(self) -> None:
        input_path = PROJECT / "fixtures" / "input_contacts.csv"
        before = hashlib.sha256(input_path.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as tmp:
            cleaned_path = Path(tmp) / "cleaned.csv"
            rejected_path = Path(tmp) / "rejected.csv"
            self.assertEqual(run(input_path, cleaned_path, rejected_path), (5, 3, 2))
            self.assertEqual(
                cleaned_path.read_text(encoding="utf-8"),
                (PROJECT / "fixtures" / "expected_cleaned.csv").read_text(encoding="utf-8"),
            )
            self.assertEqual(
                rejected_path.read_text(encoding="utf-8"),
                (PROJECT / "fixtures" / "expected_rejected.csv").read_text(encoding="utf-8"),
            )
        after = hashlib.sha256(input_path.read_bytes()).hexdigest()
        self.assertEqual(before, after)

    def test_missing_columns_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.csv"
            bad.write_text("name,email\nAda,ada@example.com\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Missing required columns: status"):
                run(bad, Path(tmp) / "cleaned.csv", Path(tmp) / "rejected.csv")


if __name__ == "__main__":
    unittest.main()
