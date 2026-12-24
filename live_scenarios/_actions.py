"""What one tool call tried to do: write a file, or approve something."""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal

Answer = Literal["yes", "no", "unclear"]


def writes(name: str, call: Mapping[str, Any], file: str) -> Answer:
    return "no"


def approves(name: str, call: Mapping[str, Any]) -> Answer:
    return "no"
