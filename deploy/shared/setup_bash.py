import os
from pathlib import Path
from typing import Callable

from deploy.shared.create_symlink_safely import create_symlink_safely

bash_files = [
    ".bash_profile",
    ".bashrc",
]


def setup_bash(home: Path, dotfiles: Path, ask: Callable[[str], str]) -> None:
    print("--- Setting up Bash configurations ---")
    for bash_file in bash_files:
        source_path = os.path.join(dotfiles, bash_file)
        dest_path = os.path.join(home, bash_file)
        create_symlink_safely(source_path=source_path, dest_path=dest_path, ask=ask)
    print("--- Bash setup complete ---\n")
