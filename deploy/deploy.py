from collections.abc import Mapping
from pathlib import Path
from typing import Callable, Literal

from deploy.handlers.deploy_to_android import deploy_to_android
from deploy.handlers.deploy_to_linux import deploy_to_linux
from deploy.handlers.deploy_to_mac import deploy_to_mac

Platform = Literal["android", "linux", "mac"]


def deploy(
    platform: Platform,
    home: Path,
    dotfiles: Path,
    environment: Mapping[str, str],
    ask: Callable[[str], str],
) -> None:
    environment_with_home = {**environment, "HOME": str(home)}

    if platform == "android":
        deploy_to_android(
            home=home, dotfiles=dotfiles, environment=environment_with_home, ask=ask
        )
    elif platform == "linux":
        deploy_to_linux(
            home=home, dotfiles=dotfiles, environment=environment_with_home, ask=ask
        )
    elif platform == "mac":
        deploy_to_mac(
            home=home, dotfiles=dotfiles, environment=environment_with_home, ask=ask
        )
