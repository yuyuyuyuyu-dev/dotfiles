import os
from pathlib import Path
from typing import Callable

from deploy.shared.create_symlink_safely import create_symlink_safely


def deploy_configs(home: Path, dotfiles: Path, ask: Callable[[str], str]) -> None:
    print("--- Deploying .config/ directory symlink ---")

    source_path = os.path.join(dotfiles, ".config")
    dest_path = os.path.join(home, ".config")

    create_symlink_safely(source_path=source_path, dest_path=dest_path, ask=ask)

    print("--- .config/ directory deployment complete ---\n")
