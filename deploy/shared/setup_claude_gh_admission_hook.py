import os
import shutil
import subprocess
import sys
from collections.abc import Mapping
from pathlib import Path

HOOK = "claude-gh-admission-hook"
REPOSITORY = f"https://github.com/yuyuyuyuyu-dev/{HOOK}.git"


def setup_claude_gh_admission_hook(home: Path, environment: Mapping[str, str]) -> None:
    print("--- Setting up the admission hook ---")

    kotoribin = shutil.which("kotoribin", path=environment.get("PATH")) or shutil.which(
        "kotoribin", path=os.path.join(home, ".kotoribin", "bin")
    )
    if kotoribin is None:
        print(f"[SKIP] kotoribin was not found, so {HOOK} was not installed.")
    else:
        print(f"[ACTION] Installing {HOOK} from {REPOSITORY}")
        result = subprocess.run(
            [kotoribin, "install", REPOSITORY], check=False, env=environment
        )
        if result.returncode != 0:
            print(
                f"[ERROR] kotoribin install failed, so {HOOK} is missing or out of date.",
                file=sys.stderr,
            )

    _report_registration(home=home)

    print("--- Admission hook setup complete ---\n")


def _report_registration(home: Path) -> None:
    settings_path = os.path.join(home, ".claude", "settings.json")
    try:
        with open(settings_path, encoding="utf-8") as handle:
            settings = handle.read()
    except OSError:
        settings = ""

    if HOOK in settings:
        return

    print(f"[TODO] {settings_path} does not mention {HOOK} yet, so the hook is idle.")
    print("       Ask Claude Code to register it, for example:")
    print(
        f'       "Register ~/.kotoribin/bin/{HOOK} as a PreToolUse hook for every tool"'
    )
