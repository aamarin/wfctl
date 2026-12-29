"""Every import of a test module passes through here, so this is where the suite
leaves the developer's state folders behind.

`conftest.py` gives each test a state home of its own, but pytest loads it only
for files under `tests/`. A file somewhere else that imports these modules, such
as a script reproducing a review finding, ran them with no fixture and wrote
fake measurements beside the real ones in `~/.local/state/wfctl-private` (#1384).

A command a test starts inherits the test's own state home. The marker tells one
that imports these modules to keep it, since that test reads what it wrote.
"""
import os
import tempfile

_MARKER = "WFCTL_TESTS_CHOSE_STATE_HOME"

if not (os.environ.get(_MARKER) and os.environ.get("XDG_STATE_HOME")):
    # Removed when the process ends.
    _STATE_HOME = tempfile.TemporaryDirectory(prefix="wfctl-state-home-")
    os.environ["XDG_STATE_HOME"] = _STATE_HOME.name
    os.environ[_MARKER] = "1"
