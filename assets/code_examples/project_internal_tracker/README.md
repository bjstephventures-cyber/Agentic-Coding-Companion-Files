# Local Internal Tracker

A dependency-free command-line tracker used by Chapter 10. It stores fictional work items in a local SQLite database.

## Safety boundary

Use this example only with non-sensitive practice data. Do not store credentials, protected health information, financial account data, regulated records, or confidential customer information without qualified design and security review.

## Commands

```bash
cd assets/code_examples/project_internal_tracker
python3 src/tracker.py --db output/tracker.db init
python3 src/tracker.py --db output/tracker.db add --title "Review intake form" --owner "Jordan" --status planned
python3 src/tracker.py --db output/tracker.db list
python3 src/tracker.py --db output/tracker.db update --id 1 --status done
python3 src/tracker.py --db output/tracker.db export --output output/items.csv
```

## Cleanup

Delete `output/tracker.db` and `output/items.csv`. The next `init` creates a new, empty database.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The application uses only Python standard-library modules and makes no network requests.
