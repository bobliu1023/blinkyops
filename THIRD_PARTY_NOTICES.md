# Third-party notices

BlinkyOps adapts workflows from the following MIT-licensed projects. The links pin the license texts checked for this distribution. The copies use LF endings and a single final newline. They do not identify the exact historical version of every generated instruction.

## OpenSpec

Copyright (c) 2025 FISSION AI INC

[Upstream](https://github.com/Fission-AI/OpenSpec) · [License snapshot](https://github.com/Fission-AI/OpenSpec/blob/288182470c89874d098609396b98ce129ff4d4ab/LICENSE) · [Included text](licenses/OpenSpec-MIT.txt)

| BlinkyOps | Source workflow |
| --- | --- |
| blinkyops | openspec |
| blinkyops-explore | openspec-explore |
| blinkyops-plan | openspec-propose |
| blinkyops-revise | openspec-update-change |
| blinkyops-apply | openspec-apply-change |
| blinkyops-sync | openspec-sync-specs |
| blinkyops-archive | openspec-archive-change |

The adaptations support a lightweight Markdown project as well as an existing OpenSpec setup. This distribution does not bundle the OpenSpec CLI.

## Superpowers

Copyright (c) 2025 Jesse Vincent

[Upstream](https://github.com/obra/superpowers) · [License snapshot](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE) · [Included text](licenses/Superpowers-MIT.txt)

| BlinkyOps | Source workflow |
| --- | --- |
| blinkyops-debug | systematic-debugging |
| blinkyops-review | requesting-code-review |
| blinkyops-verify | verification-before-completion |

These adaptations focus on reproducible experiments, risk review and distinct host, simulation and target evidence.

## Distribution

The original BlinkyOps material, including `blinkyops-release`, is covered by the [project license](LICENSE). Each installable directory includes the project notice and the applicable upstream MIT text in its own `LICENSE`. Retain these files when redistributing or adapting the skills.
