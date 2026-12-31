# Derived application release checklist

For a change to the starter itself, follow [starter releases](releases.md). Use the checklist below in the derived application. Record the evidence or a specific blocker for each applicable step.

## During registration

- [ ] Pin the upstream release and immutable source, dependency versions, supported CPU platforms and build inputs. Review redistribution and product naming.
- [ ] Replace starter services, tests, icons, placeholders, XML and sample docs. Check the real WebUI or API, support destination and first-login instructions.
- [ ] Verify every mapped path, mode, port, variable, required flag, mask and first-install default. Document optional dependencies and their failure modes.
- [ ] Review the central manifest, GitHub policy, monitor strategy and staged catalog mapping. Check that the generated contract matches Fleet. Remove retired app-local workflows and helper scripts from the derived copy.
- [ ] Run [local checks](../AGENTS.md#validate-the-derived-copy) and the actual app tests. Establish `aio-fleet / required` from the expected issuer. Check the [repository settings](repo-settings.md).

## Before promotion

- [ ] Check [the active route](https://github.com/wgross19/aio-fleet/blob/main/production.json) and [release model](https://github.com/wgross19/aio-fleet/blob/main/docs/release-model.md). A new app requires explicit publisher enrollment and a reviewed first-release path. Document missing history honestly.
- [ ] Confirm the current source and release commits, dependency changes, generated changelog and XML `Changes` agree. Distinguish a wrapper revision from an upstream change.
- [ ] Test a fresh install, real operation, restart and recreation with persistent writes on every advertised architecture. Check resource use, diagnostics, redaction, invalid inputs and cleanup. Record what ran and which tests were skipped.
- [ ] For an update, compare prior stable releases and later manual digests with the actual installed image. Exercise populated saved settings in isolated copies. Verify interruption recovery and independent restore of the old image, data and credentials.
- [ ] Link the app's update guide, including stop conditions and rollback. Verify release evidence, independent review, package access and protected approval for the selected path. Never reuse a rehearsal as production qualification.

## Catalog review and delivery

- [ ] Confirm the intended public image and native digests in both registries, release identity, service behavior and rollback evidence. Check clean pulls with no private registry login.
- [ ] Verify a real Unraid install and a saved-settings update when applicable. Capture any host testing still outstanding. A Docker harness alone leaves that check open.
- [ ] Review the matching XML and icon in `awesome-unraid`. For a new listing also review catalog indexes, image counts and pinned validator support. Confirm `validate-catalog` on the exact PR and merged commit.
- [ ] Compare the fresh primary Community Applications listing and linked files. Confirm the overview, support destination, WebUI, defaults, masks and paths users receive.
- [ ] Record public release and catalog links, remaining limitations and the support path. Obtain approval for any external announcement.

## Qualification scope

Define the native user operation, saved settings, state boundaries, recovery proof and failure cases before enrollment. A first release needs a separate decision on absent history and initial catalog assets. Never copy another app’s source exception, migration list or evidence. Follow the [Fleet procedure](https://github.com/wgross19/aio-fleet/blob/main/docs/production.md) in force. Unknown changes require full coverage. Recheck delivery after catalog lag without rebuilding the image.
