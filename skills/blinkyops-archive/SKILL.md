---
name: blinkyops-archive
description: >-
  Archive an accepted engineering change, merge approved deltas once and preserve test history. 确认收尾、归档变更与保留验收证据。
license: MIT
---

# Close an accepted change

Use the project's change system. Identify the exact change, acceptance decision and final revision. When closure has not been authorized, give a readiness summary and stop. If several active changes match, resolve the ambiguity.

## Before moving records

- Compare proposal, tasks, scenarios and implementation. Trace each required scenario to fresh evidence and any explicitly accepted exception. Keep unresolved critical faults and missing mandatory checks visible and open.
- Check whether another change edited the same baseline. Preview the delta. Keep unrelated requirements and examples. Review removals and renames explicitly.
- Verify user documentation and resource records match the delivered behavior. Do not claim target acceptance from host-only evidence.

## Archive safely

1. Record the approval, revision, evidence, outstanding optional items and owners. Preserve original results and links.
2. For OpenSpec, inspect change status and native archive options, use the configured archive procedure and validate the result. Avoid applying a delta twice. Do not silently bypass validation.
3. For plain Markdown, merge accepted changes once into the project's baseline or `.blinkyops/specs/<capability>.md`. Check the destination before moving `.blinkyops/changes/<id>/` to `.blinkyops/archive/YYYY-MM-DD-<id>/`. Never overwrite another record. If resuming after interruption, compare existing contents before continuing.
4. Confirm the archived record and links resolve, the baseline contains each accepted requirement once and the change no longer appears active. Show any remaining diff. If no active record exists, report that and look for a prior archive.

Return the archive location, baseline changes and remaining follow-ups. Archiving grants no release or deployment authority.

Adapted from [OpenSpec](https://github.com/Fission-AI/OpenSpec). [MIT license](LICENSE)
