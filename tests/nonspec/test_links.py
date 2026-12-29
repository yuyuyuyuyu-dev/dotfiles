import pytest


@pytest.mark.parametrize(
    "platform",
    [pytest.param("mac", marks=pytest.mark.macos), "linux", "android"],
)
def test_deploys_again_without_asking_anything(deploy, platform):
    # Arrange
    deploy(platform=platform)

    # Act & Assert
    deploy(platform=platform)


@pytest.mark.parametrize(
    ("deployed", "existing_file"),
    [
        pytest.param(".vimrc", ".vimrc", id="file"),
        pytest.param(".config", ".config/mine", id="directory"),
    ],
)
def test_replaces_what_is_already_in_place_once_the_user_agrees(
    deploy, checkout, home, deployed, existing_file
):
    # Arrange
    (home / existing_file).parent.mkdir(exist_ok=True)
    (home / existing_file).write_text("mine")

    # Act
    deploy(platform="linux", answer="y\n")

    # Assert
    assert (home / deployed).resolve() == (checkout / deployed).resolve()


@pytest.mark.parametrize(
    ("kept", "existing_file"),
    [
        pytest.param(".vimrc", ".vimrc", id="file"),
        pytest.param(".config", ".config/mine", id="directory"),
    ],
)
def test_keeps_what_is_already_in_place_when_the_user_declines_and_deploys_the_rest(
    deploy, checkout, home, kept, existing_file
):
    # Arrange
    (home / existing_file).parent.mkdir(exist_ok=True)
    (home / existing_file).write_text("mine")

    # Act
    deploy(platform="linux", answer="n\n")

    # Assert
    assert not (home / kept).is_symlink()
    assert (home / existing_file).read_text() == "mine"
    assert (home / ".bashrc").resolve() == (checkout / ".bashrc").resolve()


def test_points_a_link_that_leads_elsewhere_back_to_the_checkout_without_asking(
    deploy, checkout, home, tmp_path
):
    # Arrange
    elsewhere = tmp_path / "elsewhere"
    elsewhere.touch()
    (home / ".vimrc").symlink_to(elsewhere)

    # Act
    deploy(platform="linux")

    # Assert
    assert (home / ".vimrc").resolve() == (checkout / ".vimrc").resolve()


def test_deploys_everything_else_when_kotoribin_is_missing(
    deploy, checkout, home, environment_without_kotoribin
):
    # Act
    deploy(platform="linux", environment=environment_without_kotoribin)

    # Assert
    links = [
        ".bash_profile",
        ".bashrc",
        ".zshrc",
        ".zprofile",
        ".zshenv",
        ".zlogout",
        ".vimrc",
        ".config",
    ]
    assert {link: (home / link).resolve() for link in links} == {
        link: (checkout / link).resolve() for link in links
    }


def test_links_the_android_configuration_files_to_the_checkout(deploy, checkout, home):
    # Act
    deploy(platform="android")

    # Assert
    links = [".bash_profile", ".bashrc", ".vimrc"]
    assert {link: (home / link).resolve() for link in links} == {
        link: (checkout / link).resolve() for link in links
    }
