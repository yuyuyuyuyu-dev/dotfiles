import os
import shutil
import subprocess
import sys

from deploy.shared import paths

REPOSITORY = "https://github.com/yuyuyuyuyu-dev/dotfiles.git"
HOOK = "claude-gh-admission-hook"
KOTORIBIN_BIN = os.path.join(paths.HOME_DIR, ".kotoribin", "bin")


def setup_claude_gh_admission_hook():
    print("--- Setting up the admission hook ---")

    kotoribin = shutil.which("kotoribin") or shutil.which(
        "kotoribin", path=KOTORIBIN_BIN
    )
    if kotoribin is None:
        print(f"[SKIP] kotoribin was not found, so {HOOK} was not installed.")
    else:
        print(f"[ACTION] Installing {HOOK} from {REPOSITORY}")
        result = subprocess.run(
            [
                kotoribin,
                "install",
                REPOSITORY,
                f"--subdirectory={HOOK}",
            ],
            check=False,
        )
        if result.returncode != 0:
            print(
                f"[ERROR] kotoribin install failed, so {HOOK} is missing or out of date.",
                file=sys.stderr,
            )

    _report_registration()

    print("--- Admission hook setup complete ---\n")


def _report_registration():
    settings_path = os.path.join(paths.HOME_DIR, ".claude", "settings.json")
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
