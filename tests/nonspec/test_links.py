from dataclasses import dataclass
from pathlib import Path

import pytest

from tests.deploy_command import DeployCommand, Platform


@dataclass(frozen=True)
class AlreadyInPlace:
    path: str
    file_with_content: str


FILE_OR_DIRECTORY_ALREADY_IN_PLACE = [
    pytest.param(
        AlreadyInPlace(path=".vimrc", file_with_content=".vimrc"),
        id="file",
    ),
    pytest.param(
        AlreadyInPlace(path=".config", file_with_content=".config/mine"),
        id="directory",
    ),
]


@pytest.mark.parametrize(
    "platform",
    [pytest.param("mac", marks=pytest.mark.macos), "linux", "android"],
)
def test_deploys_again_without_asking_anything(
    deploy: DeployCommand, platform: Platform
) -> None:
    # Arrange
    deploy(platform=platform)

    # Act & Assert
    deploy(platform=platform)


@pytest.mark.parametrize("already_in_place", FILE_OR_DIRECTORY_ALREADY_IN_PLACE)
def test_replaces_what_is_already_in_place_once_the_user_agrees(
    deploy: DeployCommand, checkout: Path, home: Path, already_in_place: AlreadyInPlace
) -> None:
    # Arrange
    existing_file = home / already_in_place.file_with_content
    existing_file.parent.mkdir(exist_ok=True)
    existing_file.write_text("mine")

    # Act
    deploy(platform="linux", answer="y\n")

    # Assert
    replaced = already_in_place.path
    assert (home / replaced).resolve() == (checkout / replaced).resolve()


@pytest.mark.parametrize("already_in_place", FILE_OR_DIRECTORY_ALREADY_IN_PLACE)
def test_keeps_what_is_already_in_place_when_the_user_declines_and_deploys_the_rest(
    deploy: DeployCommand, checkout: Path, home: Path, already_in_place: AlreadyInPlace
) -> None:
    # Arrange
    existing_file = home / already_in_place.file_with_content
    existing_file.parent.mkdir(exist_ok=True)
    existing_file.write_text("mine")

    # Act
    deploy(platform="linux", answer="n\n")

    # Assert
    assert not (home / already_in_place.path).is_symlink()
    assert existing_file.read_text() == "mine"
    assert (home / ".bashrc").resolve() == (checkout / ".bashrc").resolve()


def test_points_a_link_that_leads_elsewhere_back_to_the_checkout_without_asking(
    deploy: DeployCommand, checkout: Path, home: Path, tmp_path: Path
) -> None:
    # Arrange
    elsewhere = tmp_path / "elsewhere"
    elsewhere.touch()
    (home / ".vimrc").symlink_to(elsewhere)

    # Act
    deploy(platform="linux")

    # Assert
    assert (home / ".vimrc").resolve() == (checkout / ".vimrc").resolve()


def test_deploys_everything_else_when_kotoribin_is_missing(
    deploy: DeployCommand,
    checkout: Path,
    home: Path,
    environment_without_kotoribin: dict[str, str],
) -> None:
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


def test_links_the_android_configuration_files_to_the_checkout(
    deploy: DeployCommand, checkout: Path, home: Path
) -> None:
    # Act
    deploy(platform="android")

    # Assert
    links = [".bash_profile", ".bashrc", ".vimrc"]
    assert {link: (home / link).resolve() for link in links} == {
        link: (checkout / link).resolve() for link in links
    }
