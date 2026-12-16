# Release Checklist

## Before First Public Push

- replace every placeholder value and example hostname
- replace `assets/app-icon.png`
- rename `template-aio.xml`
- replace starter README, AGENTS and sample guides with real app instructions, including a linked `docs/upgrading.md`
- verify support, security reporting and any funding links
- confirm `Support`, `Project`, `TemplateURL`, and `Icon` URLs are correct
- pin the upstream version explicitly
- configure the repo in `aio-fleet/fleet.yml` and export `.aio-fleet.yml`
- add a screenshot or demo visual if the app has a UI
- set the repo About description, topics, and social preview image
- from `aio-fleet`, run `python -m aio_fleet validate-repo --repo <repo> --repo-path ../<repo>`
- run `pytest tests/integration -m integration`

## Before Enabling Actions

- add optional sync override variables only if you need to diverge from the repo-name defaults
- confirm the `aio-fleet` GitHub App is installed on this repo and `awesome-unraid`
- confirm shared dependency/upstream automation is represented in `aio-fleet`
- verify branch protection and secret scanning are enabled
- from `aio-fleet`, run `python -m aio_fleet signing doctor --repo <repo> --format json`
- confirm the derived app's `aio-fleet / required` check has the expected issuer on the exact head and review the applicable [publication policy](https://github.com/wgross19/aio-fleet/blob/main/docs/production.md)
- keep registry credentials in protected Fleet jobs and preserve review gates

## Before updating an existing listing

- compare archived XML, the new fields and saved settings, including mount modes, advanced defaults, masking, listener ports and host overrides
- test prior stable versions on each supported platform, including any later public digest, on isolated copies with real writes and restart checks
- verify an interrupted update can recover with the previous image, original credentials and matching data, and describe manual steps in the upgrade guide
- keep the public channel unchanged if a supported transition lacks evidence

## Before Unraid Submission

- install from the XML in a clean Unraid environment
- verify first boot works with defaults
- verify advanced settings stay optional
- verify generated credentials persist if applicable
- confirm the Docker Hub image is public and pullable
- verify platform digests in both intended registries before submitting a matching XML and icon PR in `awesome-unraid`
- compare the primary Community Applications feed with the merged catalog, including help text, paths and fields
- confirm the README first-run notes match the real install behavior
- if using release tags, confirm version tags such as `v1.2.3` publish the expected image tags
- confirm the upstream monitor opens the expected PR or issue path
