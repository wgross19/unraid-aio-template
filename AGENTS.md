# AGENTS.md

This repository is the canonical baseline for current and future Unraid AIO repositories.

## Repository intent

- Treat this repo as the reference implementation for shared AIO patterns.
- Prefer template-first changes when a behavior should apply across the broader repo fleet.
- Keep the template practical, minimal, and reusable.

## Engineering expectations

- New shared conventions should land here before they spread elsewhere when practical.
- Avoid repo-specific assumptions that do not generalize.
- Keep CI and release behavior aligned with the current portfolio standard.
- Respect protected branches and PR-based automation.

## Release model

- Verify this starter with [the starter workflow](.github/workflows/starter-check.yml). Keep its PR check separate from [application checks](https://github.com/wgross19/aio-fleet/blob/main/docs/required-checks.md). A green starter run makes no claim about a derived app's release.
- This repo itself uses normal semver releases such as `v0.1.0`.
- Formal changelog updates and GitHub Releases are release-driven.
- Keep changelog-friendly Conventional Commit titles and PR titles.

## Template expectations

- Optimize for maintainability and reuse.
- Preserve sane defaults for:
  - CI/CD
  - release automation
  - Unraid template metadata
  - support/community files
- Document tradeoffs plainly and avoid overstating what the template guarantees.

## Preparing a derived repository

- Replace this file, the README and every example guide with the actual package contract. Use the [customization guide](docs/customization-guide.md) and [release checklist](docs/release-checklist.md). Check relative paths from each document's directory.
- Record upstream pins, supported platforms, storage and credential handling. Cover a new install, saved v2 fields, populated upgrades, refusal of unsafe inputs and independent recovery. Include a user-facing `docs/upgrading.md`.
- Keep validation, registry access and catalog synchronization in Fleet. Release only the approved image and its matching assets. Verify feed propagation separately. Keep secrets and private user data out of support requests and fixtures.

## Community expectations

- Future repos derived from this template should be able to support:
  - `awesome-unraid` sync
  - CA-ready metadata
  - per-app support threads
  - release-driven changelogs
