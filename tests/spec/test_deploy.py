import pytest


@pytest.mark.macos
def test_should_deploy_to_macos(
    deploy, decide_with_admission_hook, checkout, home, environment
):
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
        ],
        home=home,
        checkout=checkout,
    )
    assert_git_settings_stayed_out_of_checkout(
        original_config=original_config, home=home, checkout=checkout
    )
    assert_admission_hook_works(
        decide_with_admission_hook=decide_with_admission_hook,
        working_directory=checkout,
        environment=environment,
    )


def test_should_deploy_to_linux(
    deploy, decide_with_admission_hook, checkout, home, environment
):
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
    assert_admission_hook_works(
        decide_with_admission_hook=decide_with_admission_hook,
        working_directory=checkout,
        environment=environment,
    )


def read_config(checkout):
    return {
        path: path.read_bytes()
        for path in (checkout / ".config").rglob("*")
        if path.is_file()
    }


def assert_links_lead_to_checkout(links, home, checkout):
    destinations = {link: (home / link).resolve() for link in links}
    assert destinations == {link: (checkout / link).resolve() for link in links}


def assert_git_settings_stayed_out_of_checkout(original_config, home, checkout):
    assert (home / ".gitconfig").is_file()
    current_config = read_config(checkout=checkout)
    assert {path: current_config.get(path) for path in original_config} == (
        original_config
    )


def assert_admission_hook_works(
    decide_with_admission_hook, working_directory, environment
):
    decision = decide_with_admission_hook(
        command='gh issue create --title "Checking that claude-gh-admission-hook was installed correctly"',
        working_directory=working_directory,
        environment=environment,
    )
    assert decision == "deny"
