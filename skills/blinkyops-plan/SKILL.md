---
name: blinkyops-plan
description: >-
  Plan a substantial feature or interface change with testable requirements, design, rollback and tasks before coding. 新需求、规格提案、设计和任务拆分。
license: MIT
---

# Plan a change

Read the project rules, baseline specifications and active plans first. Reuse a matching change. Ask for a choice only if several fit. A plan-only discussion stays in chat unless the user wants files.

## Produce a reviewable plan

1. Identify the need, users, observable outcome, exclusions and affected peers. Describe today's behavior using a file or measurement. Define the smallest useful slice.
2. Follow the project's established change format. For OpenSpec, use its configured root, schema, instructions and validation. Avoid creating a parallel store. For plain Markdown, choose a unique kebab-case ID under `.blinkyops/changes/`. Use [the planning template](assets/change.md) to populate the four named files. Preserve existing work.
3. Give each requirement a stable ID and classify it as added, modified, removed or renamed. Write concrete Given/When/Then examples. Include a boundary or failure scenario. Replace guesses about limits with a named decision or measurement.
4. Link each requirement to a design choice, an implementation task and a check. Consider timing, peak memory, power loss, compatibility, rollback and observability wherever applicable. Record any evidence that must come from a real system.
5. Check for conflicting requirements, untested cases and tasks without a purpose. Preview what will change and what will stay unchanged. Request the implementation decision if still needed. Do not change application code in this phase.

## Example of an acceptance criterion

R2 covers an overflowing queue. Given a full queue of capacity two containing A and B, when C arrives under the agreed drop-newest policy, then reads return A followed by B and the loss counter increments once. The policy is an example. Confirm the actual project contract before adopting it.

Adapted from [OpenSpec](https://github.com/Fission-AI/OpenSpec). [MIT license](LICENSE)
