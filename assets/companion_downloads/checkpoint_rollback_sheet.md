# Checkpoint and Rollback Sheet

Project:
Branch or workspace:
Starting checkpoint:
Owner:

## Reversible Change Plan

| Step | Behavior | Allowed Files | Pre-Change Check | Post-Change Check | Checkpoint Message | Rollback Action | Status |
|---:|---|---|---|---|---|---|---|
| 1 |  |  |  |  |  |  | NOT STARTED |
| 2 |  |  |  |  |  |  | NOT STARTED |
| 3 |  |  |  |  |  |  | NOT STARTED |

## Per-Step Review

### Step:

Expected behavior:

Files changed:

Commands run:

```text

```

Diff reviewed:
- [ ] Yes

Unexpected changes:

Targeted test result:

Regression test result:

Decision:
- [ ] Accept and checkpoint
- [ ] Revise and retest
- [ ] Restore named files
- [ ] Hold and escalate

Checkpoint identifier:

## Recovery Safety Check

Before using a restore or reset command:

- [ ] I inspected the diff
- [ ] I know which uncommitted changes will be discarded
- [ ] I copied any work that must be preserved
- [ ] I am operating in a disposable or approved workspace
- [ ] I am restoring named files, not guessing at a broad destructive command

## Batch Completion

- [ ] Every step produced one observable behavior
- [ ] Every step stayed within allowed files
- [ ] Targeted checks passed
- [ ] Regression checks passed
- [ ] Evidence was recorded
- [ ] Working tree is clean or intentionally documented

Status: PASS / REFINE / HOLD
