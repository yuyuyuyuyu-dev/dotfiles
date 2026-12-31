import json
import os
import subprocess
from pathlib import Path

import pytest

from deploy.deploy import deploy

GITHUB = Path(__file__).with_name(
    "github-that-holds-drafts-in-a-repository-the-user-owns"
)


@pytest.fixture
def repository_on_a_topic_branch(tmp_path: Path) -> Path:
    repository = tmp_path / "repository"
    remote = tmp_path / "remote.git"

    def git(*arguments: str) -> None:
        subprocess.run(["git", *arguments], cwd=repository, check=True)

    repository.mkdir()
    git("init", "--quiet", "--initial-branch=main")
    (repository / "file").touch()
    git("add", "file")
    git(
        "-c",
        "user.name=x",
        "-c",
        "user.email=x@example.com",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "--quiet",
        "--message=x",
    )
    git("clone", "--quiet", "--bare", ".", str(remote))
    git("remote", "add", "origin", str(remote))
    git("switch", "--quiet", "--create", "feat/x")
    return repository


def test_deploys_a_configuration_that_the_admission_hook_follows(
    home: Path,
    checkout: Path,
    environment: dict[str, str],
    repository_on_a_topic_branch: Path,
) -> None:
    # Arrange
    environment_with_github = {
        **environment,
        "PATH": os.pathsep.join([str(GITHUB), environment["PATH"]]),
    }
    expected_decisions = {
        "git push -u origin refs/heads/feat/x": "pass",
        "git push --force-with-lease -u origin refs/heads/feat/x": "ask",
        "git push origin refs/heads/main": "deny",
        "git push origin refs/tags/v1.0.0": "deny",
        "gh pr create -R github.com/owner/repo --draft --title x --body y": "ask",
        "gh pr create -R github.com/owner/repo --title x --body y": "deny",
        "gh pr edit 5 -R github.com/owner/repo --body z": "ask",
        "gh release create v1.0.0 -R github.com/owner/repo --draft --title x --notes y": "ask",
        "gh release create v1.0.0 -R github.com/owner/repo --title x --notes y": "deny",
        "gh release edit v1.0.0 -R github.com/owner/repo --notes z": "ask",
    }

    # Act
    deploy(
        platform="linux",
        home=home,
        dotfiles=checkout,
        environment=environment_with_github,
        ask=pytest.fail,
    )

    # Assert
    def decide(command: str) -> str:
        answer = subprocess.run(
            [home / ".kotoribin" / "bin" / "claude-gh-admission-hook"],
            cwd=repository_on_a_topic_branch,
            env=environment_with_github,
            input=json.dumps({"tool_name": "Bash", "tool_input": {"command": command}}),
            stdout=subprocess.PIPE,
            text=True,
            check=True,
        ).stdout
        if not answer:
            return "pass"
        return str(json.loads(answer)["hookSpecificOutput"]["permissionDecision"])

    decisions = {command: decide(command=command) for command in expected_decisions}
    assert decisions == expected_decisions
