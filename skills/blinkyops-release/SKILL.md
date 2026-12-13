---
name: blinkyops-release
description: >-
  Prepare, validate or publish a versioned delivery with explicit scope, checksums and recovery steps. 发布预检、制品清单、版本交付和回滚。
license: MIT
---

# Deliver a version

Separate a local build, a branch push, a tag, a hosted release and a deployment. Honor the requested operation. A normal push never implies a tag or published release.

## Preflight

1. Read the project's release policy. Identify repository, branch, exact revision, version, target configurations, release channel, visibility, artifact set and rollback owner. Resolve missing consequential choices. A request for a preview remains local.
2. Inspect working changes and remote references. Avoid incorporating unrelated edits. Check that the selected branch and tag refer to the intended revision. Stop on a conflicting or already published tag. Never force-push or replace an existing release by default.
3. Run required checks for this revision in the release configuration. Include target and upgrade evidence when required. Hold publication on failed or missing mandatory evidence. Distinguish external blockers from code defects.
4. Build into a fresh staging area. Allowlist deliverables. Exclude secrets, local configuration, unrelated binaries and private logs. Inspect archive contents, test extraction and verify expected entry points. Include applicable license notices.
5. Prepare [the release manifest](assets/manifest.md) with exact sizes, SHA-256 digests, revision, tool versions, compatibility, known issues, rollback and validation results. Check the digests again after packaging. Follow existing signing policy.

## Publication boundary

Show the exact destination and proposed side effects. Confirm permission for the chosen scope if it has not already been given. Publish only the authorized items using project tooling. Never leak credentials into URLs or output.

Read back the remote ref, channel and asset list. Compare remote digests or re-download and hash when possible. If a step fails, report which writes succeeded, what remains and the safest next action. Preserve existing releases. Do not describe an unverified upload as verified.

[MIT license](LICENSE)
