# From starter to Unraid application

Use this guide in a clean workspace with the starter and [Fleet](https://github.com/wgross19/aio-fleet) as siblings. Keep a short record of the upstream revision, starter commit, target platforms and the operation a user should be able to perform after installation.

## Create a clean copy

The starter works as a Git source even when GitHub's template feature is disabled. Run this Bash example in the directory **containing** `unraid-aio-template`. Replace the fictional app name. Verify the intended starter revision and its changes before using it. This example copies only tracked files from the chosen commit. An existing destination makes `mkdir` fail.

```bash
(
  set -euo pipefail
  APP=orchard-aio
  STARTER=unraid-aio-template
  REV=$(git -C "$STARTER" rev-parse --verify 'HEAD^{commit}')
  git -C "$STARTER" show -s --format='%H %s' "$REV"
  mkdir "./$APP"
  git -C "$STARTER" archive "$REV" | tar -xf - -C "./$APP"
  git -C "./$APP" init -b main
  git -C "./$APP" status --short
)
```

The copy starts without history or remotes. Save the printed commit ID in your working notes. The shell variables are scoped to the subshell. Inspect inherited files before the first commit. Use a private remote only with the intended owner's authorization. If [GitHub's template feature](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template) is enabled, creating the repo directly from the default branch is another option. Check the current `is_template` value and confirm the generated files. Never push a derived application to the starter's remote.

## Replace the sample

| Area | Action |
| --- | --- |
| Identity | Decide on the stable slug, GitHub repository, Docker Hub namespace, GHCR package and catalog filenames. Find all occurrences of `template-aio`, `aio-template`, `example-aio`, `yourapp` and `APP_EXAMPLE`. Inspect hidden files too. |
| Packaging | Start from the [Dockerfile](../Dockerfile). Select a real pinned upstream version and digest or commit. Check every build stage and native dependency. Keep [the shared overlay](https://github.com/wgross19/aio-fleet/tree/main/infra/aio-base) when compatible. Review the diagnostic source and checksum for the actual profile. |
| Runtime | Replace [the application service](../rootfs/etc/services.d/app/run) and sample server. The example sources a generated file before dropping privileges. In a real app treat writable configuration as data, parse only expected keys and refuse malformed input. Verify first-start settings, least privilege, signal handling, a functional request and clean shutdown. |
| State | Remove [the database hook](../rootfs/etc/cont-init.d/02-init-postgres.sh) and [sleeping service](../rootfs/etc/services.d/postgres/run) when unused. For an embedded database, implement real initialization, version detection, migration, readiness, consistent backup and isolated restore. |
| Interface | Rename [the XML](../template-aio.xml) to the slug, replace [the icon](../assets/app-icon.png), and update all URLs, form fields, help text and prerequisites. Review inherited donation and security links. Make old settings safe when new fields are missing. |
| Tests | Replace [starter assertions](../tests/integration/test_container_runtime.py), Dockerfile tests, sample server tests and helpers. Align the test image name with Fleet. Bind local test ports to loopback, redact failures and keep the startup deadline inside the test timeout. Test a useful operation after restart and recreation, plus failed startup and recovery. |
| Documentation | Replace the README, AGENTS, changelog, advanced settings, release and support guides. Remove stale examples and links to renamed files. Link a new `docs/upgrading.md` from the README. |

The [example manifest](../.aio-fleet.yml) is deliberately incomplete. It must be regenerated in the app. The copied `.github/workflows` belongs to the starter. Remove that directory from the derived copy after reviewing the files. Retain it in the starter.

Three details affect Fleet validation even after a successful starter build.

- Change the XML's `Tools:` placeholder to a recognized category that fits the product, such as `Tools:Utilities`. A trailing colon alone fails `validate-repo` even when `validate-derived` passes.
- Match the image namespace and Registry URL to the approved Docker Hub package. The XML sample namespace is illustrative. The existing applications use `dub19` on Docker Hub and `wgross19` on GitHub.
- Match the runtime health marker to the real probe. This starter uses Python's `urllib.request.urlopen`. Fleet's default s6 check looks for `curl -fsS`. Declare an accurate `runtime_healthcheck_markers` entry for a different probe and test the endpoint.

## Choose CPU targets

Start with `linux/amd64`. Check the upstream binary, all image stages, native extensions, services and bundled tools on an AMD64 machine. The starter CI checks this path. Keep the same default when registering the new application in [Fleet](https://github.com/wgross19/aio-fleet/blob/main/fleet.yml).

For ARM64 support, first review native dependencies and the upgrade and rollback path on each CPU. Propose `publish_platforms: linux/amd64,linux/arm64` on the individual Fleet entry, never in the fleet-wide defaults. Regenerate the app contract from that reviewed entry. Require independent native build, runtime and recovery evidence for both platforms. A missing compatible predecessor calls for a reviewed enrollment plan. See [Fleet platform policy](https://github.com/wgross19/aio-fleet/blob/main/docs/production.md#choose-release-platforms).

When changing an existing app, keep old version tags and digests intact. Tell ARM64 users which tested version to pin before a floating tag moves to an AMD64-only image.

Every copy needs its own tests. When you remove the starter workflow, replace [the test that reads it](../tests/test_dockerfile_policy.py) with assertions on the derived app's generated contract and Dockerfile. Keep the starter workflow and its test together in this repository.

## Register and test without publishing

Read [Fleet onboarding](https://github.com/wgross19/aio-fleet/blob/main/docs/onboarding.md) and [the agent guide](../AGENTS.md#validate-the-derived-copy). Model the entry locally before adding it to scheduled automation. Verify explicit Boolean visibility, staged catalog status, platform list, upstream monitor, exported test arguments and the XML and icon mapping. Review `onboard-repo` output before using it. It may suggest a public repository.

For a new profile, coordinate the Fleet tool implementation first. Build the wrapper from the reviewed tool commit and matching checksum. A new name alone does not add support. Check which backup helpers and commands exist in the **actual image**.

Run the app tests from the app checkout using Fleet's `app-tests` dependencies in an isolated environment. Mirror the test arguments in the generated contract. Verify the exact loaded image tag when using a prebuilt image. The dry-run check plan does not execute those commands.

## Document upgrades and recovery

Record the previous public digest and data layout, required host mappings, nondefault ports, generated and explicit credential behavior, provider settings and stop conditions. Keep a tested copy of all related state and credentials. Restore it separately before migrating. Demonstrate reading old records and writing new ones after recreation. Test rollback with the old image and its matching pre-upgrade data.

For each persistent target verify an effective v2 `Config Type="Path"` entry, access mode and actual host mount. Legacy volume declarations cannot supply v2 bindings. Adding a new mapping can hide data in an older volume. Follow [saved-template guidance](https://github.com/wgross19/aio-fleet/blob/main/docs/saved-templates.md).

## Prepare for users

Use [repo settings](repo-settings.md) and the [release checklist](release-checklist.md). Verify both public registries and the working service before submitting the matching XML and icon to the catalog. Show first-run behavior, provider requirements, any manual migration and genuine limitations. Check support links, the merged catalog and the served listing separately.
