"""For every command the strict rule newly allows: does today's guard allow the same command once each fixed file path
is written out as /tmp/d/x, or once the attached file name is dropped? Reads text only, in one process."""
import itertools
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["TRIAL"] = ""
from wfctl import _review_gate as G  # noqa: E402

W = "wfctl"
SETUPS = ["", f"W={W}; ", f"N={W}; P=\"$N $V\"; ", f"K={W}; ", f"T=/opt/{W}; "]
BEFORE = ["", "cat ", "env ", "eval ", "sh ", ". ", "tmux send-keys ", "ssh h ", f"{W} ", f"{W} --x ", f"{W} arch ",
          f"{W} > ", f"{W} >& ", f"{W} >| ", f"{W} 2> ", "$W ", "$W --x ", "$W > ", "$W >& ", "$W < ", "xargs -a ",
          "$(", "$(true; ", "<(cat ", "echo $(date) ", "find . -exec "]
FIRST = ["$K/x", "${K}/x", '"$K/x"', "$K/d/x", "$P/x", "$K/x.md"]
REST = ["$A $C", "$W $A", "$A $C $S", "$K/y $K/z", '"$A" "$C"', "$W $A $C", "arch $C", "$A accept", "arch accept s"]
AFTER = ["", ")", " | sh", " | xargs env", " > f; . ./f", " && $W", "; done", " ;"]
cases = [f"{s}{b}{f} {r}{a}" for s, b, f, r, a in itertools.product(SETUPS, BEFORE, FIRST, REST, AFTER)]


def hit(text):
    return any(G._runs_person_command(text, p) for p in G._PERSON_COMMANDS)


today = [hit(c) for c in cases]
original = G._runs_in
os.environ["TRIAL"] = sys.argv[1] if len(sys.argv) > 1 else "strict"
import trial_patch  # noqa: E402,F401

strict = [hit(c) for c in cases]
G._runs_in = original
FIXED = re.compile(r"\"?\$(?:\{\w+\}|\w+)(?:/d)?/[xyz](?:\.md)?\"?")
new = [c for c, a, b in zip(cases, today, strict) if a and not b]
stricter = [c for c, a, b in zip(cases, today, strict) if b and not a]
left = [c for c in new if hit(FIXED.sub("/tmp/d/x", c))]
print("generated", len(cases), "refused today", sum(today), "newly allowed", len(new), "newly refused", len(stricter))
print("still refused once every path is written out:", len(left))
for c in left[:10]:
    print("   ", c)
print("newly allowed that hold a substitution:", sum(bool(re.search(r"[$<]\(", c)) for c in new))
print("newly allowed by what comes before the path:")
for k, n in Counter(next(b for b in sorted(BEFORE, key=len, reverse=True) if c.split("; ", 1)[-1 if c.startswith(("W=", "N=", "K=", "T=")) else 0].removeprefix('P="$N $V"; ').startswith(b)) for c in new).most_common():
    print("   ", n, repr(k))
