import os
import subprocess
from collections.abc import Mapping
from pathlib import Path
from typing import Callable

from deploy.shared.setup_bash import setup_bash
from deploy.shared.setup_git import setup_git
from deploy.shared.setup_vim import setup_vim


def deploy_to_android(
    home: Path,
    dotfiles: Path,
    environment: Mapping[str, str],
    ask: Callable[[str], str],
) -> None:
    print("Starting deployment for Android...")

    setup_bash(home=home, dotfiles=dotfiles, ask=ask)
    setup_git(home=home, environment=environment)

    _setup_git_for_platform(home=home, dotfiles=dotfiles, environment=environment)

    setup_vim(home=home, dotfiles=dotfiles, ask=ask)

    print("\nAndroid deployment finished.")


def _setup_git_for_platform(
    home: Path, dotfiles: Path, environment: Mapping[str, str]
) -> None:
    print("--- Setting up platform specific Git configurations (Android) ---")

    subprocess.run(
        ["git", "config", "--global", "init.defaultBranch", "main"],
        check=True,
        env=environment,
    )
    print("  Set git config init.defaultBranch.")

    subprocess.run(
        [
            "git",
            "config",
            "--global",
            "user.signingkey",
            os.path.join(home, ".ssh/id_ed25519.pub"),
        ],
        check=True,
        env=environment,
    )
    print("  Set git config user.signingkey.")

    subprocess.run(
        ["git", "config", "--global", "alias.diff", "diff -w"],
        check=True,
        env=environment,
    )
    print("  Set git config alias.diff.")

    subprocess.run(
        [
            "git",
            "config",
            "--global",
            "core.excludesFile",
            os.path.join(dotfiles, ".config/git/ignore"),
        ],
        check=True,
        env=environment,
    )
    print("  Set git config core.excludesFile.")

    subprocess.run(
        ["git", "config", "--global", "alias.root", "rev-parse --show-toplevel"],
        check=True,
        env=environment,
    )
    print("  Set git config alias.root.")

    subprocess.run(
        ["git", "config", "--global", "pull.ff", "true"], check=True, env=environment
    )
    print("  Set git config pull.ff.")

    subprocess.run(
        ["git", "config", "--global", "commit.gpgsign", "true"],
        check=True,
        env=environment,
    )
    print("  Set git config commit.gpgsign.")
    subprocess.run(
        ["git", "config", "--global", "gpg.format", "ssh"], check=True, env=environment
    )
    print("  Set git config gpg.format.")

    subprocess.run(
        ["git", "config", "--global", "alias.pull", "pull -p"],
        check=True,
        env=environment,
    )
    print("  Set git config alias.pull.")
    subprocess.run(
        ["git", "config", "--global", "alias.fetch", "fetch -p"],
        check=True,
        env=environment,
    )
    print("  Set git config alias.fetch.")

    print("--- Platform specific Git setup complete (Android) ---\n")
