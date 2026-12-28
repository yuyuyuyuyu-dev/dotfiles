import subprocess


def test_keeps_topgrade_from_updating_the_operating_system(deploy, environment):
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
    assert "System update" not in dry_run
