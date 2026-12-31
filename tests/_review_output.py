"""Read what `review start` prints, for tests about its reviewers."""
from __future__ import annotations

import re

_REVIEWER = re.compile(r"[a-z]\d+ ")


def roster(output: str) -> list[str]:
    """The reviewer lines and everything under them. The lines above them vary,
    since a warning, `earlier:`, or `rubric:` can print or not."""
    lines = output.splitlines()
    first = next((i for i, line in enumerate(lines) if _REVIEWER.match(line)), len(lines))
    return lines[first:]
