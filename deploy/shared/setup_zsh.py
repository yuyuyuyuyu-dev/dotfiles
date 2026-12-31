import os
from pathlib import Path
from typing import Callable

from deploy.shared.create_symlink_safely import create_symlink_safely

zsh_files = [
    ".zshrc",
    ".zprofile",
    ".zshenv",
    ".zlogout",
]


def setup_zsh(home: Path, dotfiles: Path, ask: Callable[[str], str]) -> None:
    print("--- Setting up Zsh configurations ---")
    for zsh_file in zsh_files:
        source_path = os.path.join(dotfiles, zsh_file)
        dest_path = os.path.join(home, zsh_file)
        create_symlink_safely(source_path=source_path, dest_path=dest_path, ask=ask)
    print("--- Zsh setup complete ---\n")
