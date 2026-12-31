"""Where runs are kept on this machine.

This is the only module here that imports wfctl. Where evidence goes isn't what a
run tests, and a second copy of wfctl's checks on its private folder could
disagree with them.
"""
from __future__ import annotations

from pathlib import Path

CHECKOUT = Path(__file__).resolve().parent.parent
