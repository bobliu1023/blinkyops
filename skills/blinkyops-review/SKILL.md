---
name: blinkyops-review
description: >-
  Review a diff or design for concrete correctness, compatibility, timing, resource and recovery risks. 审查提交、代码差异及高风险工程改动。
license: MIT
---

# Review a change

Scope the review to the requested base and head or working diff. State what you inspected, including untracked additions when relevant. Read the contract and tests, then follow changed behavior into callers and consumers. Keep a review-only request read only.

## Review passes

1. **Correctness.** Trace happy path, boundaries, cancellation, malformed inputs and error recovery. Check whether a test would fail with the old defect.
2. **Contracts.** Compare field layout, units, ranges, defaults, version negotiation, old readers and old persisted state. Look for incompatible partial upgrades.
3. **Runtime.** Where relevant inspect shared-state ownership, interrupt interactions, bounded work, stack margin, queue overflow, allocation failure and deadlines. Identify where measurement is required.
4. **Recovery.** Consider reset during a write, interrupted updates, safe defaults, rollback and loss of diagnostic data. Verify that guard conditions are still exercised.
5. **Delivery.** Compare docs, generated outputs, build configurations, acceptance evidence and release contents. Flag gaps with a concrete consequence.

## Report

Lead with findings in descending severity. For each give file and line, trigger, observable consequence, evidence and the smallest useful fix or test.

- **Critical** — credible unsafe operation, irreversible loss or broken recovery. Stop the affected delivery until resolved.
- **Major** — reproducible functional regression, contract break or unmet required budget.
- **Minor** — bounded defect or a specific coverage gap with limited impact.

Separate verified defects from questions. Drop speculative or style-only complaints. If no defect is supported, say so and identify untested paths. When reviewing your own changes, identify the review as a self-review. After a fix, rerun the relevant check on the new revision.

Adapted from [Superpowers](https://github.com/obra/superpowers). [MIT license](LICENSE)
