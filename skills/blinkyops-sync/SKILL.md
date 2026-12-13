---
name: blinkyops-sync
description: >-
  Reconcile changed behavior, docs, examples, contracts and specification deltas with evidence. 同步文档、规格差异和资源记录，检查跨层一致性。
license: MIT
---

# Synchronize specifications and documentation

Establish the source of truth for each interface, measurement and release note. Identify the active change, accepted baseline, current diff and evidence. Preview only when asked for a review. Keep proposed and accepted behavior distinct.

1. Build a matrix of requirement ID, previous contract, new behavior, affected consumers, test reference and documentation location. Include generated schemas, examples, units, defaults, compatibility and capacity tables where relevant.
2. Update authorized working documentation from the source. For generated materials, run the documented generator and its consistency check. Never edit generated files by hand when the source is available.
3. Use a fresh artifact for measured sizes and timings. State build mode, units, target, revision and measurement method. For unmeasured values use an explicit pending entry. Keep historical results dated.
4. Compare each proposed delta against the accepted baseline. Preview additions, full modified behavior, renames and removals. Preserve unaffected scenarios. A missing entry alone is not evidence of removal.
5. Merge into a baseline only when that transition is authorized. Use the existing schema or native synchronization command if configured. Resolve conflicting edits before writing. When a delta is already applied, skip it. Recheck references and validate the result.

For a unit change, trace the encoded value, decoder, labels, sample data and expected numbers through one end-to-end example. Report changed files, evidence, remaining disagreements and any pending acceptance. Keep the active change in place until archive is requested.

Adapted from [OpenSpec](https://github.com/Fission-AI/OpenSpec). [MIT license](LICENSE)
