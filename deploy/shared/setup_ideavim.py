import os
from pathlib import Path
from typing import Callable

from deploy.shared.create_symlink_safely import create_symlink_safely


def setup_ideavim(home: Path, dotfiles: Path, ask: Callable[[str], str]) -> None:
    print("--- Setting up IdeaVim configuration ---")

    source_path = os.path.join(dotfiles, ".ideavimrc")
    dest_path = os.path.join(home, ".ideavimrc")

    create_symlink_safely(source_path=source_path, dest_path=dest_path, ask=ask)

    print("--- IdeaVim setup complete ---\n")
