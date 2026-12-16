# Upstream tracking for a derived app

Register the application in [Fleet](https://github.com/wgross19/aio-fleet/blob/main/fleet.yml), then export the app manifest. Replace the [example](../.aio-fleet.yml) with generated values and rewrite this document with the actual monitor and review instructions. The sample is not an active registration.

- Record the upstream repository, stable tag or release source, Dockerfile version argument and immutable pin. Verify the relevant source commit, archive checksum or image digest.
- Choose `pr` for changes Fleet can propose safely or `notify` for manual review. Track coupled dependencies together and document minimum compatible versions.
- Review the signed diff, release notes, storage and credential changes, platform availability and existing user settings. A version proposal cannot establish that an upgrade is safe.

With sibling checkouts, run the following from Fleet after replacing `APP` with the registered repository name.

```sh
uv run aio-fleet validate-repo --repo APP --repo-path ../APP
```

Run the app tests and the [release checklist](release-checklist.md) before promotion.
