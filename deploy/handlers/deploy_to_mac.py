from collections.abc import Mapping
from pathlib import Path
from typing import Callable

from deploy.shared.deploy_configs import deploy_configs
from deploy.shared.setup_bash import setup_bash
from deploy.shared.setup_claude import setup_claude
from deploy.shared.setup_claude_gh_admission_hook import setup_claude_gh_admission_hook
from deploy.shared.setup_git import setup_git
from deploy.shared.setup_ideavim import setup_ideavim
from deploy.shared.setup_rancher_desktop import setup_rancher_desktop
from deploy.shared.setup_topgrade import setup_topgrade_for_mac
from deploy.shared.setup_vim import setup_vim
from deploy.shared.setup_zsh import setup_zsh


def deploy_to_mac(
    home: Path,
    dotfiles: Path,
    environment: Mapping[str, str],
    ask: Callable[[str], str],
) -> None:
    print("Starting deployment for macOS...")

    setup_bash(home=home, dotfiles=dotfiles, ask=ask)
    setup_zsh(home=home, dotfiles=dotfiles, ask=ask)

    setup_git(home=home, environment=environment)

    setup_vim(home=home, dotfiles=dotfiles, ask=ask)
    setup_ideavim(home=home, dotfiles=dotfiles, ask=ask)
    setup_claude(home=home, dotfiles=dotfiles, ask=ask)

    deploy_configs(home=home, dotfiles=dotfiles, ask=ask)

    setup_topgrade_for_mac(home=home, dotfiles=dotfiles, ask=ask)

    setup_rancher_desktop(home=home, dotfiles=dotfiles, ask=ask)

    setup_claude_gh_admission_hook(home=home, environment=environment)

    print("\nmacOS deployment finished.")
