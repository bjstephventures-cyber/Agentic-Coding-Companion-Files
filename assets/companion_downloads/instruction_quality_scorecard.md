# Instruction Quality Scorecard

Instruction being reviewed:

## Five Controls

| Control | Question | Score 0/1 | Notes |
|---|---|---:|---|
| Task | Is the current action explicit? |  |  |
| Context | Are authoritative facts or files named? |  |  |
| Boundary | Are allowed and prohibited actions clear? |  |  |
| Evidence | Is a pass/fail result or inspectable artifact required? |  |  |
| Stop | Does the agent know when to ask rather than improvise? |  |  |

Total: __ / 5

## Stage Integrity

- [ ] Explore instruction does not authorize edits
- [ ] Plan instruction does not authorize implementation
- [ ] Implement instruction names allowed files and tests
- [ ] Review instruction requests evidence and does not silently edit
- [ ] Debug instruction requires reproduction before change
- [ ] Handoff instruction exposes unresolved risks and next authority

## Interpretation

- 5/5: ready for a file-changing agentic task
- 4/5: refine the missing control before execution
- 0–3/5: do not execute; rewrite the instruction

This score measures instruction completeness, not guaranteed agent performance.
