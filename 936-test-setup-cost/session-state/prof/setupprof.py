"""pytest plugin: where each test's time goes.

Per test and phase (setup/call/teardown): wall, own user/sys CPU, children's
user/sys CPU. Every subprocess is timed from Popen() to the end of wait() and
keyed by command kind. Writes JSON to $SETUPPROF_OUT at session end.
Load with: PYTHONPATH=<this dir> pytest -p setupprof
"""
import json
import os
import resource
import subprocess
import sys
import time

import pytest

_phase = ["collect"]
_test = ["<collect>"]
_records: dict = {}
_procs: list = []  # (test, phase, kind, seconds)

_orig_init = subprocess.Popen.__init__
_orig_wait = subprocess.Popen.wait


def _kind(args) -> str:
    if isinstance(args, (str, bytes)):
        first = str(args).split()[0] if args else ""
        rest = str(args)
        sub: list = []
    else:
        args = list(args)
        first = str(args[0]) if args else ""
        rest = " ".join(map(str, args[1:4]))
        sub = args[1:]
    base = os.path.basename(first)
    if base == "git":
        i = 0
        while i < len(sub) and str(sub[i]).startswith("-"):
            i += 2 if str(sub[i]) in ("-C", "-c") else 1
        return "git " + (str(sub[i]) if i < len(sub) else "")
    if base == "wfctl":
        return "wfctl"
    if first == sys.executable or base.startswith("python"):
        return "python-wfctl" if "wfctl" in rest else "python"
    if base in ("bash", "sh"):
        return "shell"
    return "other:" + base


def _init(self, args, *a, **kw):
    self._prof = (time.perf_counter(), _test[0], _phase[0], _kind(args))
    return _orig_init(self, args, *a, **kw)


def _wait(self, *a, **kw):
    rc = _orig_wait(self, *a, **kw)
    p = getattr(self, "_prof", None)
    if p is not None:
        self._prof = None
        _procs.append((p[1], p[2], p[3], time.perf_counter() - p[0]))
    return rc


subprocess.Popen.__init__ = _init
subprocess.Popen.wait = _wait


def _snap():
    s = resource.getrusage(resource.RUSAGE_SELF)
    c = resource.getrusage(resource.RUSAGE_CHILDREN)
    return (time.perf_counter(), s.ru_utime, s.ru_stime, c.ru_utime, c.ru_stime)


def _measure(item, phase):
    _test[0] = item.nodeid
    _phase[0] = phase
    a = _snap()
    yield
    b = _snap()
    _records.setdefault(item.nodeid, {})[phase] = [round(y - x, 6) for x, y in zip(a, b)]
    _phase[0] = "between"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_setup(item):
    yield from _measure(item, "setup")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    yield from _measure(item, "call")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_teardown(item):
    yield from _measure(item, "teardown")


_t0: list = [None]


def pytest_sessionstart(session):
    _t0[0] = _snap()


def pytest_sessionfinish(session):
    out = os.environ.get("SETUPPROF_OUT")
    if not out:
        return
    if os.environ.get("PYTEST_XDIST_WORKER"):
        out = out + "." + os.environ["PYTEST_XDIST_WORKER"]
    end = _snap()
    with open(out, "w") as f:
        json.dump({
            "session": [round(y - x, 3) for x, y in zip(_t0[0], end)],
            "maxrss_kb_self": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "maxrss_kb_children": resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
            "tests": _records,
            "procs": _procs,
        }, f)
