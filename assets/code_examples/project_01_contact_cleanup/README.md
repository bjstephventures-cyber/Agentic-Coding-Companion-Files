# Contact-Data Cleanup Utility

A standard-library Python teaching project used to validate the book’s brief → context → plan → build → test → document workflow.

## Requirements

- Python 3.10 or newer recommended.
- No third-party packages.

## Run

```bash
python3 src/clean_contacts.py \
  fixtures/input_contacts.csv \
  output/cleaned_contacts.csv \
  output/rejected_contacts.csv
```

Expected terminal result:

```text
Processed 5 rows: 3 cleaned, 2 rejected.
```

## Test

```bash
python3 -m unittest discover -s tests -v
```

## Verify Outputs

```bash
diff -u fixtures/expected_cleaned.csv output/cleaned_contacts.csv
diff -u fixtures/expected_rejected.csv output/rejected_contacts.csv
```

No output from `diff` means the files match.

## Cleanup

Delete files in `output/`. The input fixture remains unchanged.

## Limits

The email check is intentionally narrow for a deterministic beginner example. It is not a complete international email-address validator. Name title-casing is also a demonstration rule and can be inappropriate for real names. Real data-cleanup systems need domain-specific review, privacy controls, and reversible change records.
