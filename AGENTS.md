# Working in unraid-aio-template

This is the shared, runnable starter for an Unraid all-in-one application. First decide whether you are changing **the starter** or **a newly created application**. Their tests, repository identities and CI ownership differ.

| Task | Working repository | Success condition |
| --- | --- | --- |
| Improve reusable examples | This repository | A clean checkout runs the AMD64 example, `starter` passes, new authors can follow the docs |
| Package an upstream runtime | A new `<slug>-aio` repository | Real app behavior is implemented, tested and documented, with a generated Fleet contract |
| Change shared diagnostics, CI, release gates or registry handling | [aio-fleet](https://github.com/wgross19/aio-fleet) | Fleet tests and required checks pass, consumers opt into reviewed pins |
| Distribute a working app | [awesome-unraid](https://github.com/wgross19/awesome-unraid) after verified image publication | Matching XML and icon pass catalog checks, then the primary listing is verified |

See the [customization guide](docs/customization-guide.md) and the [Unraid AIO Fleet field guide](https://github.com/wgross19/aio-fleet/blob/main/skills/unraid-aio-fleet/SKILL.md). Read the local `AGENTS.md` in each affected checkout. Preserve existing changes, verify the working branch and upstream, and use focused PRs. Creating a repository, changing settings, running privileged jobs and publishing require authority for those actions.

## Platform contract

Keep the starter on `linux/amd64`. In a derived app review [CPU targets](docs/customization-guide.md#choose-cpu-targets) with Fleet before exporting the manifest. The enrolled repository's Fleet policy determines actual publication. A generated app file or a successful emulated build cannot enable ARM64. Every derived app must replace `test_starter_platform_matches_native_ci` in `tests/test_dockerfile_policy.py` when it removes the starter workflow, even if it keeps AMD64.

## Understand the example

| File | Contract to preserve or deliberately replace |
| --- | --- |
| [Dockerfile](Dockerfile) | Pinned Rust build of `aio`, pinned `aio-base` overlay, Debian-based Python runtime, `/init`, s6 failure handling, health check on 8080, `/config` and `/data` volumes |
| [01-bootstrap.sh](rootfs/etc/cont-init.d/01-bootstrap.sh) | Illustrates persistence under `/config/aio` and explicit `APP_SECRET_KEY` override. Review ownership, file modes and failure behavior. |
| [Application service](rootfs/etc/services.d/app/run) | Sets HOME and identity, then runs the foreground server as `appuser`. The [HTTP example](rootfs/usr/local/bin/aio-template-app.py) bounds connections and request time. |
| [Database hook](rootfs/etc/cont-init.d/02-init-postgres.sh) and [service](rootfs/etc/services.d/postgres/run) | The hook prints a message and the service sleeps. Neither installs, starts nor recovers a database. |
| [template-aio.xml](template-aio.xml) and [assets](assets/app-icon.png) | Illustrate a v2 form with effective port and path settings. Names, project, repository, support, donation and icon references require review. |
| [.aio-fleet.yml](.aio-fleet.yml) | Example data with `example-aio` identifiers. No active Fleet registration or CPU support follows from it. |
| [Maintainer docs](docs) | Adapt [advanced settings](docs/power-user.md), [monitoring](docs/upstream-tracking.md), [component guidance](docs/suite-components.md) and [support](docs/support-thread-template.md) to the actual product. Remove unused examples. |
| [tests](tests) and [workflow](.github/workflows/starter-check.yml) | The starter owns this workflow. Its test image is `aio-template:pytest`. The diagnostic profile is `template-aio`. Neither is the XML's sample container name. |

## Changing the starter

- Keep the smallest runnable example that teaches the intended behavior. Avoid product-specific integrations, duplicate publish automation or a new mandatory external service. Existing application repositories have independent copies and dependencies.
- Preserve immutable base, frontend and tool references. Verify each fetched file against the bytes in the reviewed Fleet commit. A checksum and revision must move together. Keep build secrets, Git metadata, caches and test output out of the final image.
- Keep root initialization bounded. Drop privileges before serving requests. Test timeouts, resource cleanup, restart and a refused configuration. Never print an environment dump, the generated secret, saved user fields or production logs. A change to the bootstrap or service must preserve existing data when startup fails.
- Run the exact commands in [Try the starter](README.md#try-the-starter). Check [Dockerfile policy](tests/test_dockerfile_policy.py), [slow connection handling](tests/test_starter_app_server.py), [lifecycle tests](tests/integration/test_container_runtime.py) and [helpers](tests/helpers.py). Check Docker before claiming integration success. Verify the prebuilt image tag matches `IMAGE_TAG` and require zero skipped integration cases. Test changed behavior beyond these fixtures.
- `starter-check.yml` runs on PRs into `main` and manual dispatch. Verify `starter` from GitHub Actions on the intended PR. A green run covers this Linux AMD64 example only. Do not register this repo as a real app or apply the derived-app placeholder check to the starter.
- Use Conventional Commit titles. Keep the starter's own [semantic versions](docs/releases.md) and formal changelog separate from app releases. Never dispatch a registry or catalog publication for this repository.

## Turning a copy into an app

1. **Select the real upstream.** Verify its release tag, commit or image index, per-architecture dependencies, distribution permissions, supported database upgrades, startup contract and minimum resources. Decide whether a single container is practical. Prefer documented upstream settings over wrapper overrides.
2. **Start separately.** Follow [Create a clean copy](docs/customization-guide.md#create-a-clean-copy). Verify the new Git root and remote. In the new copy replace `template-aio`, `yourapp-aio`, `example-aio` and `aio-template` across packaging, docs, tests and metadata. Remove the sample server and unused PostgreSQL stubs. Review stale helper names, test tags, workflows, forum links and changelog history.
3. **Implement the runtime.** Pin every stage, implement explicit service dependencies, bound startup and stop cleanly. Store durable data on documented mounts. Handle secrets as data. Never source a user-controlled configuration file as a privileged shell script. Test that a missing credential or failed migration cannot initialize over old state. Avoid privileged mode, the Docker socket and exposing internal database ports.
4. **Bundle reviewed tools.** Check Fleet's [runtime source](https://github.com/wgross19/aio-fleet/tree/main/infra/runtime) and [overlay](https://github.com/wgross19/aio-fleet/tree/main/infra/aio-base). A new `AIO_PROFILE` requires its own checks in `aio.rs` and a tested Fleet commit. Changing the name alone can produce a CLI that exits 64. Verify `aio version`, validation, listener checks, negative cases and redaction inside the final image. Add backup support only for an implemented and tested data layout.
5. **Build the Unraid interface.** Align `EXPOSE`, `VOLUME`, actual listeners, user, paths and modes with direct v2 `Config` entries. Verify host port overrides and persistent mappings after recreation. Mark secrets masked with empty defaults. Use a real support URL, a clear overview, a meaningful icon and an accurate first-run path.
6. **Write real tests and docs.** Retain `tests/integration/test_container_runtime.py`. Exercise a user operation and durable write after restart and recreation. Test malformed input, interruptions, native platforms, backed-up state and rollback. Replace this guide and all sample docs. Cover commands, ports, required storage, credential precedence, migrations, observed limits and support. Link a new `docs/upgrading.md` from the public README.
7. **Move CI to Fleet.** Keep `.github/workflows/starter-check.yml` in the original starter. Remove the copied workflow and its workflow directory in the derived checkout. Check for retired scripts and inherited configuration. Review the staged manifest and policy in Fleet before making an app active. Never put publisher credentials into the app.

## Validate the derived copy

Use a trusted [Fleet checkout](https://github.com/wgross19/aio-fleet/blob/main/README.md#work-on-fleet) and a sibling app folder. Run from Fleet after reviewing the local manifest and any generators. For side-by-side development, read `aio-fleet/skills/unraid-aio-fleet/references/new-app.md` in the sibling Fleet checkout. The fictional `orchard-aio` example assumes the [local review manifest](https://github.com/wgross19/aio-fleet/blob/main/skills/unraid-aio-fleet/references/new-app.md#3-model-the-contract-locally) exists outside Fleet. For a registered app set `APP` to its key and `PLAN=fleet.yml`. Preview the generated file before writing it to the intended path.

```bash
APP=orchard-aio
PLAN=../orchard-review.yml
python -m aio_fleet --manifest "$PLAN" export-app-manifest --repo "$APP"
```

After confirming the target and preserving local edits, generate the contract and inspect the result. Read the new file directly on a first export. Git diff only shows changes to a tracked file.

```bash
python -m aio_fleet --manifest "$PLAN" export-app-manifest --repo "$APP" --write
cat "../$APP/.aio-fleet.yml"
git -C "../$APP" diff -- .aio-fleet.yml
python -m aio_fleet --manifest "$PLAN" validate-derived --repo-path "../$APP" --strict-placeholders
python -m aio_fleet --manifest "$PLAN" validate-repo --repo "$APP" --repo-path "../$APP"
python -m aio_fleet --manifest "$PLAN" validate --repo "$APP"
python -m aio_fleet --manifest "$PLAN" cleanup-repo --repo "$APP" --verify
```

After committing the intended app changes, check the validation plan with the actual app commit.

```bash
APP_SHA=$(git -C "../$APP" rev-parse HEAD)
python -m aio_fleet --manifest "$PLAN" control-check --repo "$APP" --repo-path "../$APP" --event pull_request --sha "$APP_SHA" --dry-run
```

This prints a plan. Run the application tests and verify the real `aio-fleet / required` check from the expected Fleet App on the exact PR head. The [required-check guide](https://github.com/wgross19/aio-fleet/blob/main/docs/required-checks.md) distinguishes current and proposed rules. Live onboarding also needs the appropriate GitHub App installation and policy changes. A private registration or `catalog_published: false` alone cannot isolate scheduled automation.

## Handoff for release

Use [the derived-app checklist](docs/release-checklist.md). Compare the active [channel policy](https://github.com/wgross19/aio-fleet/blob/main/production.json) and reviewed destinations before any publication. A new product has no previous releases. Resolve its first-release eligibility explicitly with Fleet. Never invent a predecessor to pass an upgrade gate.

Record the source and Fleet commits, selected architectures, test results and skips, known migration gaps and any unverified steps. Verify the actual public image and service before the matching catalog PR. Confirm the served template, user instructions and saved-installation path after distribution. Keep secrets and private data out of public evidence.

## Code Review Rules

Report concrete regressions introduced by the diff. Point to the changed line, describe the affected scenario and explain the impact. Distinguish repository evidence from live Unraid testing.

- Flag starter changes that let a derived image fetch mutable or unchecked build inputs. Bind Fleet tools to a reviewed revision and verify the corresponding bytes before use.
- Check first boot and recreation with a populated `/config/aio`. Preserve saved keys unless explicitly overridden, reject unsafe configuration without overwriting state, and drop privileges before serving requests.
- Compare effective v2 XML paths and ports with the running example. Flag changes that leave durable data inside the container, ignore custom host mappings or expose secrets through defaults, logs or diagnostics.
