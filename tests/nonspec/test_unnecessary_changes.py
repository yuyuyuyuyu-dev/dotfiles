import subprocess
from pathlib import Path

import pytest

DOCKERFILE = Path(__file__).with_name("fresh-android.Dockerfile")


def run_docker(*arguments):
    return subprocess.run(
        ["docker", *arguments], check=True, stdout=subprocess.PIPE, text=True
    ).stdout.strip()


@pytest.fixture
def fresh_android_image(checkout):
    image = run_docker("build", "--quiet", "--file", str(DOCKERFILE), str(checkout))
    yield image
    run_docker("rmi", "--force", image)


@pytest.fixture
def fresh_android_container(fresh_android_image):
    container = run_docker(
        "create",
        fresh_android_image,
        "sh",
        "-e",
        "-c",
        "mkdir /home/fresh && HOME=/home/fresh python3 -m deploy android",
    )
    yield container
    run_docker("rm", "--force", container)


def test_changes_nothing_on_android_but_the_files_it_deploys(fresh_android_container):
    # Act
    run_docker("start", "--attach", fresh_android_container)

    # Assert
    changes = run_docker("diff", fresh_android_container).splitlines()
    outside_the_checkout = {
        change
        for change in changes
        if not change.split(" ", maxsplit=1)[1].startswith("/workdir")
    }
    assert outside_the_checkout == {
        "C /home",
        "A /home/fresh",
        "A /home/fresh/.bash_profile",
        "A /home/fresh/.bashrc",
        "A /home/fresh/.gitconfig",
        "A /home/fresh/.vimrc",
    }
