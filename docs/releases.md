# Starter releases

A starter milestone versions reusable scaffolding such as the runtime example, CI, XML conventions or documentation. Use semantic versions such as `v0.1.0` for the starter itself. Its [sample manifest](../.aio-fleet.yml) describes an example app. The starter is not a public application image channel.

## Reviewing the starter

1. Review the PR against [the maintainer instructions](../AGENTS.md). Run static and lifecycle tests. The [starter workflow](../.github/workflows/starter-check.yml) builds the example, checks restart behavior and verifies diagnostic redaction.
2. Require the `starter` check on the actual PR head. Review changelog and release notes for a formal milestone. Do not dispatch an application publish for this repository.
3. Check that the [customization guide](customization-guide.md) and [derived-app checklist](release-checklist.md) describe the actual starter. Changes here do not retrofit existing repositories.

## Releasing a derived app

Replace this guide with the app's actual release profile, upstream pin, registry names, architectures, catalog mapping and user update path. Use the [Fleet release model](https://github.com/wgross19/aio-fleet/blob/main/docs/release-model.md) after registration. Verify support for older templates, an independent restore and the exact candidate digest before promoting it. Verify the catalog and the served listing after release.
