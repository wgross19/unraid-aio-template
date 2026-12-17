# Repository settings for a derived application

Use this as a review checklist. The starter cannot configure a new repository's access, credentials or protections. Separate a proposed configuration from the live settings the owner approved.

## Identity and visibility

- Confirm the owner, slug, stable default branch, visibility and support path before creating a remote. Keep early experiments private unless the owner chooses otherwise. Review licensing, dependencies, tracked data, push protection and public contact information before a visibility change.
- Align About, topics, homepage, issue reporting and optional social preview with the actual product. Verify support, vulnerability reporting and sponsorship links. Avoid collecting real saved templates or keys in public issues.
- Plan GitHub repository, Docker Hub and GHCR permissions individually. Verify public access to both intended packages after an approved release. A public GitHub repository alone cannot establish package access.

## Main branch and checks

Follow [Fleet's required-check baseline](https://github.com/wgross19/aio-fleet/blob/main/docs/required-checks.md). Read effective branch rules and inherited restrictions. Do not copy a proposed security policy blindly.

1. Keep the original starter's GitHub Actions `starter` check. A derived app uses Fleet's `aio-fleet / required` on its own PR commit. Remove the copied starter workflow from the derived app.
2. Verify the intended Fleet GitHub App installation, central registration and check issuer on a real same-repository PR before requiring the context. Inspect the actual head, event and external ID. Confirm the merge and push paths operate as expected.
3. Review PR requirements, up-to-date checks, force-push and deletion restrictions, admin bypass, commit signing and merge strategy with the owner. Confirm any additional proposed checks actually run. Compare the active policy with Fleet's infrastructure files. Never apply infrastructure as a documentation or test step.
4. Prefer narrowly scoped, verified GitHub App commits for generated changes. Keep dependency and upstream monitoring, app checks and release automation centralized. Check the [GitHub App guide](https://github.com/wgross19/aio-fleet/blob/main/docs/github-app.md) and the actual workflow for the intended role.

## CI and release access

Keep shared tokens and private keys out of app repositories. If a consumer requires a new permission, justify the minimum grant and check its effective scope separately. Do not copy legacy Docker credentials or the ledger identity into an app. Review the selected Actions policy and pin external actions by full commit in authorized workflow repositories.

Before any production work verify Fleet's [channel policy](https://github.com/wgross19/aio-fleet/blob/main/production.json), destination allowlist, protected environments, package ownership and queue. The editor, ledger writer, publisher, field signer and archive recovery signer have separate roles. Missing enrollment or missing history needs a reviewed plan. Keep publication blocked until the applicable evidence and permissions exist.

See the [release checklist](release-checklist.md) for testing, distribution and handoff.
