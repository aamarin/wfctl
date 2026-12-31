"""Read what `review start` prints, for tests about its reviewers."""
from __future__ import annotations

import re
from pathlib import Path

_REVIEWER = re.compile(r"[a-z]\d+ ")


def roster(output: str) -> list[str]:
    """The reviewer lines and everything under them. The lines above them vary,
    since a warning, `earlier:`, or `rubric:` can print or not."""
    lines = output.splitlines()
    first = next((i for i, line in enumerate(lines) if _REVIEWER.match(line)), len(lines))
    return lines[first:]


def rubric_line(output: str) -> str | None:
    """What the `rubric:` line gives each reviewer, or None when it's missing."""
    found = (line for line in output.splitlines() if line.startswith("rubric: "))
    return next((line.removeprefix("rubric: ") for line in found), None)


def saved_copy(output: str) -> Path:
    """The run's saved `rubric/` folder, checked against the `rubric:` line."""
    reports = next(line for line in output.splitlines() if line.startswith("reports: "))
    folder = Path(reports.removeprefix("reports: ")) / "rubric"
    line = rubric_line(output)
    assert line is not None and Path(line).is_relative_to(folder), output
    return folder


def copied(output: str, path: str) -> str:
    """The text of `path`, such as `code-review/SKILL.md`, in the saved copy."""
    return (saved_copy(output) / path).read_bytes().decode()
