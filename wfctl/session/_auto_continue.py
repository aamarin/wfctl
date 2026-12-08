"""Stub for #1009's failing tests: blocks every stop and records nothing."""
from __future__ import annotations

import json
import subprocess
from collections.abc import Callable, Mapping
from pathlib import Path


def digest(payload: dict) -> str:
    return ""


def read_status(repo_root: Path, runner: Callable[..., object] = subprocess.run) -> dict:
    return {}


def run_hook(
    stdin: bytes | str, environ: Mapping[str, str],
    read_status: Callable[[Path], dict] = read_status,
) -> str | None:
    return json.dumps({"decision": "block", "reason": ""})


def hook_main() -> int:
    print(run_hook(b"", {}))
    return 0
