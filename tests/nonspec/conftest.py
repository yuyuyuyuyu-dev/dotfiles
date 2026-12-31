import os
import shutil

import pytest


@pytest.fixture
def environment_without_kotoribin(environment: dict[str, str]) -> dict[str, str]:
    directories = [
        directory
        for directory in environment["PATH"].split(os.pathsep)
        if shutil.which("kotoribin", path=directory) is None
    ]
    return {**environment, "PATH": os.pathsep.join(directories)}
