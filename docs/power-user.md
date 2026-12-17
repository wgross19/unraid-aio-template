# Write the advanced configuration guide

Replace this page in the derived application. Document the tested product and its supported version. Explain which settings apply at first boot, which are reread on startup and which are persisted by upstream. Omit features the package does not implement.

## Decide where to configure a feature

For each optional service, show its default, when a user might change it, the minimum fields, how to verify the change and how to reverse it. Explain whether the upstream UI, native config file, saved Unraid setting, generated credential or wrapper default wins. Test absent, empty, explicit and previously saved values after recreation. Preserve the user's choice during an upgrade.

The starter demonstrates a generated secret under `/config/aio` and an `APP_SECRET_KEY` override. It does not include an operating database or model service. Inspect the [bootstrap](../rootfs/etc/cont-init.d/01-bootstrap.sh) and [sample service](../rootfs/etc/services.d/app/run) before replacing them. A real service must treat user-writable values as data and keep credentials out of logs.

## Include only applicable sections

| Topic | Explain and verify |
| --- | --- |
| Internal services | Which services start together, their readiness, what can run externally and which data needs a consistent backup |
| Local or hosted AI | Required endpoint format, network reachability, model identity, credentials, vector dimensions, data sent off-host and any charges. Never silently fall back to a paid service. |
| Networking | Container listener, host port, URL, authentication, trusted proxy settings and TLS assumptions. Distinguish the container's loopback from a server on the LAN. |
| Storage | All host mappings and access modes, ownership, ephemeral caches, growth, read-only shares, consistent backup and independent restore |
| Optional work | Worker queues, scheduling, telemetry, enabled integrations, failure behavior and a safe way to turn each off |

Link to the derived app's upgrade and recovery guide. Test the instructions against the exact target image on a clean install and a saved installation. Use synthetic values and keep screenshots free of sensitive information.
