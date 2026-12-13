---
name: blinkyops-explore
description: >-
  Investigate a proposed change, compare engineering approaches or trace an existing behavior without edits. 只读调研、比较技术方案、定位工程边界。
license: MIT
---

# Explore a decision

Keep this phase read only. Do not scaffold a change, run a state-changing command, or start implementation. Start with the decision the user is trying to make.

1. Read relevant constraints and trace one representative input through its producer, storage, consumer and observable output. Follow conditional builds and defaults. Cite the files and symbols that support the trace.
2. List invariants at the boundaries. For firmware these often include units, endianness, deadlines, concurrency, persisted format, recovery behavior and compatibility with older peers. Select only relevant ones.
3. Distinguish observations from inferences. Identify the cheapest observation that would disprove the leading assumption. Separate facts available on a host from facts requiring a target.
4. Compare viable alternatives including leaving behavior unchanged, using the same criteria for each. Consider complexity, resource cost, reversibility and evidence needed.
5. Recommend a direction and describe what would change the recommendation. Ask only about unresolved decisions that affect the next step.

## Worked example

A stalled reader loses samples. Trace queue ownership and counters before proposing a larger buffer. Compare dropping newest, dropping oldest and applying backpressure against the same latency and loss constraints. If producer timing is fixed, measure worst-case queue occupancy and time to drain. A host test can establish ordering. A measured deadline still requires a representative target.

Return the decision, evidence table, tradeoffs and smallest next experiment. If the user requests planning afterward, carry forward the constraints and unknowns.

Adapted from [OpenSpec](https://github.com/Fission-AI/OpenSpec). [MIT license](LICENSE)
