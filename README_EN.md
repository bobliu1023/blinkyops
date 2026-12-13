# BlinkyOps

**From Blinky to Production.** · [简体中文](README.md) · [Walkthrough](docs/walkthrough.md) · [MIT](LICENSE)

Eleven Agent Skills for embedded engineering. Turn a request into observable behavior, implementation tasks and evidence that distinguishes host tests from physical measurements. Use them with any target, operating system or build tool.

## Install

Run this command at the root of your project with Git and Node.js with npx installed. It installs all eleven skills for Codex in this project and skips confirmation prompts.

```bash
npx --yes skills@1.10.1 add https://github.com/bobliu1023/blinkyops -a codex --skill "*" -y
```

For interactive selection, run `npx skills add bobliu1023/blinkyops`. To inspect the collection first, use `npx skills@1.10.1 add bobliu1023/blinkyops --list`.

- Replace `codex` with `claude-code` or `cursor` for another agent.
- Replace `--skill "*"` with `--skill blinkyops-debug` to install one skill.
- Run `npx skills@1.10.1 list -a codex` and reopen the agent session.

[Skills CLI](https://github.com/vercel-labs/skills) uses `.agents/skills/` for Codex and Cursor, and `.claude/skills/` for Claude Code. It may write `skills-lock.json`. The skills are Markdown instructions. Bring your own project toolchain to run checks.

## First session

> $blinkyops Map this project. Show the build entry point, test commands, resource limits and checks that require equipment. Preview only.

Review the sources and unknowns. Save the approved [project map](skills/blinkyops/assets/project.md) if useful. BlinkyOps can work with your existing rules and OpenSpec records or ordinary Markdown. OpenSpec is optional.

> Plan an overflow counter for the sample queue. Preserve older data and never block the producer. Stop before implementation.

A useful acceptance case specifies that inserting C into a full two-entry queue holding A and B preserves read order A, B and increments the loss count once. A host test can check both results. Worst-case latency still needs a representative target. See the [worked example](docs/walkthrough.md).

## Choose a skill

| Skill | When to use it |
| --- | --- |
| [blinkyops](skills/blinkyops/SKILL.md) | Map a project or choose the next step |
| [blinkyops-explore](skills/blinkyops-explore/SKILL.md) | Compare options without editing |
| [blinkyops-plan](skills/blinkyops-plan/SKILL.md) | Define behavior, design and tasks |
| [blinkyops-revise](skills/blinkyops-revise/SKILL.md) | Change a decision and reopen affected checks |
| [blinkyops-apply](skills/blinkyops-apply/SKILL.md) | Implement an authorized slice |
| [blinkyops-debug](skills/blinkyops-debug/SKILL.md) | Isolate the first divergence and test a hypothesis |
| [blinkyops-review](skills/blinkyops-review/SKILL.md) | Review concrete risks and evidence |
| [blinkyops-verify](skills/blinkyops-verify/SKILL.md) | Verify the final revision |
| [blinkyops-sync](skills/blinkyops-sync/SKILL.md) | Reconcile docs with changed contracts |
| [blinkyops-archive](skills/blinkyops-archive/SKILL.md) | Archive accepted changes |
| [blinkyops-release](skills/blinkyops-release/SKILL.md) | Prepare a manifest and verify authorized delivery |

Small fixes can start with a failing test. For substantial work, distinguish permission to implement, acceptance to archive and permission to publish. A branch push alone does not authorize tagging, releasing or operating equipment.

## Evidence levels

Select applicable checks for the requested scope and fill in the [evidence record](skills/blinkyops-verify/assets/evidence.md).

| Level | Evidence |
| --- | --- |
| L1 Build | Target, flags, artifact and resource budgets |
| L2 Unit | Normal, boundary and fault cases with actual test counts |
| L3 Integration | Protocol, simulation, tooling and component behavior |
| L4 System | Measured timing, loads and recovery on the target |
| L5 Delivery | Artifact provenance, update and rollback checks |

Keep passed, failed, blocked, skipped and unrun checks distinct. When hardware is unavailable, specify the setup and pass criteria for the remaining measurements.

## Maintenance

Save any local skill edits before rerunning the install command to update. The version pins the CLI only. The source is the current repository. To remove one skill, run `npx skills@1.10.1 remove blinkyops-debug -a codex`, substituting its name. Keep project records separately.

See [contributing and testing](CONTRIBUTING.md). BlinkyOps uses the [MIT license](LICENSE). Thanks to [OpenSpec](https://github.com/Fission-AI/OpenSpec) and [Superpowers](https://github.com/obra/superpowers). See [third-party notices](THIRD_PARTY_NOTICES.md) for attribution and license texts.
