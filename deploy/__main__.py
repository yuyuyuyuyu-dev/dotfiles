import argparse
import os
from pathlib import Path

from deploy.deploy import HANDLERS_BY_PLATFORM, deploy


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Deploy dotfiles to a specified platform."
    )
    parser.add_argument(
        "platform", choices=HANDLERS_BY_PLATFORM.keys(), help="Platform to deploy to"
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
