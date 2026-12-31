"""Ask the hook, with and without the trial rule, about the issue's forms and a few more. Runs none of them."""
import contextlib
import io
import json
import os
import sys

sys.path.insert(0, '/tmp/claude-1001/s/012700616989/scratchpad/kit')
import trial_patch  # noqa: E402,F401
from wfctl.guard import _hook  # noqa: E402

P = "/home/me/.local/state/wfctl/notes"
for c in [
    f"K={P}; cat $K/a.txt $K/b.txt $K/c.txt",
    f'K={P}; cat "$K/a.txt" "$K/b.txt" "$K/c.txt"',
    f'K={P}; cat "$K"/a.txt "$K"/b.txt "$K"/c.txt',
    f"K={P}; cat ${{K}}/a.txt ${{K}}/b.txt ${{K}}/c.txt",
    f'K={P}; cat "${{K}}/a.txt" "${{K}}/b.txt" "${{K}}/c.txt"',
    f"K={P}; python3 $K/score.py $K/in.json $K/out.json",
    f"K={P}; python3 ${{K}}/score.py ${{K}}/in.json ${{K}}/out.json",
    f"K={P}; cat $K/sub/a.txt $K/sub/b.txt $K/sub/c.txt",
    f"K={P}; cat $K/$F $K/b.txt $K/c.txt",
    f"K={P}; cat $K/*.txt $K/b.txt $K/c.txt",
    f"K={P}; N=$(date +%F); cat $K/a.txt $K/b.txt $K/c.txt",
    f"K={P}; echo $(date) $K/a.txt $K/b.txt $K/c.txt",
    f"K={P}; cat $K/wfctl.log $K/b.txt $K/c.txt",
    "W=wfctl; $W $A $C",
    "K=/opt/wfctl/bin; $K/wfctl $A $C",
    ": wfctl; $(dirname $K/x $A/z $C/z)",
    ": wfctl; `dirname $K/x $A/z $C/z`",
    "W=wfctl; A='arch accept s'; env $W $A",
    "W=wfctl; A='arch accept s'; /usr/bin/env $W $A",
    "T=/opt/wfctl; ln -s $T /tmp/x; /tmp/x $A $C s",
    "T=/opt/wfctl; ln -s $T $K/x; $K/x $A $C s",
    "T=/opt/wfctl; $K/x arch accept s",
    "T=/opt/wfctl; /tmp/x arch accept s",
    ": wfctl; dirname $K/x $A/z $C/z | xargs env",
    ": wfctl; dirname /q/x $A/z $C/z | xargs env",
]:
    p = json.dumps({"tool_name": "Bash", "cwd": os.getcwd(), "permission_mode": "auto",
                    "hook_event_name": "PreToolUse", "tool_input": {"command": c}})
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        refused = _hook.worktree_guard(p) == 2
    print("refused" if refused else "allowed", "|", c)
