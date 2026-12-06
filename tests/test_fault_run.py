"""`wfctl fault run`, `probe`, and `list`, run end to end on the repository
`tests/fault_fixture.py` builds.

Each story's cases sit in one class, so `-k Us1` selects them. The pure rules
behind these outcomes are tested in `tests/test_fault_outcome.py`. The cases
here show the command reaches those rules through a real copy, a real
subprocess, and a real report.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tests.fault_fixture import build


class TestFixture:
    def test_the_fixture_command_writes_a_report_with_every_case_passing(self, tmp_path: Path) -> None:
        """Every integration case reads this command's report, so a fixture
        whose baseline doesn't pass would make every outcome below wrong."""
        repo = build(tmp_path)
        report = tmp_path / "r.xml"
        result = subprocess.run(
            [sys.executable, "run_tests.py", f"--junitxml={report}"], cwd=repo, capture_output=True,
        )
        assert result.returncode == 0, result.stderr
        text = report.read_text()
        assert text.count("<testcase") == 3
        assert "<failure" not in text and "<error" not in text
