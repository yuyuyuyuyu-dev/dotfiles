from collections.abc import Mapping
from pathlib import Path
from typing import Callable

from deploy.shared.deploy_configs import deploy_configs
from deploy.shared.setup_bash import setup_bash
from deploy.shared.setup_claude_gh_admission_hook import setup_claude_gh_admission_hook
from deploy.shared.setup_git import setup_git
from deploy.shared.setup_vim import setup_vim
from deploy.shared.setup_zsh import setup_zsh


def deploy_to_linux(
    home: Path,
    dotfiles: Path,
    environment: Mapping[str, str],
    ask: Callable[[str], str],
) -> None:
    print("Starting deployment for Linux...")

    setup_bash(home=home, dotfiles=dotfiles, ask=ask)
    setup_zsh(home=home, dotfiles=dotfiles, ask=ask)

    setup_git(home=home, environment=environment)

    setup_vim(home=home, dotfiles=dotfiles, ask=ask)

    deploy_configs(home=home, dotfiles=dotfiles, ask=ask)

    setup_claude_gh_admission_hook(home=home, environment=environment)

    print("\nLinux deployment finished.")
