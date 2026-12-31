import os
from pathlib import Path
from typing import Callable

from deploy.shared.create_symlink_safely import create_symlink_safely


def setup_topgrade_for_mac(
    home: Path, dotfiles: Path, ask: Callable[[str], str]
) -> None:
    print("--- Setting up topgrade for macOS ---")

    source_path = os.path.join(dotfiles, "topgrade", "macos.toml")
    dest_path = os.path.join(home, ".config", "topgrade.d", "macos.toml")

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    create_symlink_safely(source_path=source_path, dest_path=dest_path, ask=ask)

    print("--- topgrade setup complete ---\n")
