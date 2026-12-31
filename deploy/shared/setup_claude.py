import os
from pathlib import Path
from typing import Callable

from deploy.shared.create_symlink_safely import create_symlink_safely


def setup_claude(home: Path, dotfiles: Path, ask: Callable[[str], str]) -> None:
    print("--- Setting up Claude configurations ---")
    os.makedirs(os.path.join(home, ".claude", "skills"), exist_ok=True)
    for name in ("CLAUDE.md", "rules", "skills/merged"):
        create_symlink_safely(
            source_path=os.path.join(dotfiles, ".claude", name),
            dest_path=os.path.join(home, ".claude", name),
            ask=ask,
        )
    print("--- Claude setup complete ---\n")
