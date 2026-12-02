import os

from deploy.shared.create_symlink_safely import create_symlink_safely
from deploy.shared.paths import DOTFILES_ROOT, HOME_DIR

locked_profile_path = os.path.join(
    "Library", "Preferences", "io.rancherdesktop.profile.locked.plist"
)


def setup_rancher_desktop():
    print("--- Setting up Rancher Desktop locked profile ---")

    source_path = os.path.join(DOTFILES_ROOT, locked_profile_path)
    dest_path = os.path.join(HOME_DIR, locked_profile_path)

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    create_symlink_safely(source_path=source_path, dest_path=dest_path)

    print("--- Rancher Desktop setup complete ---\n")


if __name__ == "__main__":
    setup_rancher_desktop()
