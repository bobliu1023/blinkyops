---
name: blinkyops-revise
description: >-
  Update an existing change proposal, requirements or implementation tasks after feedback while preserving decision history. 修改已有方案、同步需求与任务、标记失效验证。
license: MIT
---

# Revise an active change

1. Identify the selected change and its latest proposal, design, scenarios, implementation status and evidence. Use the project's native change tools or the existing Markdown records. Resolve ambiguous IDs before writing. Keep a discussion-only request in chat.
2. Explain the requested difference as old behavior → new behavior. Check compatibility, data migration, resource cost, failure modes and rollback. If the revision conflicts with an accepted constraint, show the choice to the user.
3. Preserve stable requirement IDs. Update the affected proposal, design, acceptance cases and task links in one coherent revision. Keep unrelated decisions. Record the reason and the old-to-new mapping for a rename or removal.
4. Find completed tasks or test results that depend on the changed assumption. Retain the old evidence with its revision. Mark only affected items as needing revalidation. Add a migration or regression task where needed.
5. Check references in both directions. Each changed requirement needs a test and each affected task needs a current requirement. Run applicable schema validation. Show the changed decisions and open checks.

For example, a change from drop-newest to drop-oldest affects ordering and may change which data an older client receives. Reopen the ordering test even if the loss-count test still passes. Keep code, accepted baseline and archived records unchanged during replanning.

Adapted from [OpenSpec](https://github.com/Fission-AI/OpenSpec). [MIT license](LICENSE)
