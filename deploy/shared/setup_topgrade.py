import os

from deploy.shared.create_symlink_safely import create_symlink_safely
from deploy.shared.paths import DOTFILES_ROOT, HOME_DIR


def setup_topgrade_for_mac():
    print("--- Setting up topgrade for macOS ---")

    source_path = os.path.join(DOTFILES_ROOT, "topgrade", "macos.toml")
    dest_path = os.path.join(HOME_DIR, ".config", "topgrade.d", "macos.toml")

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    create_symlink_safely(source_path=source_path, dest_path=dest_path)

    print("--- topgrade setup complete ---\n")


if __name__ == "__main__":
    setup_topgrade_for_mac()
