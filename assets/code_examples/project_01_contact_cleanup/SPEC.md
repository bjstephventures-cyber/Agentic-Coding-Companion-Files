# Contact-Data Cleanup Utility — Specification

Project ID: P4-CODE-01
Status: TESTED

## Outcome

Read a CSV containing `name`, `email`, and `status`; write a cleaned CSV and a rejected-row CSV without modifying the input.

## Cleaning Rules

- Trim surrounding whitespace.
- Collapse repeated internal spaces in names and title-case the demonstration names.
- Lowercase email addresses.
- Accept statuses `active`, `inactive`, or `pending`, case-insensitively.
- Reject a row when name is empty, email does not pass the project’s intentionally simple validation, or status is unsupported.
- Include the original row number and rejection reason in the rejected file.

## Boundaries

- Python standard library only.
- No network calls.
- No credentials or real personal information.
- Input is never modified in place.
- This is a teaching example, not a complete RFC email validator or production data-governance system.

## Acceptance Criteria

1. CLI accepts input, cleaned-output, and rejected-output paths.
2. Missing required columns produce a clear error and nonzero exit.
3. Valid rows are normalized deterministically.
4. Invalid rows are routed with reasons.
5. Unit and end-to-end tests pass.
6. Generated files exactly match expected fixtures.
