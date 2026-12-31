from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

Platform = Literal["mac", "linux", "android"]


@dataclass(frozen=True)
class DeployCommand:
    checkout: Path
    default_environment: dict[str, str]

    def __call__(
        self,
        platform: Platform,
        answer: str = "",
        environment: dict[str, str] | None = None,
    ) -> None:
        subprocess.run(
            [sys.executable, "-m", "deploy", platform],
            cwd=self.checkout,
            env=self.default_environment if environment is None else environment,
            input=answer,
            text=True,
            check=True,
        )
