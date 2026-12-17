# Track upstream changes in a derived app

Identify the stable release source for each dependency and review the upstream's installation, upgrade and recovery guidance. Record the version, corresponding immutable commit, verified archive checksum or image digest, dependency floors and supported CPU platforms.

## Describe the source in Fleet

Use a [local manifest proposal](https://github.com/wgross19/aio-fleet/blob/main/docs/onboarding.md) before active registration. Fleet reads its central `fleet.yml` and exports the app's `.aio-fleet.yml`. Replace the [sample](../.aio-fleet.yml) using the [validation procedure](../AGENTS.md#validate-the-derived-copy).

- **Primary release.** Pair the version argument with the immutable source pin. The three public applications currently use exactly one stable `pr` monitor with `source: github-tags` matching the primary version key. Check the actual primary selection rules in Fleet before extending that model. Confirm publication times and verify the source did not move.
- **Other dependencies.** Choose `notify` for changes needing manual review. Use `pr` only when Fleet can regenerate and verify the intended change. Track coupled versions, ABI requirements and database majors. Separate component updates where necessary.
- **Review.** Check the signed diff, release notes, changed settings, storage format, supported platforms and saved-user impact. Rebuild and test in isolation. A proposed version alone cannot establish upgrade safety.

From a trusted Fleet checkout with an existing registered sibling, this example validates local policy. The monitor dry run may read upstream services. Inspect the real app's configuration and access requirements first.

```bash
APP=honcho-aio
python -m aio_fleet validate-repo --repo "$APP" --repo-path "../$APP"
python -m aio_fleet upstream monitor --repo "$APP" --dry-run --format json
```

Use the actual registered key when adapting the example. A live upstream job can update an app branch and open a PR. Monitor proposals, validation, protected publication and [delivery](release-checklist.md) have separate gates.
