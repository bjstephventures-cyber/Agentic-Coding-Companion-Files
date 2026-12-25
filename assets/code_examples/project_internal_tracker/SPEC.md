# Project Specification — Local Internal Tracker

## User

A small team needs a local practice tool for tracking a few non-sensitive work items.

## Outcome

A command-line tool that creates a local database, adds items, lists items, updates status, and exports a CSV file.

## Required behavior

- Explicit database path supplied with `--db`.
- Commands: `init`, `add`, `list`, `update`, and `export`.
- Required title and owner for new items.
- Allowed statuses: `planned`, `active`, `blocked`, and `done`.
- Parameterized SQL statements.
- Deterministic ordering by item ID.
- CSV export with a stable header.
- No network access or external packages.
- Clear errors for missing database, invalid status, and missing item.

## Excluded

- Authentication or multi-user access.
- Cloud synchronization.
- Attachments or secrets.
- Production deployment.
- Regulated or confidential data.

## Acceptance

1. Unit and CLI workflow tests pass.
2. Input validation rejects unsupported status values.
3. Database and export files are created only at the requested paths.
4. A human reviews data classification and deployment risk before adapting the example.
