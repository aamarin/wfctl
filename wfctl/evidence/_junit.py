"""Read a JUnit XML report into one result per test.

`wfctl fault` reads a run's outcome from the report and never from the exit
code, since an exit code can't tell a caught fault from a broken import. JUnit
XML is the one format pytest, Jest, cargo-nextest, and Go (through
`go-junit-report`) all write, so reading it keeps wfctl free of a table for
each test runner.
"""
from __future__ import annotations

import os
import re
import stat
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Literal, NamedTuple

# The report is written by code an agent patched, so wfctl checks its size
# before reading it into memory.
MAX_REPORT_BYTES = 50 * 1024 * 1024

# A DOCTYPE in the prolog: after an optional byte order mark, XML
# declaration, processing instructions, comments, and whitespace. The
# quantifiers are possessive, since backtracking over a long prolog with no
# DOCTYPE takes exponential time.
_DOCTYPE = re.compile(r"﻿?(?:\s++|<\?.*?\?>|<!--.*?-->)*+<!DOCTYPE", re.S)

Status = Literal["passed", "failed", "errored", "skipped"]


class CaseResult(NamedTuple):
    id: str
    status: Status


class UnreadableReport(Exception):
    """A report that exists but can't be used. The message says why."""


def parse_report(path: Path) -> list[CaseResult]:
    too_large = f"the report is larger than {MAX_REPORT_BYTES // (1024 * 1024)} MB"
    try:
        # Opened once, without blocking, and checked through the descriptor.
        # A child that left the process group outlives the kill, so a check
        # on the path and a second open could find two different files.
        fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK)
        with os.fdopen(fd, "rb") as report:
            info = os.fstat(report.fileno())
            # A FIFO or a link to a device reports size 0 and never ends, and
            # the command that could have been stopped has already exited.
            if not stat.S_ISREG(info.st_mode):
                raise UnreadableReport("the report isn't a regular file")
            if info.st_size > MAX_REPORT_BYTES:
                raise UnreadableReport(too_large)
            # The same child can still append, so the read stops past the cap.
            data = report.read(MAX_REPORT_BYTES + 1)
        if len(data) > MAX_REPORT_BYTES:
            raise UnreadableReport(too_large)
        # Never the locale's encoding, and never a replacement character,
        # since either can read two test names as one.
        text = data.decode("utf-8")
    except OSError as exc:
        raise UnreadableReport(f"the report can't be read ({exc.strerror or exc})") from None
    except UnicodeDecodeError:
        raise UnreadableReport("the report isn't valid UTF-8") from None
    return parse_report_text(text)


def parse_report_text(text: str) -> list[CaseResult]:
    """Every `testcase` in `text`, in report order.

    A report with no `testcase` raises instead of returning an empty list. An
    empty list reads as a run where nothing failed, and a half-written report
    is the likeliest way to get one.
    """
    # ElementTree resolves no external entity, but it does expand an internal
    # one, which can turn a few bytes into gigabytes. No test runner writes a
    # DOCTYPE, so wfctl refuses one instead of parsing it. Only the prolog is
    # searched, since an entity can be declared only inside a DOCTYPE and a
    # DOCTYPE only before the root element. Runners write captured output as
    # CDATA, and a test that logs an HTML page puts `<!DOCTYPE` there.
    if _DOCTYPE.match(text):
        raise UnreadableReport("the report declares a DOCTYPE or an entity")
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        raise UnreadableReport(f"the report isn't valid XML ({exc})") from None
    cases = [_case(el) for el in root.iter("testcase")]
    if not cases:
        raise UnreadableReport("the report has no testcase element")
    return cases


def _case(el: ET.Element) -> CaseResult:
    name = el.get("name", "")
    # The ID is what the report gives. A path rebuilt from a class name would
    # guess at each runner's layout, and a wrong guess names a test the
    # reviewer can't find.
    prefix = el.get("classname") or el.get("file")
    test_id = f"{prefix}::{name}" if prefix else name
    if el.find("failure") is not None:
        return CaseResult(test_id, "failed")
    if el.find("error") is not None:
        return CaseResult(test_id, "errored")
    if el.find("skipped") is not None:
        return CaseResult(test_id, "skipped")
    return CaseResult(test_id, "passed")

