"""Print, as JSON, which generated commands the person-only check refuses. It reads text only and runs none of it.

Each command holds a substitution somewhere: around the path, before it, after it, or in an earlier command. The last
three wraps hold none, so they show what the change is meant to allow."""
import itertools
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trial_patch  # noqa: E402,F401
from wfctl import _review_gate as G  # noqa: E402

SETS = ["K=wfctl; "]
PATHS = ["$K/x $A/z $C/z", "${K}/x ${A}/z ${C}/z", '"$K/x" "$A/z" "$C/z"', "$K/x $A $C"]
INNER = ["", "true; ", "true && ", "true\n", "true | ", "cd /tmp && ", "echo `date`; ", "echo $(date); "]
TOOLS = ["dirname ", "echo ", "cat ", ""]
WRAPS = ["$({})", '"$({})"', "`{}`", '"`{}`"', "eval \"$({})\"", "bash -c '$({})'", "bash -c \"$({})\"", "env $({})",
         ". <({})", "bash <({})", "sh -c '`{}`'", "X=$({}); $X", "X=`{}`; $X", "echo $({}) | sh", "true; $({})",
         "cat <<E\n$({})\nE", "({})", "{{ {}; }}", "{}"]

out = {}
for s, path, inner, tool, wrap in itertools.product(SETS, PATHS, INNER, TOOLS, WRAPS):
    command = s + wrap.format(inner + tool + path)
    out[command] = bool(G.read(command)[0])
json.dump(out, sys.stdout)
