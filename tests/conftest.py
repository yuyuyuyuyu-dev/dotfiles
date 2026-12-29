import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY = Path(__file__).resolve().parents[1]


@pytest.fixture
def checkout(tmp_path):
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
def home(tmp_path):
    directory = tmp_path / "home"
    directory.mkdir()
    return directory


@pytest.fixture
def environment(home):
    inherited = {
        name: value for name, value in os.environ.items() if name != "XDG_CONFIG_HOME"
    }
    return {**inherited, "HOME": str(home)}


@pytest.fixture
def environment_without_kotoribin(environment):
    directories = [
        directory
        for directory in environment["PATH"].split(os.pathsep)
        if shutil.which("kotoribin", path=directory) is None
    ]
    return {**environment, "PATH": os.pathsep.join(directories)}


@pytest.fixture
def deploy(checkout, environment_without_kotoribin):
    def run(platform, answer="", environment=environment_without_kotoribin):
        subprocess.run(
            [sys.executable, "-m", "deploy", platform],
            cwd=checkout,
            env=environment,
            input=answer,
            text=True,
            check=True,
        )

    return run


@pytest.fixture
def decide_with_admission_hook(home):
    def decide(command, working_directory, environment):
        answer = subprocess.run(
            [home / ".kotoribin" / "bin" / "claude-gh-admission-hook"],
            cwd=working_directory,
            env=environment,
            input=json.dumps({"tool_name": "Bash", "tool_input": {"command": command}}),
            stdout=subprocess.PIPE,
            text=True,
            check=True,
        ).stdout
        if not answer:
            return "pass"
        return json.loads(answer)["hookSpecificOutput"]["permissionDecision"]

    return decide


def run_docker(*arguments):
    return subprocess.run(
        ["docker", *arguments], check=True, stdout=subprocess.PIPE, text=True
    ).stdout.strip()


@pytest.fixture
def fresh_machine_image(checkout):
    dockerfile = Path(__file__).with_name("fresh-machine.Dockerfile")
    image = run_docker("build", "--quiet", "--file", str(dockerfile), str(checkout))
    yield image
    run_docker("rmi", "--force", image)


@pytest.fixture
def deploy_to_a_fresh_machine(fresh_machine_image):
    containers = []

    def run(platform):
        container = run_docker(
            "create",
            fresh_machine_image,
            "sh",
            "-e",
            "-c",
            f"mkdir /home/fresh && HOME=/home/fresh python3 -m deploy {platform}",
        )
        containers.append(container)
        run_docker("start", "--attach", container)
        return {
            change
            for change in run_docker("diff", container).splitlines()
            if not change.split(" ", maxsplit=1)[1].startswith("/workdir")
        }

    yield run
    for container in containers:
        run_docker("rm", "--force", container)
