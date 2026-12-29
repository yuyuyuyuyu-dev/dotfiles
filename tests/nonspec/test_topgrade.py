import subprocess

import pytest


@pytest.mark.macos
def test_keeps_topgrade_from_updating_macos(deploy, environment):
    # Arrange
    deploy(platform="mac")

    # Act
    dry_run = subprocess.run(
        ["topgrade", "--dry-run", "--no-ask-retry"],
        env=environment,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        text=True,
        check=True,
    ).stdout

    # Assert
    assert "Dry running" in dry_run
    assert "softwareupdate" not in dry_run
