import os
from pathlib import Path
from typing import Callable

from deploy.shared.create_symlink_safely import create_symlink_safely

locked_profile_path = os.path.join(
    "Library", "Preferences", "io.rancherdesktop.profile.locked.plist"
)


def setup_rancher_desktop(
    home: Path, dotfiles: Path, ask: Callable[[str], str]
) -> None:
    print("--- Setting up Rancher Desktop locked profile ---")

    source_path = os.path.join(dotfiles, locked_profile_path)
    dest_path = os.path.join(home, locked_profile_path)

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    create_symlink_safely(source_path=source_path, dest_path=dest_path, ask=ask)

    print("--- Rancher Desktop setup complete ---\n")
