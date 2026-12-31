import json
import subprocess
from pathlib import Path

import pytest

from deploy.deploy import deploy


@pytest.mark.macos
def test_should_deploy_to_macos(
    home: Path, checkout: Path, environment: dict[str, str]
) -> None:
    # Act
    deploy(
        platform="mac",
        home=home,
        dotfiles=checkout,
        environment=environment,
        ask=pytest.fail,
    )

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
    assert_installed_admission_hook_works(home=home, environment=environment)


def test_should_deploy_to_linux(
    home: Path, checkout: Path, environment: dict[str, str]
) -> None:
    # Act
    deploy(
        platform="linux",
        home=home,
        dotfiles=checkout,
        environment=environment,
        ask=pytest.fail,
    )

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
    assert_installed_admission_hook_works(home=home, environment=environment)


def assert_links_lead_to_checkout(links: list[str], home: Path, checkout: Path) -> None:
    destinations = {link: (home / link).resolve() for link in links}
    assert destinations == {link: (checkout / link).resolve() for link in links}


def assert_installed_admission_hook_works(
    home: Path, environment: dict[str, str]
) -> None:
    command = 'gh issue create --title "Checking that claude-gh-admission-hook was installed correctly"'
    answer = subprocess.run(
        [home / ".kotoribin" / "bin" / "claude-gh-admission-hook"],
        cwd=home,
        env=environment,
        input=json.dumps({"tool_name": "Bash", "tool_input": {"command": command}}),
        stdout=subprocess.PIPE,
        text=True,
        check=True,
    ).stdout
    assert json.loads(answer)["hookSpecificOutput"]["permissionDecision"] == "deny"
