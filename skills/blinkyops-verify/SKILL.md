---
name: blinkyops-verify
description: >-
  Verify the final revision before claiming completion. Collect build, test, simulation, resource and physical target evidence. 编译验收、回归测试、资源检查和实板验证记录。
license: MIT
---

# Verify the final state

Choose checks from the acceptance criteria and the project's documented commands. A build-only request can end with build evidence. Do not inflate it into a release assessment.

| Level | Evidence | Example failure |
| --- | --- | --- |
| L1 Build | Target, tool versions, build mode, diagnostics, artifact identity and budgets | Wrong target, stale image, section overflow |
| L2 Units | Actual test counts, golden vectors, boundary cases and negative paths | Empty suite or skipped failure case |
| L3 Integration | Real component boundaries, simulation inputs, protocol or UI smoke results | Producer and consumer disagree |
| L4 System | Representative target, fixture, trace, timing, recovery and operating conditions | Deadline missed under load |
| L5 Delivery | Acceptance record, packaged artifacts, digests, upgrade and rollback evidence | Package contains an older build |

## Evidence procedure

1. Identify commit plus any working changes, configuration and exact checks needed for each criterion. Record required versus optional checks and justify exclusions.
2. Use a fresh output directory or verify artifact provenance. Run project commands in their documented directories. Preserve the original exit code through logging. Inspect the first failure, runner summary and actual test count.
3. Confirm artifacts correspond to this run and expected target. Compare sizes to each region's capacity using the same units. Account for reserved space. Check functional results, not just process exit.
4. For timing or control behavior, compare baseline and candidate using the same input, load, measurement window and instrumentation. Record the metric, limit, actual result and raw trace reference. Never operate physical equipment without authorization and a safe test procedure.
5. After a relevant edit repeat affected checks. Keep failures, skips, blocked checks and zero-test runs distinct. An unmet required check prevents full acceptance even if other levels pass.

Use [the evidence record](assets/evidence.md). State precisely what passed, failed or remains unverified. A simulation cannot certify a physical result.

Adapted from [Superpowers](https://github.com/obra/superpowers). [MIT license](LICENSE)
