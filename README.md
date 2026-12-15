# Unraid AIO App Template

Starter repository for creating one Unraid AIO application package in the Unraid App Factory.

This template provides:

- A Dockerfile wrapper pattern.
- `s6-overlay` runtime supervision.
- An Unraid Community Applications XML template.
- Root filesystem initialization and service examples.
- Integration test scaffolding.
- Public-repository documentation and support files.
- The `.aio-fleet.yml` contract used by the central App Factory.

## Create an app

1. Create a new repository from this template.
2. Replace the placeholder Dockerfile and runtime commands.
3. Rename and customize `template-aio.xml`.
4. Replace the icon and application documentation.
5. Replace the starter tests with real lifecycle checks.
6. Register the repository in `aio-fleet/fleet.yml`.
7. Export the generated `.aio-fleet.yml` contract.
8. Run central validation before publishing an image.

Keep application-specific runtime behavior in the app repository. Keep shared validation, release, registry, upstream, and catalog behavior in the App Factory.

## Local diagnostics

Run these commands in an Unraid terminal. Substitute your container name if you changed it.

```bash
docker exec template-aio aio version
docker exec template-aio aio config validate
docker exec template-aio aio doctor
docker exec template-aio aio diagnostics export > template-aio-diagnostics.json
```

The configuration check inspects settings and mount presence. Doctor also checks local listeners. A notice is advisory. An error returns a nonzero status. Use `aio doctor --json` for scripts. A listening port does not prove an end-to-end application request, and Docker volumes can be anonymous. Verify host mappings before recreating a container.

The export includes only fixed check names, outcomes and advice. It omits log contents, credentials, host paths and user files. Review the local JSON before sharing it. The command uploads nothing.
