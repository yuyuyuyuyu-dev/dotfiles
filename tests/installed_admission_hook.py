import json
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, cast

Decision = Literal["pass", "ask", "deny"]


@dataclass(frozen=True)
class InstalledAdmissionHook:
    executable: Path

    def decide(
        self, command: str, working_directory: Path, environment: dict[str, str]
    ) -> Decision:
        answer = subprocess.run(
            [self.executable],
            cwd=working_directory,
            env=environment,
            input=json.dumps({"tool_name": "Bash", "tool_input": {"command": command}}),
            stdout=subprocess.PIPE,
            text=True,
            check=True,
        ).stdout
        if not answer:
            return "pass"
        return cast(
            Decision, json.loads(answer)["hookSpecificOutput"]["permissionDecision"]
        )
