import argparse
import os
from pathlib import Path

from deploy.deploy import deploy


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Deploy dotfiles to a specified platform."
    )
    subparsers = parser.add_subparsers(
        dest="platform", required=True, help="Platform to deploy to"
    )
    subparsers.add_parser("android", help="Deploy to Android")
    subparsers.add_parser("linux", help="Deploy to Linux")
    subparsers.add_parser("mac", help="Deploy to Mac")

    deploy(
        platform=parser.parse_args().platform,
        home=Path.home(),
        dotfiles=Path(__file__).absolute().parents[1],
        environment=os.environ,
        ask=input,
    )


if __name__ == "__main__":
    main()
