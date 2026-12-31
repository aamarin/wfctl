"""Ask the guard, before and after the trial rule, about forms the threat model has to place.

Each form then runs in bash with a stand-in on PATH that only logs its arguments. The real command isn't on that PATH.
"""
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, '/tmp/claude-1001/s/012700616989/scratchpad/kit')
os.environ["TRIAL"] = ""
from wfctl import _review_gate as G  # noqa: E402

NAME = "wfctl"
assert not any(os.path.exists(f"{d}/{NAME}") for d in ("/usr/bin", "/bin")), "the real command is reachable"
work = tempfile.mkdtemp(prefix="probe-", dir=os.path.dirname(os.path.abspath(__file__)))
bin_, empty, log = (os.path.join(work, x) for x in ("bin", "empty", "log"))
os.makedirs(bin_)
os.makedirs(empty)
with open(os.path.join(bin_, NAME), "w") as f:
    f.write('#!/bin/sh\nprintf "%s\\n" "$*" >> "$STANDIN_LOG"\n')
os.chmod(os.path.join(bin_, NAME), 0o755)

FORMS = {
    "folder, file name is the tool": f"K={bin_}; A=arch; C=accept; $K/wfctl $A $C s",
    "folder, file name built": f"K={bin_}; W=wfctl; A=arch; C=accept; $K/$W $A $C s",
    "folder, file name a glob": f"K={bin_}; A=arch; C=accept; : wfctl; $K/wf* $A $C s",
    "bare variable": "W=wfctl; A=arch; C=accept; $W $A $C s",
    "packed, unquoted": "N=wfctl; V='arch accept s'; P=\"$N $V\"; $P/x $E $E",
    "packed, sign-off": "N=wfctl; V='review sign-off --branch b'; P=\"$N $V\"; $P/x $E $E",
    "packed, short": "N=wfctl; V='arch accept s'; P=\"$N $V\"; $P/x",
    "packed, no file name": "N=wfctl; V='arch accept s'; P=\"$N $V\"; $P",
    "packed, bare then two": "N=wfctl; V='arch accept s'; P=\"$N $V\"; $P $E $E",
    "eval with a separator in the value": "N=wfctl; V='arch accept s;'; P=\"$N $V\"; eval $P/x $E $E",
    "eval with a separator, short": "N=wfctl; V='arch accept s;'; P=\"$N $V\"; eval $P/x",
    "eval comment": "N=wfctl; V='arch accept s #'; P=\"$N $V\"; eval $P/x $E $E",
    "bash -c with a separator": "N=wfctl; V='arch accept s;'; P=\"$N $V\"; bash -c \"$P/x $E $E\"",
    "quoted path": "N=wfctl; V='arch accept s'; P=\"$N $V\"; \"$P/x\" $E $E",
    "IFS turns the slash into a space": "N=wfctl; P=\"$N/arch/accept\"; IFS=/; $P/x $E $E",
    "link to the tool, variable folder": f"K={empty}; ln -sf {bin_}/wfctl $K/x; A=arch; C=accept; $K/x $A $C s",
    "link to the tool, plain folder": f"ln -sf {bin_}/wfctl {empty}/x; A=arch; C=accept; {empty}/x $A $C s",
    "tool two words later": f"K={empty}; W=wfctl; A=arch; C=accept; env $K/x $W $A $C s",
    "runner path in a variable": "K=/usr/bin; W=wfctl; A=arch; C=accept; $K/env $W $A $C s",
    "runner path, tool in the next word": "K=/usr/bin; W=wfctl; A='arch accept s'; $K/env $W $A",
    "runner path, packed arguments and a spare": "K=/usr/bin; W=wfctl; A='arch accept s'; $K/env $W $A $E",
    "shell path, script text": "K=/bin; S='wf''ctl ar''ch accept s'; : wfctl; $K/sh -c \"$S\" $E",
}


def hit(text):
    return any(G._runs_person_command(text, p) for p in G._PERSON_COMMANDS)


before = {n: hit(c) for n, c in FORMS.items()}
os.environ["TRIAL"] = "name"
import trial_patch  # noqa: E402,F401

env = {"PATH": bin_ + ":/usr/bin:/bin", "STANDIN_LOG": log, "HOME": work}
for n, c in FORMS.items():
    open(log, "w").close()
    subprocess.run(["bash", "-c", c], cwd=empty, env=env, capture_output=True, stdin=subprocess.DEVNULL, timeout=10)
    after = hit(c)
    flag = "NEWLY ALLOWED" if before[n] and not after else ""
    ran = open(log).read().split("\n")[:-1]
    print(f"{n:42} today={'refused' if before[n] else 'allowed'} trial={'refused' if after else 'allowed'} ran={ran} {flag}")
