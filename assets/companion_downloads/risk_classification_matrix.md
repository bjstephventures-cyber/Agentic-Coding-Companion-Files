# Agentic Project Risk-Classification Matrix

This worksheet is a practical project control, not a legal or regulatory standard.

## Score each dimension

| Dimension | 1 — Low | 2 — Moderate | 3 — High | Score |
| --- | --- | --- | --- | --- |
| Impact | Local inconvenience | Shared workflow or limited users | Money, rights, safety, production, or major operations | |
| Reversibility | Fully reversible | Recovery exists but takes coordination | Irreversible or recovery untested | |
| Exposure | Local/disposable | Shared or staging | Public or production | |
| Sensitivity | Synthetic/public data | Internal or confidential data | Credentials, personal, regulated, or highly sensitive data | |
| Uncertainty | Well understood | Some dependencies or unknowns | Current behavior or architecture cannot be competently verified | |

Use the highest single score as the minimum level. Raise the level when combined factors create greater consequence.

## Control levels

| Level | Typical action | Minimum control |
| --- | --- | --- |
| 1 | Local, reversible drafting or testing | Diff review and local checks |
| 2 | Shared repository, dependency, or workflow change | Explicit scope, peer review, tests, rollback |
| 3 | Production, sensitive, or external action | Named owner, protected environment, monitoring, explicit release approval |
| 4 | Irreversible, regulated, safety-critical, or destructive action | Qualified specialist, formal control, tested recovery, no autonomous final authority |

## Decision record

- Task:
- Worst credible outcome:
- Assigned level:
- Agent may:
- Agent may not:
- Required reviewer(s):
- Approval required before:
- Required tests:
- Rollback/recovery:
- Escalation trigger:

