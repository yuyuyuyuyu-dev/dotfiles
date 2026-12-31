from collections.abc import Mapping
from pathlib import Path
from typing import Callable

from deploy.handlers.deploy_to_android import deploy_to_android
from deploy.handlers.deploy_to_linux import deploy_to_linux
from deploy.handlers.deploy_to_mac import deploy_to_mac

HANDLERS_BY_PLATFORM = {
    "android": deploy_to_android,
    "linux": deploy_to_linux,
    "mac": deploy_to_mac,
}


def deploy(
    platform: str,
    home: Path,
    dotfiles: Path,
    environment: Mapping[str, str],
    ask: Callable[[str], str],
) -> None:
    handler = HANDLERS_BY_PLATFORM[platform]
    handler(
        home=home,
        dotfiles=dotfiles,
        environment={**environment, "HOME": str(home)},
        ask=ask,
    )
