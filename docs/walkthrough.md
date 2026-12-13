# 从一次队列溢出走到验收 · From overflow to acceptance

这是一个虚构的演练，所有数值仅供说明。下表没有记录真实设备的测试结果。

This is a worked example. All limits and observations are illustrative.

## 1. 先对齐行为 · Define behavior

> 队列满时不要阻塞生产者。保留旧数据，记录丢失次数。先给出方案。

Use `blinkyops-plan`. Keep the existing project layout. Without an established format, start with [the worksheet](../skills/blinkyops-plan/assets/change.md).

```text
.blinkyops/changes/count-drops/
├── proposal.md
├── acceptance.md
├── design.md
└── tasks.md
```

| ID | Given | When | Then |
| --- | --- | --- | --- |
| R1 | Queue contains A and has one free slot | Submit B | Reads yield A, B. Loss count stays unchanged. |
| R2 | Queue contains A, B at capacity | Submit C and D | Reads yield A, B. Loss count increases by two. |
| R3 | Queue is full, consumer is paused | Producer attempts a write under peak load | The attempt returns within the approved timing budget. |

先确认计数器上限、复位时机及 R3 的时限。为本例假设团队约定计数器饱和、显式复位，并要求每次写入不超过 20 μs。这些值由工程决定。

Assume a saturating counter, explicit reset and a 20 μs deadline agreed for this example. Confirm actual constraints with the project owner.

## 2. 逐项实现 · Implement and review

> 确认开始。保留现有接口，先覆盖满队列和计数上限。

1. Capture the current read order and loss count with a deterministic host fixture.
2. Implement the smallest change that meets the agreed contract. Add cases for saturation, reset and normal writes after draining.
3. Review concurrent reads of the counter, producer timing and the effects of instrumentation. If a protocol exposes the count, test compatibility with an older reader.
4. Record the exact build and final test commands in the [evidence record](../skills/blinkyops-verify/assets/evidence.md).

如果需求改为“保留最新数据”，用 `blinkyops-revise` 把 R2 的期望改为 C、D，并重新检查并发读取行为。旧的顺序测试不能继续作为新需求的通过依据。

A switch to keeping the newest data changes R2 to C, D. Reopen the ordering and concurrency checks.

## 3. 分开报告证据 · Separate evidence

| ID | Level | Illustrative observation | Status |
| --- | --- | --- | --- |
| R1 | L2 | A, B read back with no drops | Passed |
| R2 | L2 | A, B read back with two drops | Passed |
| R3 | L4 | Target unavailable | Blocked |

**交接示例**　主机已验证顺序与计数。待在指定设备和构建配置下暂停消费者，使队列保持满载，在约定负载下测量写入耗时。记录采集窗口、样本数、测量开销与最大值，逐次对照 20 μs 上限。R3 仍未满足验收条件。

**Handoff**　Use the agreed target and build. Hold the consumer, keep the queue full and measure attempts under the agreed load. Record the window, count, measurement overhead and worst case against the 20 μs example limit. R3 remains open.

## 4. 收尾 · Close

R3 通过后同步文档，确认验收再归档。若用户另外要求发布，用[交付清单](../skills/blinkyops-release/assets/manifest.md)核对制品和回退路径。

Once R3 passes, reconcile the docs and archive after acceptance. If a release is requested, check artifacts and rollback against the manifest.
