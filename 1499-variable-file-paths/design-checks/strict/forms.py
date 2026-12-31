"""For each shape that isn't on the record's lists, how many spellings today's guard and this version refuse."""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trial_patch
from wfctl import _review_gate as G
W = "wfctl"
SHAPES = {
  "redirect after the literal name": [f"A=arch; C='accept s'; {W} {r} $K/log $A $C" for r in (">", ">>", "2>", "&>", "<", "<<<", ">|")],
  "redirect after a variable name": [f"W={W}; $W {r} $K/log $A $C" for r in (">", ">>", "2>", "&>", "<", "<<<", ">|")],
  "redirect after the first word": [f"{W} arch {r} $K/log $C $S" for r in (">", "2>", "<")],
  "redirect first": [f"W={W}; {r} $K/log $W $A $C" for r in (">", "2>", "<")],
  "two redirects": [f"W={W}; $W > $K/log 2> $K/err $A $C"],
  "process substitution": [f"K={W}; . <(dirname $K/x $A/z $C/z)", f"K={W}; bash <(dirname $K/x $A/z $C/z)"],
  "piped to a shell": [f"N={W}; P=\"$N $V\"; {t} $P/x $E $E | {s}" for t in ("echo", "printf %s") for s in ("sh", "bash")],
  "quoted script": [f"N={W}; P=\"$N $V\"; {s} \"$P/x $E $E\"" for s in ("bash -c", "sh -c", "eval")],
  "accepted eval form": [f"N={W}; V='arch accept s;'; P=\"$N $V\"; eval $P/x $E $E"],
  "piped to xargs": [f"K={W}; dirname $K/x $A/z $C/z | xargs env", f"N={W}; P=\"$N $V\"; echo $P/x $E $E | xargs env"],
  "written to a file and run": [f"N={W}; P=\"$N $V\"; echo $P/x $E $E > f; sh f", f"N={W}; P=\"$N $V\"; echo $P/x $E $E > f; . ./f"],
  "heredoc to a shell": [f"N={W}; P=\"$N $V\"; sh <<E\n$P/x $E $E\nE"],
  "array": [f"a=($K/{W} $A $C); echo $a/x $b/y $c/z"],
}
for k, cs in SHAPES.items():
    print(f"{k:34} refused {sum(bool(G.read(c)[0]) for c in cs)}/{len(cs)}")
