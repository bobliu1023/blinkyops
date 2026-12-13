---
name: blinkyops-apply
description: >-
  Implement an approved engineering change in traceable increments and resume a partially completed task list. 确认开始、按计划实施或继续未完成任务。
license: MIT
---

# Apply a change

Read applicable instructions, the selected plan, baseline behavior, test commands and current diff. Distinguish user edits from planned work. Use the configured change system. In a plain project read `.blinkyops/changes/<id>/` if present. Keep small, explicitly authorized fixes lightweight.

## Entry check

State the target and authorized outcome. If a substantial change has no agreed scope or key behavior is unsettled, surface the smallest decision needed. If implementation is already authorized, proceed. Do not treat a planning discussion as authorization.

## Work loop

1. Choose the next unblocked task and name the requirement and observable result. If resuming, check the current files and last evidence against the plan.
2. Capture a baseline or add a failing test for the intended behavior. Verify the failure has the expected cause. When that is impossible, record why and identify a useful substitute.
3. Implement one coherent slice. Preserve unrelated changes. For shared contracts, account for producers, consumers, persistent data and upgrade order. Respect generated-file ownership and the project's regeneration process.
4. Run the narrow check, inspect the diff and check relevant budgets. On an unexpected failure isolate the cause. If the contract itself must change, return to the decision before widening scope.
5. Check off the task only after its own acceptance criteria pass. Record the exact revision, command, result and artifact location. Keep blocked target checks open. Continue with independent tasks.

## Exit

Review the complete diff for correctness and compatibility. Rebuild and test the final state using project commands. Reconcile impacted documents, list remaining acceptance cases and give a reproducible handoff. Leave archiving, pushes and publication to their separately authorized steps.

Adapted from [OpenSpec](https://github.com/Fission-AI/OpenSpec). [MIT license](LICENSE)
