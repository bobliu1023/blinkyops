# BlinkyOps

**点灯之后，才是工程。** · [English](README_EN.md) · [工作流示例](docs/walkthrough.md) · [MIT](LICENSE)

BlinkyOps 是一套面向嵌入式开发的 Agent Skills。它让 AI 助手把一句需求拆成可验收的行为、实现任务和验证记录。你可以从一个故障开始，也可以从规划一直走到发布。工作流不绑定芯片、操作系统或构建工具。

## 一行安装

在目标工程根目录使用 [Skills CLI](https://github.com/vercel-labs/skills)。需要 Git 和带有 npx 的 Node.js。下面的命令把全部 11 个技能安装到当前工程的 Codex 技能目录。

```bash
npx --yes skills@1.10.1 add https://github.com/bobliu1023/blinkyops -a codex --skill "*" -y
```

命令会跳过安装确认。如需自行选择技能和客户端，使用交互式安装。

```bash
npx skills add bobliu1023/blinkyops
```

| 需求 | 操作 |
| --- | --- |
| Claude Code 或 Cursor | 把第一条命令里的 `codex` 换成 `claude-code` 或 `cursor` |
| 只安装一个技能 | 把 `--skill "*"` 换成 `--skill blinkyops-debug` |
| 安装前查看列表 | `npx skills@1.10.1 add bobliu1023/blinkyops --list` |
| 检查当前工程 | `npx skills@1.10.1 list -a codex` |

也可以直接把这句话发给支持技能安装的 AI 助手。

> 请将 https://github.com/bobliu1023/blinkyops 中的全部 BlinkyOps 技能安装到当前项目，保留已有的工程规则，并核对安装清单。

安装后重新打开会话。Codex 和 Cursor 使用 `.agents/skills/`，Claude Code 使用 `.claude/skills/`。CLI 可能写入 `skills-lock.json`。技能本身是 Markdown，运行项目测试仍需该工程自己的工具链。

## 第一次使用

在 Codex 中可以用 `$blinkyops` 明确点名入口技能，也可以直接描述任务。不同客户端的自动识别能力有所不同。

> $blinkyops 初始化这个工程。先列出构建入口、测试命令、资源限制和哪些验证需要设备。只展示草案。

助手会读取工程现有规则并列出依据。确认后可把结果保存为[工程地图](skills/blinkyops/assets/project.md)。已有的 `AGENTS.md` 和 OpenSpec 目录继续使用。普通 Markdown 项目无需安装 OpenSpec。

> 为采样队列增加溢出计数，先写方案。队列满时保留旧数据，禁止阻塞采样。

例如，容量为 2 的队列已有 A 和 B。再写入 C 后，读取顺序应当仍为 A、B，丢失计数增加一次。主机测试能检查顺序和计数，最坏执行时间还需要在目标设备上测量。

[查看完整示例与验收记录](docs/walkthrough.md)

## 工作流

```mermaid
flowchart LR
    A[需求] --> B[调研和提案]
    B --> C{确认实施}
    C -->|调整| B
    C -->|同意| D[按任务实现]
    D --> E[审查和验证]
    E -->|失败| F[定位根因]
    F --> D
    E -->|通过| G[同步文档]
    G --> H[验收归档]
    H --> I[按需确认发布]
```

小修复可以直接从复现和回归测试开始。重大变更将实施、归档和发布分开确认。一次普通的 Git 推送不会触发打标签、发布版本或操作设备。

| 你可以说 | 技能 | 预期结果 |
| --- | --- | --- |
| 帮我接入工程，看看下一步 | [blinkyops](skills/blinkyops/SKILL.md) | 工程地图、任务分流 |
| 比较两种方案，先别改 | [blinkyops-explore](skills/blinkyops-explore/SKILL.md) | 只读分析与关键未知项 |
| 先出方案 | [blinkyops-plan](skills/blinkyops-plan/SKILL.md) | 提案、场景、设计和任务 |
| 调整原有约束 | [blinkyops-revise](skills/blinkyops-revise/SKILL.md) | 更新需求与受影响的验证项 |
| 确认开始，按任务实施 | [blinkyops-apply](skills/blinkyops-apply/SKILL.md) | 实现、回归和进度 |
| 找出偶发超时的原因 | [blinkyops-debug](skills/blinkyops-debug/SKILL.md) | 复现、假设和对照实验 |
| 审查本次改动 | [blinkyops-review](skills/blinkyops-review/SKILL.md) | 按严重程度排序的具体风险 |
| 验证最终版本 | [blinkyops-verify](skills/blinkyops-verify/SKILL.md) | 分级证据、未验证边界 |
| 同步文档与接口规格 | [blinkyops-sync](skills/blinkyops-sync/SKILL.md) | 规格差异及依据 |
| 确认归档 | [blinkyops-archive](skills/blinkyops-archive/SKILL.md) | 已验收规格和历史记录 |
| 准备发布，先别上传 | [blinkyops-release](skills/blinkyops-release/SKILL.md) | 本地制品清单、校验值与回退步骤 |

## 五级验证

| 级别 | 核心问题 |
| --- | --- |
| L1 构建 | 目标、编译配置、镜像及资源占用正确吗？ |
| L2 单元 | 正常、边界与错误路径有哪些测试证据？ |
| L3 集成 | 协议、组件、仿真与工具之间能否协同？ |
| L4 系统 | 在目标设备的真实负载下，时序与恢复行为达标吗？ |
| L5 交付 | 交付件能追溯到本次构建吗？能否升级和回退？ |

按本次任务选取适用级别。在[验证记录](skills/blinkyops-verify/assets/evidence.md)里区分通过、失败、阻塞、跳过和未运行。缺少实板时，保留待测条件和判据。

## 维护与许可

- **更新**　先保存对已安装技能的本地改动，再重新运行安装命令。固定的版本号只约束 CLI，技能内容来自仓库当前版本。
- **卸载单项**　运行 `npx skills@1.10.1 remove blinkyops-debug -a codex`，换成需要移除的名称。项目记录应单独保留。
- **贡献**　参阅[本地检查和安装测试](CONTRIBUTING.md)。
- **许可**　采用 [MIT](LICENSE)，感谢 [OpenSpec](https://github.com/Fission-AI/OpenSpec) 和 [Superpowers](https://github.com/obra/superpowers)。改编关系与原始声明见[第三方说明](THIRD_PARTY_NOTICES.md)。
