# Safe Workspace Checklist

Project:
Date:
Owner:

## 1. Environment Classification

- [ ] Practice — synthetic data and disposable environment
- [ ] Internal — limited real work with no production access
- [ ] Production-connected — stop for engineering/security/operations review

Reason for classification:

## 2. Working Boundary

Dedicated project directory:

Agent starts from this directory:

Parent or unrelated directories are out of scope:
- [ ] Confirmed

## 3. Data Boundary

- [ ] Synthetic or properly sanitized data only
- [ ] No customer export
- [ ] No API keys, passwords, tokens, certificates, or private keys
- [ ] No production connection strings
- [ ] No regulated or confidential data

Files removed or replaced:

## 4. Recovery Baseline

Baseline method:
- [ ] Git commit
- [ ] Full timestamped folder copy
- [ ] Other:

Baseline identifier or location:

Preflight commands used:

```text
git status --short
git log --oneline -1
```

Expected result:

## 5. Action Boundary

### Allowed without additional approval

- 
- 
- 

### Ask before doing

- 
- 
- 

### Prohibited

- 
- 
- 

## 6. Stop Conditions

Stop when:

- [ ] Required files or columns do not match the specification
- [ ] A command needs network or credential access
- [ ] A proposed change touches an unapproved file
- [ ] A dependency or license must be added
- [ ] Tests fail for an unrelated reason
- [ ] The task requires production access
- [ ] Other:

## 7. Acceptance Evidence

Required command, comparison, or checklist:

Evidence location:

## Final Preflight

- [ ] Dedicated directory confirmed
- [ ] Sensitive data absent
- [ ] Baseline created
- [ ] Working tree clean
- [ ] Permissions boundary written
- [ ] Stop conditions written
- [ ] Acceptance evidence defined

Status: PASS / REFINE / HOLD
