# Code-Review Checklist

Project: ____________________  Revision: ____________________  Reviewer: ____________________

## Scope and intent

- [ ] The change matches the approved brief and acceptance criteria.
- [ ] I can explain the change without relying on the agent’s summary.
- [ ] The diff contains no unrelated files or formatting churn.
- [ ] New dependencies, permissions, network calls, and integrations are disclosed.

## Correctness

- [ ] Happy-path behavior matches explicit examples.
- [ ] Empty, invalid, boundary, and failure inputs are handled intentionally.
- [ ] Error messages and exit behavior are useful and controlled.
- [ ] Data is not silently lost, duplicated, or mutated.
- [ ] Dates, time zones, rounding, sorting, and encoding are reviewed where relevant.

## Security and data

- [ ] No credentials, tokens, keys, or sensitive records appear in code, fixtures, logs, or screenshots.
- [ ] Inputs are validated at the trust boundary.
- [ ] Authorization is checked separately from authentication.
- [ ] Queries, commands, and paths are constructed safely.
- [ ] Permissions are no broader than necessary.

## Maintainability

- [ ] Names and structure make the behavior understandable.
- [ ] Comments explain decisions, not obvious syntax.
- [ ] Public interfaces and configuration changes are documented.
- [ ] Generated files are separated from source files.
- [ ] Known limitations and follow-up work are recorded.

## Evidence

- [ ] Every material acceptance criterion maps to a test or named review method.
- [ ] Regression tests fail on the known-bad version when applicable.
- [ ] Targeted and full regression commands were run.
- [ ] Test revision, command, exit code, and counts are recorded.
- [ ] Skipped and production-only checks are disclosed.

Decision: [ ] Accept  [ ] Revise  [ ] Hold  [ ] Escalate

Reason and remaining uncertainty:

______________________________________________________________________________

