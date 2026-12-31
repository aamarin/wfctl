"""Row numbers of the baseline commands this version of the person-only check still refuses."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import trial_patch
from wfctl import _review_gate as G
rows = json.load(open(HERE + "/everyday.json"))
print([i for i, r in enumerate(rows) if G.read(r["command"])[0]])
