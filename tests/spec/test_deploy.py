from pathlib import Path

import pytest

from tests.deploy_command import DeployCommand
from tests.installed_admission_hook import InstalledAdmissionHook


@pytest.mark.macos
def test_should_deploy_to_macos(
    deploy: DeployCommand,
    installed_admission_hook: InstalledAdmissionHook,
    checkout: Path,
    home: Path,
    environment: dict[str, str],
) -> None:
    # Arrange
    original_config = read_config(checkout=checkout)

    # Act
    deploy(platform="mac", environment=environment)

    # Assert
    assert_links_lead_to_checkout(
        links=[
            ".bash_profile",
            ".bashrc",
            ".zshrc",
            ".zprofile",
            ".zshenv",
            ".zlogout",
            ".vimrc",
            ".ideavimrc",
            ".claude/CLAUDE.md",
            ".claude/rules",
            ".claude/skills/merged",
            ".config",
            "Library/Preferences/io.rancherdesktop.profile.locked.plist",
        ],
        home=home,
        checkout=checkout,
    )
    assert_git_settings_stayed_out_of_checkout(
        original_config=original_config, home=home, checkout=checkout
    )
    assert_installed_admission_hook_works(
        installed_admission_hook=installed_admission_hook,
        working_directory=checkout,
        environment=environment,
    )


def test_should_deploy_to_linux(
    deploy: DeployCommand,
    installed_admission_hook: InstalledAdmissionHook,
    checkout: Path,
    home: Path,
    environment: dict[str, str],
) -> None:
    # Arrange
    original_config = read_config(checkout=checkout)

    # Act
    deploy(platform="linux", environment=environment)

    # Assert
    assert_links_lead_to_checkout(
        links=[
            ".bash_profile",
            ".bashrc",
            ".zshrc",
            ".zprofile",
            ".zshenv",
            ".zlogout",
            ".vimrc",
            ".config",
        ],
        home=home,
        checkout=checkout,
    )
    assert_git_settings_stayed_out_of_checkout(
        original_config=original_config, home=home, checkout=checkout
    )
    assert_installed_admission_hook_works(
        installed_admission_hook=installed_admission_hook,
        working_directory=checkout,
        environment=environment,
    )


def read_config(checkout: Path) -> dict[Path, bytes]:
    return {
        path: path.read_bytes()
        for path in (checkout / ".config").rglob("*")
        if path.is_file()
    }


def assert_links_lead_to_checkout(links: list[str], home: Path, checkout: Path) -> None:
    destinations = {link: (home / link).resolve() for link in links}
    assert destinations == {link: (checkout / link).resolve() for link in links}


def assert_git_settings_stayed_out_of_checkout(
    original_config: dict[Path, bytes], home: Path, checkout: Path
) -> None:
    assert (home / ".gitconfig").is_file()
    current_config = read_config(checkout=checkout)
    assert {path: current_config.get(path) for path in original_config} == (
        original_config
    )


def assert_installed_admission_hook_works(
    installed_admission_hook: InstalledAdmissionHook,
    working_directory: Path,
    environment: dict[str, str],
) -> None:
    decision = installed_admission_hook.decide(
        command='gh issue create --title "Checking that claude-gh-admission-hook was installed correctly"',
        working_directory=working_directory,
        environment=environment,
    )
    assert decision == "deny"
