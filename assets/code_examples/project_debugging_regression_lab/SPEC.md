# Debugging and Regression Lab Specification

Status: TESTED

## Reader outcome

Demonstrate that a useful regression test fails against a known-bad calculation and passes against the corrected implementation.

## Required behavior

- Accept a list of task dictionaries with controlled status values.
- Return total, completed, blocked, and completion-rate fields.
- Calculate completion rate using all tasks as the denominator.
- Return 0.0 percent for an empty collection.
- Reject an unknown status.
- Preserve the input collection.

## Intentional defect

The starter excludes blocked tasks from the denominator. With one done, one in-progress, and one blocked task, it returns 50.0 percent instead of 33.3 percent.

## Evidence requirement

The same four-test suite must:

1. fail against the starter for the mixed-status regression;
2. pass against the corrected solution;
3. cause the evidence runner to exit zero only when both conditions are true.

## Safety boundaries

- Python standard library only.
- Synthetic fixture only.
- No network, credentials, shell execution, external service, or production data.
- No application-data writes.
- Runtime caches are excluded from the package.

