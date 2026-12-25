#!/usr/bin/env python3
"""Clean a demonstration contact CSV and route invalid rows separately."""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Iterable

REQUIRED_COLUMNS = ("name", "email", "status")
ALLOWED_STATUSES = {"active", "inactive", "pending"}
SIMPLE_EMAIL = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def normalize_name(value: str) -> str:
    """Trim, collapse whitespace, and title-case a demonstration name."""
    return " ".join(value.strip().split()).title()


def normalize_email(value: str) -> str:
    return value.strip().lower()


def normalize_status(value: str) -> str:
    return value.strip().lower()


def validate_row(row: dict[str, str]) -> tuple[dict[str, str], list[str]]:
    cleaned = {
        "name": normalize_name(row.get("name", "")),
        "email": normalize_email(row.get("email", "")),
        "status": normalize_status(row.get("status", "")),
    }
    reasons: list[str] = []
    if not cleaned["name"]:
        reasons.append("missing name")
    if not SIMPLE_EMAIL.fullmatch(cleaned["email"]):
        reasons.append("invalid email format")
    if cleaned["status"] not in ALLOWED_STATUSES:
        reasons.append("unsupported status")
    return cleaned, reasons


def clean_contacts(rows: Iterable[dict[str, str]]) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    cleaned_rows: list[dict[str, str]] = []
    rejected_rows: list[dict[str, str]] = []
    for row_number, row in enumerate(rows, start=2):
        cleaned, reasons = validate_row(row)
        if reasons:
            rejected_rows.append({
                "row_number": str(row_number),
                **cleaned,
                "reason": "; ".join(reasons),
            })
        else:
            cleaned_rows.append(cleaned)
    return cleaned_rows, rejected_rows


def read_rows(input_path: Path) -> list[dict[str, str]]:
    with input_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = tuple(reader.fieldnames or ())
        missing = [column for column in REQUIRED_COLUMNS if column not in fieldnames]
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(missing)}")
        return list(reader)


def write_rows(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run(input_path: Path, cleaned_path: Path, rejected_path: Path) -> tuple[int, int, int]:
    rows = read_rows(input_path)
    cleaned, rejected = clean_contacts(rows)
    write_rows(cleaned_path, list(REQUIRED_COLUMNS), cleaned)
    write_rows(rejected_path, ["row_number", *REQUIRED_COLUMNS, "reason"], rejected)
    return len(rows), len(cleaned), len(rejected)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("cleaned_csv", type=Path)
    parser.add_argument("rejected_csv", type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        total, cleaned, rejected = run(args.input_csv, args.cleaned_csv, args.rejected_csv)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(f"Processed {total} rows: {cleaned} cleaned, {rejected} rejected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
