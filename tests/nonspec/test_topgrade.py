import subprocess
from pathlib import Path

import pytest

from deploy.deploy import deploy


@pytest.mark.macos
def test_keeps_topgrade_from_updating_macos(
    home: Path,
    checkout: Path,
    environment_without_kotoribin: dict[str, str],
) -> None:
    # Arrange
    deploy(
        platform="mac",
        home=home,
        dotfiles=checkout,
        environment=environment_without_kotoribin,
        ask=pytest.fail,
    )

    # Act
    dry_run = subprocess.run(
        ["topgrade", "--dry-run", "--no-ask-retry"],
        env=environment_without_kotoribin,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        text=True,
        check=True,
    ).stdout

    # Assert
    assert "Dry running" in dry_run
    assert "softwareupdate" not in dry_run
