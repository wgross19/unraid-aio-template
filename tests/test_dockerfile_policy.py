from __future__ import annotations

from tests.conftest import REPO_ROOT


def test_starter_platform_matches_native_ci() -> None:
    contract = (REPO_ROOT / ".aio-fleet.yml").read_text()
    workflow = (REPO_ROOT / ".github/workflows/starter-check.yml").read_text()
    targets = [
        line.strip() for line in contract.splitlines() if "publish_platforms:" in line
    ]
    assert targets == ["publish_platforms: linux/amd64"]
    lines = [line.strip() for line in workflow.splitlines()]
    assert [line for line in lines if line.startswith("runs-on:")] == [
        "runs-on: ubuntu-latest"
    ]
    builds = [line for line in lines if line.startswith("- run: docker build ")]
    assert builds == [
        "- run: docker build --progress=plain --platform linux/amd64 -t aio-template:pytest ."
    ]


def test_dockerfile_consumes_shared_aio_base_overlay() -> None:
    dockerfile = (REPO_ROOT / "Dockerfile").read_text()

    assert "FROM dub19/aio-base:s6-3.2.1.0@" in dockerfile  # nosec B101
    assert "COPY --from=aio-base /aio-overlay/ /" in dockerfile  # nosec B101
    assert "aio-harden pre" in dockerfile  # nosec B101
    assert "aio-harden post" in dockerfile  # nosec B101
    assert "apt-get install" not in dockerfile  # nosec B101
    assert "s6-overlay/releases/download" not in dockerfile  # nosec B101
