import argparse
import os
from pathlib import Path
from typing import get_args

from deploy.deploy import Platform, deploy


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Deploy dotfiles to a specified platform."
    )
    parser.add_argument(
        "platform", choices=get_args(Platform), help="Platform to deploy to"
    )

    deploy(
        platform=parser.parse_args().platform,
        home=Path.home(),
        dotfiles=Path(__file__).absolute().parents[1],
        environment=os.environ,
        ask=input,
    )


if __name__ == "__main__":
    main()
