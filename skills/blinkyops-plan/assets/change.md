# Planning worksheet

Use these four sections as separate Markdown files when the project has no existing template. Replace examples with real constraints and keep stable IDs.

## proposal.md

- Change ID, owner and decision state
- Problem, observed behavior and affected users
- Intended outcome and explicit exclusions
- Compatibility and migration impact
- Pending decisions and approval record

## acceptance.md

### R1 — Observable behavior

- Type — added, modified, removed or renamed
- Given — initial state, data and conditions
- When — one event or action
- Then — measurable result including units or tolerance
- Boundary or fault case
- Evidence required and acceptance owner

## design.md

- Baseline and supporting references
- Options evaluated against the same constraints
- Chosen approach, changed interfaces and invariants
- Resource budget, failure handling and recovery
- Rollout order, rollback trigger and method

## tasks.md

- [ ] T1 · R1 · Capture baseline and reproduce the case
- [ ] T2 · R1 · Implement the slice and boundary checks
- [ ] T3 · R1 · Verify the result and link the evidence
- [ ] T4 · R1 · Review the diff and reconcile documentation

Record dependencies, open risks and work requiring a target separately.
