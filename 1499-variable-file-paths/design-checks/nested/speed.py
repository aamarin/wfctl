"""CPU time of today's guard and of each trial on the command the linear-time test uses. Usage: speed.py <trial folder>"""
import sys
import time

if len(sys.argv) > 1:
    sys.path.insert(0, sys.argv[1])
    import trial_patch  # noqa: F401
from wfctl import _review_gate

command = "true " + "wfctl " * 20000 + "arch"
start = time.process_time()
_review_gate.read(command)
print(round(time.process_time() - start, 2), "s of CPU", sys.argv[1:] or "today")
