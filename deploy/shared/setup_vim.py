import os
from pathlib import Path
from typing import Callable

from deploy.shared.create_symlink_safely import create_symlink_safely


def setup_vim(home: Path, dotfiles: Path, ask: Callable[[str], str]) -> None:
    print("--- Setting up Vim configuration ---")

    source_path = os.path.join(dotfiles, ".vimrc")
    dest_path = os.path.join(home, ".vimrc")

    create_symlink_safely(source_path=source_path, dest_path=dest_path, ask=ask)

    print("--- Vim setup complete ---\n")
