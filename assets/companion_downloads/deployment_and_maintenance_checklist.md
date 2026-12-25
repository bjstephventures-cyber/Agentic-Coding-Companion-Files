# Deployment and Maintenance Checklist

## Release identity

- [ ] Project, revision, version, and artifact are recorded.
- [ ] Artifact checksum is recorded when appropriate.
- [ ] Target account, environment, and region are explicit.
- [ ] Staging approval is separate from production approval.

## Pre-deployment

- [ ] Acceptance and regression tests passed on the release candidate.
- [ ] Required reviews and protected checks passed.
- [ ] Secrets are environment-scoped and least-privileged.
- [ ] No credentials or sensitive data appear in source or logs.
- [ ] Backup, migration, and recovery requirements are satisfied.
- [ ] Known limitations and maintenance impact are accepted.

## Deployment

- [ ] Exact commands or workflow are reviewed.
- [ ] Account and destination are confirmed immediately before execution.
- [ ] Deployment output and accountable identity are recorded.
- [ ] Deployed revision is verified at the destination.

## Smoke test

- [ ] Health or primary page loads.
- [ ] Critical synthetic user path succeeds.
- [ ] Unauthorized access is rejected where relevant.
- [ ] Logging and monitoring receive expected signals.
- [ ] No new critical errors appear.

## Rollback

- [ ] Known-good version is identified.
- [ ] Rollback authority and command are documented.
- [ ] Data created after release is addressed.
- [ ] Rollback trigger and verification are explicit.

## Maintenance

- Owner:
- Error/user-report review cadence:
- Dependency and security update cadence:
- Backup/restore test cadence:
- Permission and secret review cadence:
- Documentation review trigger:
- Retirement/decommission trigger:

Release decision: [ ] Promote  [ ] Monitor  [ ] Roll back  [ ] Hold

