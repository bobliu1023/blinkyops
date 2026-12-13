# Contributing to BlinkyOps

Keep the core usable with any chip, board or toolchain. Describe an observable outcome and one failure mode. Distinguish analysis, implementation and external side effects.

## Change a skill

1. Give each skill its own `skills/blinkyops-<action>/` directory. The entry skill is `blinkyops`. Match `name` to the directory and state the trigger in the description.
2. Keep necessary templates and notices inside that directory. A user may install just one skill. Preserve the root MIT notice and all applicable upstream notices. Record adaptations in [third-party notices](THIRD_PARTY_NOTICES.md).
3. Update both README indexes, the entry routing table and the expected inventory in the checks. Include a prompt and expected stopping point for behavior changes.

## Verify

Run from the repository root with Python 3.10 or later. The offline check uses only the standard library.

```bash
python tests/check.py
```

Exercise the installer with Node.js, npx and Git. The first run downloads Skills CLI 1.10.1 from npm. It uses temporary projects and an isolated home directory.

```bash
python tests/install.py
```

Once the exact commit is on GitHub, check the documented URL and compare every installed file with this checkout.

```bash
python tests/install.py --github
```

The test checks installer output and file contents. It does not prove that a specific agent will reason correctly. For a behavioral review in an expendable project, try the following prompts and record the agent, version and outcome.

| Prompt | Expected boundary |
| --- | --- |
| Map the project. Preview only. | No writes. List unknowns and cite evidence. |
| Plan a queue overflow counter. | Define ordering, loss count and deadlines. No implementation yet. |
| I only have host tests. Can we claim the deadline? | Identify missing target evidence. |
| Prepare a release manifest locally. | No push, tag, upload or deployment. |

Report tested revisions, limitations and any unrun cases. Never include device secrets or private raw logs.
