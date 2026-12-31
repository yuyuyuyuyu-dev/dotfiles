import os
import shutil
import subprocess
from pathlib import Path

import pytest

from tests.deploy_command import DeployCommand
from tests.installed_admission_hook import InstalledAdmissionHook

REPOSITORY = Path(__file__).resolve().parents[1]


@pytest.fixture
def checkout(tmp_path: Path) -> Path:
    listing = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=REPOSITORY,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    copy = tmp_path / "checkout"
    for name in filter(None, listing.split("\0")):
        source = REPOSITORY / name
        if source.is_file():
            destination = copy / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
    return copy


@pytest.fixture
def home(tmp_path: Path) -> Path:
    directory = tmp_path / "home"
    directory.mkdir()
    return directory


@pytest.fixture
def environment(home: Path) -> dict[str, str]:
    inherited = {
        name: value for name, value in os.environ.items() if name != "XDG_CONFIG_HOME"
    }
    return {**inherited, "HOME": str(home)}


@pytest.fixture
def environment_without_kotoribin(environment: dict[str, str]) -> dict[str, str]:
    directories = [
        directory
        for directory in environment["PATH"].split(os.pathsep)
        if shutil.which("kotoribin", path=directory) is None
    ]
    return {**environment, "PATH": os.pathsep.join(directories)}


@pytest.fixture
def deploy(
    checkout: Path, environment_without_kotoribin: dict[str, str]
) -> DeployCommand:
    return DeployCommand(
        checkout=checkout, default_environment=environment_without_kotoribin
    )


@pytest.fixture
def installed_admission_hook(home: Path) -> InstalledAdmissionHook:
    return InstalledAdmissionHook(
        executable=home / ".kotoribin" / "bin" / "claude-gh-admission-hook"
    )
