import os
import subprocess
from collections.abc import Mapping
from pathlib import Path


def setup_git(home: Path, environment: Mapping[str, str]) -> None:
    print("--- Setting up common Git configurations ---")

    gitconfig_path = os.path.join(home, ".gitconfig")
    if not os.path.exists(gitconfig_path):
        print(f"  Creating empty {gitconfig_path}")
        open(gitconfig_path, "a").close()

    subprocess.run(
        ["git", "config", "--global", "core.pager", "LESSCHARSET=utf-8 less -cmN"],
        check=True,
        env=environment,
    )
    print("  Set git config core.pager.")

    subprocess.run(
        ["git", "config", "--global", "core.autocrlf", "input"],
        check=True,
        env=environment,
    )
    print("  Set git config core.autocrlf.")

    print("--- Common Git setup complete ---\n")
