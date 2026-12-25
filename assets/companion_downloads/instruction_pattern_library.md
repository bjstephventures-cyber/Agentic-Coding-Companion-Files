# Instruction Pattern Library

Use the smallest pattern that matches the current stage. Replace bracketed text with project-specific facts.

## 1. Explore

> Read `[files/directories]`. Do not edit anything. Explain `[system or behavior]`, identify the source of truth, list relevant files, and name uncertainties. Stop if the requested area depends on credentials, production access, or missing authority.

## 2. Plan

> Using `[approved brief]` and your exploration, propose the smallest reversible plan. For each step, name the behavior, files, test, checkpoint, and rollback. Do not implement. Flag assumptions and request decisions where needed.

## 3. Implement

> Implement only `[approved step]`. You may change `[allowed files]`. Do not `[exclusions]`. Run `[targeted check]`, then `[regression check]`. Show the changed-file summary and exact test result. Stop if `[condition]`.

## 4. Review

> Review the diff against `[brief/spec]`. Do not edit. Check scope, behavior, tests, dependencies, secrets, error handling, and unrelated changes. Cite file and line references. Separate blocking issues from optional improvements.

## 5. Debug

> Reproduce this failure using `[command/input]`. Do not suppress the error. Explain the smallest likely cause, add or identify a failing test, change one cause at a time, and rerun the test. Show before-and-after evidence. Stop if the failure cannot be reproduced.

## 6. Handoff

> Create a handoff containing the outcome, files changed, decisions, commands run, test results, unresolved risks, setup steps, and next authorized task. Do not claim completion where evidence is missing.

## Prompt Assembly Fields

Task:

Context:

Boundary:

Evidence:

Stop condition:

## Usage Rule

For a file-changing agentic task, all five fields should be present. For a simple explanation, use only the fields that materially improve clarity.
