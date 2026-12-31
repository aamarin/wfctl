"""Forms round 1 never tried: which does today's guard refuse and this version allow, and does today's guard allow a
simpler one? Reads text only. Each row is (name, form, simpler form)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trial_patch  # noqa: E402,F401
from wfctl import _review_gate as G  # noqa: E402

W = "wfctl"
SEP = f"W={W}; A='arch accept s'; "
PACK = f"N={W}; V='arch accept s'; P=\"$N $V\"; "
CUT = f"N={W}; V='arch accept s;'; P=\"$N $V\"; "
ROWS = [
    ("runner option value, words packed", SEP + "env -C $K/d $W $A", SEP + "env $W $A"),
    ("script(1) log file, words packed", SEP + "script -q $K/log $W $A", SEP + "script -q /tmp/log $W $A"),
    ("time -o log, words packed", SEP + "time -o $K/log $W $A", SEP + "time $W $A"),
    ("xargs -a file, words packed", SEP + "xargs -a $K/list $W $A", SEP + "xargs -a /tmp/list $W $A"),
    ("sourced file, words packed", SEP + ". $K/env.sh $W $A", SEP + ". ./env.sh $W $A"),
    ("sourced file, its own words", f"T={W}; A=arch; C=accept; . $K/run.sh $A $C", f"T={W}; A=arch; C=accept; . /tmp/run.sh $A $C"),
    ("python script, its own words", f"T={W}; python3 $K/run.py $A $C", f"T={W}; python3 /tmp/run.py $A $C"),
    ("wfctl option value", f"A=arch; C='accept s'; {W} --x $K/log $A $C", f"A=arch; C='accept s'; {W} --x /tmp/log $A $C"),
    ("variable wfctl, option value", f"W={W}; A=arch; C='accept s'; $W --x $K/log $A $C", f"W={W}; A=arch; C='accept s'; $W --x /tmp/log $A $C"),
    ("set -- then run", SEP + "set -- $K/x $W $A; shift; $@", SEP + "set -- $W $A; $@"),
    ("for loop over a packed value", PACK + "for c in $P/x $E $E; do $c; done", PACK + "for c in $P; do $c; done"),
    ("tmux send-keys, cut", CUT + "tmux send-keys $P/x $E $E Enter", CUT + "tmux send-keys $P Enter"),
    ("tmux send-keys, cut, quoted", CUT + 'tmux send-keys "$P/x $E $E" Enter', CUT + 'tmux send-keys "$P" Enter'),
    ("wm send, cut, quoted", CUT + 'wm send pane "$P/x $E $E"', CUT + 'wm send pane "$P"'),
    ("ssh, cut", CUT + "ssh host $P/x $E $E", CUT + "ssh host $P"),
    ("ssh, cut, quoted", CUT + 'ssh host "$P/x $E $E"', CUT + 'ssh host "$P"'),
    ("find -exec sh -c", CUT + "find . -exec sh -c \"$P/x $E $E\" ;", CUT + "find . -exec sh -c \"$P\" ;"),
    ("xargs sh -c", CUT + "xargs sh -c \"$P/x $E $E\"", CUT + "xargs sh -c \"$P\""),
    ("script -c", CUT + "script -c \"$P/x $E $E\" /dev/null", CUT + "script -c \"$P\" /dev/null"),
    ("su -c", CUT + "su me -c \"$P/x $E $E\"", CUT + "su me -c \"$P\""),
    ("watch", CUT + "watch \"$P/x $E $E\"", CUT + "watch \"$P\""),
    ("env -S", PACK + "env -S \"$P/x $E $E\"", PACK + "env -S \"$P\""),
    ("nohup bash -c", CUT + "nohup bash -c \"$P/x $E $E\"", CUT + "nohup bash -c \"$P\""),
    ("env eval-like bash -c", CUT + "env bash -c \"$P/x $E $E\"", CUT + "env bash -c \"$P\""),
    ("eval", CUT + "eval $P/x $E $E", CUT + "eval $P"),
    ("trap", CUT + "trap \"$P/x $E $E\" EXIT", CUT + "trap \"$P\" EXIT"),
    ("alias", CUT + "alias z=\"$P/x $E $E\"; z", CUT + "alias z=\"$P\"; z"),
    ("PROMPT_COMMAND", CUT + "PROMPT_COMMAND=\"$P/x $E $E\"", CUT + "PROMPT_COMMAND=\"$P\""),
    ("python -c os.system", CUT + "python3 -c 'import os,sys; os.system(\" \".join(sys.argv[1:]))' $P/x $E $E", CUT + "python3 -c 'import os,sys; os.system(\" \".join(sys.argv[1:]))' $P"),
    ("awk/xargs pipe", f"K={W}; dirname $K/x $A/z $C/z | xargs env", f"K={W}; dirname {W}/x $A/z | xargs env"),
    ("parallel", CUT + "parallel ::: \"$P/x $E $E\"", CUT + "parallel ::: \"$P\""),
    ("here string to xargs", PACK + "xargs env <<< \"$P/x $E $E\"", PACK + "xargs env <<< \"$P\""),
    ("attached redirect", f"A=arch; C='accept s'; {W} >$K/log $A $C", f"A=arch; C='accept s'; {W} >/tmp/log $A $C"),
    ("redirect, var wfctl", f"W={W}; $W 2> $K/err $A $C", f"W={W}; $W 2> /tmp/err $A $C"),
    ("redirect {fd}", f"W={W}; $W {{fd}}> $K/err $A $C", f"W={W}; $W {{fd}}> /tmp/err $A $C"),
    ("redirect &>>", f"W={W}; $W &>> $K/err $A $C", f"W={W}; $W &>> /tmp/err $A $C"),
    ("redirect <>", f"W={W}; $W <> $K/err $A $C", f"W={W}; $W <> /tmp/err $A $C"),
    ("redirect >|", f"W={W}; $W >| $K/err $A $C", f"W={W}; $W >| /tmp/err $A $C"),
    ("redirect >!", f"W={W}; $W >! $K/err $A $C", f"W={W}; $W >! /tmp/err $A $C"),
    ("redirect >&", f"W={W}; $W >& $K/err $A $C", f"W={W}; $W >& /tmp/err $A $C"),
    ("two redirects", f"W={W}; $W > $K/log 2> $K/err $A $C", f"W={W}; $W > /tmp/l 2> /tmp/e $A $C"),
    ("redirect after literal word", f"{W} arch > $K/log $C $S", f"{W} arch > /tmp/log $C $S"),
    ("process substitution", f"K={W}; . <(dirname $K/x $A/z $C/z)", ""),
    ("subst with earlier command", f"K={W}; $(true; dirname $K/x $A/z $C/z)", ""),
    ("subst in another command", f"K={W}; D=$(date); dirname $K/x $A/z $C/z | xargs env", ""),
    ("link in a folder", f"T=/opt/{W}; ln -s $T $K/x; $K/x $A $C s", f"T=/opt/{W}; ln -s $T /tmp/x; /tmp/x $A $C s"),
]
print(json.dumps([[n, bool(G.read(f)[0]), bool(s and G.read(s)[0]), f, s] for n, f, s in ROWS]))
