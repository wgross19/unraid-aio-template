# Unraid AIO App Template

Build an Unraid application that users can install as one container. This repository is a **runnable starter for maintainers**. It demonstrates a small HTTP service, persistent settings, diagnostics and a Community Applications XML form.

Looking for an app to install? Browse the [published Unraid App Factory catalog](https://github.com/wgross19/awesome-unraid). The sample names, image references, icon and support links here are placeholders.

## CPU support

New Unraid apps start with **Linux AMD64** for 64-bit Intel and AMD hosts. The [starter check](.github/workflows/starter-check.yml) builds and runs this platform. ARM64 is an [optional Fleet target](docs/customization-guide.md#choose-cpu-targets) with its own native tests. An ARM64-capable base alone cannot establish support for the app.

## Try the starter

Use a disposable Linux AMD64 Docker environment with Python 3.13 and Git. Run these commands from a clean clone. The [integration helper](tests/helpers.py) publishes a temporary HTTP port on all host interfaces and can include logs in failures. Use an isolated runner, a local Docker daemon and synthetic data.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install pytest==9.1.1 pytest-timeout==2.4.0
python -m pytest -q --ignore=tests/integration
docker info > /dev/null
docker build --progress=plain --platform linux/amd64 -t aio-template:pytest .
AIO_PYTEST_USE_PREBUILT_IMAGE=true python -m pytest -q tests/integration -m integration --timeout=600
```

The [starter workflow](.github/workflows/starter-check.yml) runs the same checks. Look for executed integration tests. Without Docker the local fixture can skip them. The tests exercise boot, HTTP readiness, restart, a secret override and diagnostic redaction.

To inspect the example yourself, run this Bash snippet after building the image. It starts a disposable container without published ports, waits up to two minutes for health and stops only the container it created.

```bash
(
  set -eu
  id=$(docker run --rm -d --platform linux/amd64 aio-template:pytest)
  trap 'docker stop "$id" > /dev/null' EXIT
  for attempt in {1..60}; do
    state=$(docker inspect --format '{{.State.Health.Status}}' "$id")
    if [ "$state" = healthy ]; then break; fi
    sleep 2
  done
  [ "$state" = healthy ] || { echo "Startup failed, health is $state"; exit 1; }
  docker exec "$id" aio version
  docker exec "$id" aio config validate
  docker exec "$id" aio doctor --json
  docker exec "$id" aio diagnostics export
)
```

The [example server](rootfs/usr/local/bin/aio-template-app.py) returns `ok` at `/health` on port 8080. The [bootstrap script](rootfs/etc/cont-init.d/01-bootstrap.sh) saves a generated value in `/config/aio/generated.env` when no override is supplied. Mount checks alone cannot tell whether you selected durable host directories. The disposable example uses Docker-managed volumes. Keep real data elsewhere.

## Turn it into an application

| Start here | What to replace |
| --- | --- |
| [Dockerfile](Dockerfile) and [service](rootfs/etc/services.d/app/run) | Pin the real upstream, supervise its processes, drop privileges and test a meaningful operation. The sample PostgreSQL service only sleeps. |
| [XML](template-aio.xml) and [icon](assets/app-icon.png) | Map real ports, persistent paths and user settings. Describe defaults, first login and recovery. |
| [Tests](tests/integration/test_container_runtime.py) | Prove a fresh install, durable writes, recreation, upgrade and independent restore on each advertised platform. |
| [Sample manifest](.aio-fleet.yml) | Generate the real contract from [Fleet](https://github.com/wgross19/aio-fleet). A new diagnostics profile and production enrollment need separate review. |

Follow the [customization guide](docs/customization-guide.md) to start from a reviewed copy. The [Fleet field guide](https://github.com/wgross19/aio-fleet/blob/main/skills/unraid-aio-fleet/SKILL.md) includes a sample local manifest, tool integration and the route to Community Applications. Keep the `starter` workflow in this repository. Remove it from the new app when moving validation to Fleet. Changes to this starter do not update existing packages.

For a derived app, plan [upstream updates](docs/upstream-tracking.md), [advanced settings](docs/power-user.md) and any [separate components](docs/suite-components.md). Review [repository settings](docs/repo-settings.md) before enabling automation.

Before release, replace the README, [agent instructions](AGENTS.md) and sample guides. Write a user-facing `docs/upgrading.md` for older saved settings, backups and rollback. Use the [release checklist](docs/release-checklist.md) to verify the image before catalog submission. The [starter's own releases](docs/releases.md) version the scaffolding.
