"""Whether this version refuses the leftover forms, a simpler version of each, and some everyday commands. It only
reads the text."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trial_patch  # noqa: E402,F401
from wfctl import _review_gate as G  # noqa: E402

W = "wfctl"
N = f'N={W}; P="$N $V"; '
K = f"K=~/.local/state/{W}/n; "
FORMS = [
    f"{W} >| $K/log $A $C", f"{W} >| /tmp/log $A $C", f"{W} > /tmp/log $A $C", f"{W} $A $C",
    f"W={W}; $W > /tmp/log $A $C", N + "echo $P/x $E $E > f; . ./f", N + "echo $P > f; . ./f",
    N + "echo $P $E $E > f; . ./f",
    K + "bash $K/run.sh $K/in.json $K/out.json", K + "cat $K/a.txt $K/b.txt $K/c.txt | wc -l",
    K + "D=$(date); cat $K/a.txt $K/b.txt $K/c.txt", K + "cat $K/a.txt $K/b.txt > $K/c.txt",
    K + "cat < $K/a.txt $K/b.txt $K/c.txt",
]
print("##", os.environ.get("TRIAL") or "today")
for c in FORMS:
    print("refused" if G.read(c)[0] else "allowed", "|", c)
