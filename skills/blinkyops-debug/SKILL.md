---
name: blinkyops-debug
description: >-
  Investigate failures or regressions in builds, tests, traces, hardware interactions and timing. Use before patching an unexpected result. 排查故障、编译报错、时序异常和测试回归。
license: MIT
---

# Diagnose before patching

## 1. Reproduce and bound the fault

Capture expected and actual behavior, first relevant diagnostic, revision, build flags, inputs, environment, device state and frequency. Redact credentials and private identifiers. Reduce to a safe reproducer. For intermittent faults report failures per trial and the sampling window. An unreproduced fault stays open.

## 2. Find the first divergence

Compare one known-good case under the same conditions. Trace each boundary in order. For example, compare the produced value, serialized bytes, decoded value and displayed value. Check units, signedness, byte order, synchronization, version and data age. Prefer existing timestamps or counters when new logging could alter timing.

## 3. Test a falsifiable hypothesis

Write one statement of the form “If X causes Y, changing only Z should produce W.” Keep a control case. Use the least invasive observation available and record the result. Reject contradicted explanations. Preserve the original failure evidence.

| Observation | Hypothesis | Single discriminator | Outcome | Next step |
| --- | --- | --- | --- | --- |
| First value after wrap is stale | Reader cached the old index | Compare read index and sequence at wrap | Pending | Capture both on one trace |

After three unsuccessful fix attempts, stop patching and reassess the architecture, assumptions and missing evidence. Report what was ruled out.

## 4. Correct and verify

When authorized to fix, first lock the failure into a regression case, then change the narrowest responsible boundary. Repeat the original reproducer and a neighboring success case. Run relevant regressions. Do not mask a fault with retries, weakened assertions or disabled protection. If a hardware-dependent mechanism is unobserved, label it a hypothesis and specify the required measurement.

Report the first divergence, evidence for the cause, change, regression results and unresolved risk.

Adapted from [Superpowers](https://github.com/obra/superpowers). [MIT license](LICENSE)
