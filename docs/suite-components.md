# Choose one image or multiple components

Most AIO packages have one image. Several processes within a single container can share one supervised lifecycle and one release. Several upstream dependencies can have different [monitors](upstream-tracking.md) without becoming separately published components.

Use components only when the product genuinely needs independent image delivery, such as an application and a separately installed collector. Describe which component a user installs, which versions work together, how they communicate, which settings are shared, and what happens when only one is upgraded or rolled back.

## Model and verify each image

Define component metadata in [Fleet](https://github.com/wgross19/aio-fleet/blob/main/fleet.yml). Inspect [component validation](https://github.com/wgross19/aio-fleet/blob/main/src/aio_fleet/manifest.py) and the [manifest exporter](https://github.com/wgross19/aio-fleet/blob/main/src/aio_fleet/app_manifest.py) at the chosen revision.

- Give each component its own `image_name`, `docker_cache_scope`, `pytest_image_tag`, `context` and `dockerfile`. Confirm which paths must trigger each build.
- Review `xml_paths`, `integration_pytest_args`, `upstream_version_key` and `release_suffix`. Decide explicitly which images have a public listing or release. Document service compatibility and test independent upgrades as well as the combined product.
- Preview the exported `.aio-fleet.yml` using [the validation procedure](../AGENTS.md#validate-the-derived-copy). Confirm the component list and tests. Keep shared CI, version policy and publishing credentials in Fleet. Avoid copied helper scripts and a second metadata source.

## Publication requires separate support

A valid component manifest does not authorize a new image destination. The existing protected channels use one application image per app. Review the [controller](https://github.com/wgross19/aio-fleet/blob/main/docs/production.md), image allowlist, native tests, evidence model, storage, recovery and catalog contract before proposing a component release. Include a plan for partial delivery without mixing incompatible versions.
