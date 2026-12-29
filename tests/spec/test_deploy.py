import pytest


@pytest.mark.parametrize(
    ("platform", "links"),
    [
        pytest.param(
            "mac",
            [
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
            ],
            marks=pytest.mark.macos,
            id="macOS",
        ),
        pytest.param(
            "linux",
            [
                ".bash_profile",
                ".bashrc",
                ".zshrc",
                ".zprofile",
                ".zshenv",
                ".zlogout",
                ".vimrc",
                ".config",
            ],
            id="Linux",
        ),
    ],
)
def test_should_deploy_to(
    deploy, decide_with_admission_hook, checkout, home, environment, platform, links
):
    # Arrange
    config_files = [
        path for path in (checkout / ".config").rglob("*") if path.is_file()
    ]
    original_config = {path: path.read_bytes() for path in config_files}

    # Act
    deploy(platform=platform, environment=environment)

    # Assert
    assert {link: (home / link).resolve() for link in links} == {
        link: (checkout / link).resolve() for link in links
    }
    assert (home / ".gitconfig").is_file()
    assert {path: path.read_bytes() for path in config_files} == original_config
    assert (
        decide_with_admission_hook(
            command='gh issue create --title "Checking that claude-gh-admission-hook was installed correctly"',
            working_directory=checkout,
            environment=environment,
        )
        == "deny"
    )


def test_should_change_nothing_but_the_files_it_deploys(deploy_to_a_fresh_machine):
    # Act
    changes = deploy_to_a_fresh_machine(platform="linux")

    # Assert
    assert changes == {
        "C /home",
        "A /home/fresh",
        "A /home/fresh/.bash_profile",
        "A /home/fresh/.bashrc",
        "A /home/fresh/.config",
        "A /home/fresh/.gitconfig",
        "A /home/fresh/.vimrc",
        "A /home/fresh/.zlogout",
        "A /home/fresh/.zprofile",
        "A /home/fresh/.zshenv",
        "A /home/fresh/.zshrc",
    }
