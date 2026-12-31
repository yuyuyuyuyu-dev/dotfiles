import subprocess
from pathlib import Path

import pytest

from deploy.deploy import Platform, deploy


def test_adds_its_git_settings_while_keeping_the_ones_already_in_gitconfig(
    home: Path,
    checkout: Path,
    environment_without_kotoribin: dict[str, str],
) -> None:
    # Arrange
    gitconfig = home / ".gitconfig"
    subprocess.run(
        ["git", "config", "--file", gitconfig, "user.name", "Someone"], check=True
    )

    # Act
    deploy(
        platform="linux",
        home=home,
        dotfiles=checkout,
        environment=environment_without_kotoribin,
        ask=pytest.fail,
    )

    # Assert
    settings = subprocess.run(
        ["git", "config", "--file", gitconfig, "--list"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    assert sorted(settings) == [
        "core.autocrlf=input",
        "core.pager=LESSCHARSET=utf-8 less -cmN",
        "user.name=Someone",
    ]


def test_makes_git_on_android_ignore_the_files_that_the_ignore_file_lists(
    home: Path,
    checkout: Path,
    environment: dict[str, str],
    tmp_path: Path,
) -> None:
    # Arrange
    repository = tmp_path / "repository"
    subprocess.run(["git", "init", "--quiet", repository], check=True)
    (repository / ".DS_Store").touch()

    # Act
    deploy(
        platform="android",
        home=home,
        dotfiles=checkout,
        environment=environment,
        ask=pytest.fail,
    )

    # Assert
    status = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=repository,
        env=environment,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    assert status == ""


@pytest.mark.parametrize(
    "platform", [pytest.param("mac", marks=pytest.mark.macos), "linux"]
)
def test_keeps_its_git_settings_out_of_the_checkout(
    home: Path,
    checkout: Path,
    environment_without_kotoribin: dict[str, str],
    platform: Platform,
) -> None:
    # Arrange
    (home / ".config").symlink_to(checkout / ".config")
    git_config_in_checkout = checkout / ".config" / "git" / "config"
    original_content = git_config_in_checkout.read_text()

    # Act
    deploy(
        platform=platform,
        home=home,
        dotfiles=checkout,
        environment=environment_without_kotoribin,
        ask=pytest.fail,
    )

    # Assert
    assert git_config_in_checkout.read_text() == original_content
    assert (home / ".gitconfig").is_file()
