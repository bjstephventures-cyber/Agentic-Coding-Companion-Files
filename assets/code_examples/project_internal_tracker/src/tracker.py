from __future__ import annotations

import argparse
import contextlib
import csv
import sqlite3
import sys
from pathlib import Path
from typing import Sequence

STATUSES = ("planned", "active", "blocked", "done")
SCHEMA = """
CREATE TABLE IF NOT EXISTS work_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    owner TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('planned', 'active', 'blocked', 'done')),
    notes TEXT NOT NULL DEFAULT ''
)
"""


def connect(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


def require_database(db_path: Path) -> None:
    if not db_path.exists():
        raise FileNotFoundError(f"Database does not exist: {db_path}. Run init first.")


def init_database(db_path: Path) -> None:
    with contextlib.closing(connect(db_path)) as connection, connection:
        connection.execute(SCHEMA)


def add_item(db_path: Path, title: str, owner: str, status: str, notes: str) -> int:
    require_database(db_path)
    with contextlib.closing(connect(db_path)) as connection, connection:
        cursor = connection.execute(
            "INSERT INTO work_items (title, owner, status, notes) VALUES (?, ?, ?, ?)",
            (title.strip(), owner.strip(), status, notes.strip()),
        )
        return int(cursor.lastrowid)


def list_items(db_path: Path) -> list[sqlite3.Row]:
    require_database(db_path)
    with contextlib.closing(connect(db_path)) as connection, connection:
        return list(connection.execute(
            "SELECT id, title, owner, status, notes FROM work_items ORDER BY id"
        ))


def update_item(db_path: Path, item_id: int, status: str) -> None:
    require_database(db_path)
    with contextlib.closing(connect(db_path)) as connection, connection:
        cursor = connection.execute(
            "UPDATE work_items SET status = ? WHERE id = ?",
            (status, item_id),
        )
        if cursor.rowcount != 1:
            raise LookupError(f"Work item not found: {item_id}")


def export_items(db_path: Path, output_path: Path) -> int:
    rows = list_items(db_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "title", "owner", "status", "notes"])
        for row in rows:
            writer.writerow([row["id"], row["title"], row["owner"], row["status"], row["notes"]])
    return len(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Track non-sensitive work items in a local SQLite database.")
    parser.add_argument("--db", required=True, type=Path, help="Path to the local SQLite database file.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init", help="Create the database schema.")

    add = subparsers.add_parser("add", help="Add a work item.")
    add.add_argument("--title", required=True)
    add.add_argument("--owner", required=True)
    add.add_argument("--status", choices=STATUSES, default="planned")
    add.add_argument("--notes", default="")

    subparsers.add_parser("list", help="List work items.")

    update = subparsers.add_parser("update", help="Update one work item's status.")
    update.add_argument("--id", required=True, type=int)
    update.add_argument("--status", required=True, choices=STATUSES)

    export = subparsers.add_parser("export", help="Export work items to CSV.")
    export.add_argument("--output", required=True, type=Path)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "init":
            init_database(args.db)
            print(f"Initialized {args.db}")
        elif args.command == "add":
            item_id = add_item(args.db, args.title, args.owner, args.status, args.notes)
            print(f"Added work item {item_id}")
        elif args.command == "list":
            for row in list_items(args.db):
                print(f"{row['id']}\t{row['status']}\t{row['owner']}\t{row['title']}")
        elif args.command == "update":
            update_item(args.db, args.id, args.status)
            print(f"Updated work item {args.id} to {args.status}")
        elif args.command == "export":
            count = export_items(args.db, args.output)
            print(f"Exported {count} work item(s) to {args.output}")
        else:
            raise RuntimeError(f"Unsupported command: {args.command}")
        return 0
    except (FileNotFoundError, LookupError, sqlite3.Error, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
