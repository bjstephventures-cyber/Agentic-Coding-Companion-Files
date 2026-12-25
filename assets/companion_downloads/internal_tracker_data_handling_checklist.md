# Internal Tracker Data-Handling Checklist

## Classification

- [ ] List every field the tracker stores.
- [ ] Mark whether each field is public, internal, confidential, regulated, or unknown.
- [ ] Remove fields that are not required for the workflow.
- [ ] Do not use the example with credentials, financial accounts, health records, regulated data, or confidential customer information.

## Storage and Access

- [ ] Identify the exact database path.
- [ ] Identify who can access the computer and folder.
- [ ] Define backup and deletion expectations.
- [ ] Confirm the tool makes no unexpected network requests.

## Behavior and Maintenance

- [ ] Allowed statuses are explicit.
- [ ] Invalid input produces a clear error.
- [ ] Export behavior is tested.
- [ ] Schema and command changes are documented.
- [ ] A qualified reviewer assesses any move beyond local practice use.

## Decision

- [ ] Safe for fictional practice data.
- [ ] Requires revision before internal use.
- [ ] Requires professional security, privacy, or compliance review.
