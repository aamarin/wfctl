"""Every import of a test module passes through here, so this is where the suite
leaves the developer's state folders behind.

`conftest.py` gives each test a state home of its own, but pytest loads it only
for files under `tests/`. A file somewhere else that imports these modules, such
as a script reproducing a review finding, ran them with no fixture and wrote
fake measurements beside the real ones in `~/.local/state/wfctl-private` (#1384).
A command a test starts inherits this too.
"""
import os
import tempfile

# Removed when the process ends.
_STATE_HOME = tempfile.TemporaryDirectory(prefix="wfctl-state-home-")
os.environ["XDG_STATE_HOME"] = _STATE_HOME.name
