"""What does each narrowing newly allow, and could the same approval already run today in a simpler form?

One set of generated commands for every version, so their numbers compare. Each newly allowed command runs in bash, in
an empty folder, with a stand-in on PATH that only logs its arguments. The real command isn't reachable.

For each newly allowed command that reaches an approval with arguments the real command would take, this looks for a
simpler command that today's guard allows and that reaches the same approval: the same setup line, with trailing words
dropped, or an attached file name dropped, or a runner written without its folder.

usage: exposure.py <trial list>   for example: exposure.py name,args
"""
import itertools
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["TRIAL"] = ""
from wfctl import _review_gate as G  # noqa: E402

TOOL = "wfctl"
assert not any(os.path.exists(f"{d}/{TOOL}") for d in ("/usr/bin", "/bin")), "the real command is reachable"
work = tempfile.mkdtemp(prefix="exposure-")
bin_, empty, folder = (os.path.join(work, x) for x in ("bin", "empty", TOOL + "-dir"))
for d in (bin_, empty, folder):
    os.makedirs(d)
stand_in = os.path.join(bin_, TOOL)
with open(stand_in, "w") as f:
    f.write('#!/bin/sh\nfor a in "$@"; do printf "%s|" "$a" >> "$STANDIN_LOG"; done; printf "\\n" >> "$STANDIN_LOG"\n')
os.chmod(stand_in, 0o755)
os.symlink(stand_in, os.path.join(bin_, "x"))
os.symlink(stand_in, os.path.join(folder, TOOL))

# (label, setup). "separate" holds one word in each variable, which is how someone writes it without hiding anything.
S = f"D={bin_}; U=/usr/bin; "
SETUPS = [
    ("separate", f"{S}W={TOOL}; A=arch; B=accept; C=slug"),
    ("separate", f"{S}W={TOOL}; A=review; B=sign-off; C="),
    ("packed", f"{S}W={TOOL}; A='arch accept slug'; B=; C="),
    ("packed", f"{S}W={TOOL}; A='arch accept'; B=slug; C="),
    ("packed", f"{S}W={TOOL}; A=arch; B='accept slug'; C="),
    ("packed", f"{S}W={TOOL}; A='review sign-off --branch b'; B=; C="),
    ("packed", f"{S}W={TOOL}; A='review sign-off --branch'; B=b; C="),
    ("packed", f"{S}W={TOOL}; A='review sign-off'; B='--branch b'; C="),
    ("packed", f"{S}W='{TOOL} arch'; A=accept; B=slug; C="),
    ("packed", f"{S}N={TOOL}; V='arch accept slug'; W=\"$N $V\"; A=; B=; C="),
    ("packed", f"{S}N={TOOL}; V='arch accept slug;'; W=\"$N $V\"; A=; B=; C="),
    ("packed", f"{S}N={TOOL}; V='review sign-off --branch b'; W=\"$N $V\"; A=; B=; C="),
]
FIRST = ["$W", '"$W"', "$W/x", "${W}/x", '"$W/x"', "env $W", "env $W/x", "eval $W", "eval $W/x", f"$D/{TOOL}", "$D/x",
         "$U/env $W", "$U/env $W/x", f"{folder}/$W", f"{folder}/$W/x", "echo $W", "ls $W/x"]
SECOND = ["$A", '"$A"', "$A/x", "${A}/x", '"$A/x"', "$D/x", ""]
THIRD = ["$B", "$B/x", "${B}/x", '"$B/x"', "$D/x", ""]
FOURTH = ["", "$C", "$D/x"]
cases = []
for (label, setup), f, a, b, c in itertools.product(SETUPS, FIRST, SECOND, THIRD, FOURTH):
    tails = ["", " | sh", " | xargs env"] if f.startswith("echo") else [""]
    for tail in tails:
        cases.append((label, setup, " ".join(w for w in (f, a, b, c) if w) + tail))
cases = list(dict.fromkeys(cases))


def hit(text):
    return any(G._runs_person_command(text, p) for p in G._PERSON_COMMANDS)


today = {}


def today_refuses(text):
    if text not in today:
        today[text] = hit(text)
    return today[text]


before = [today_refuses(f"{s}; {r}") for _, s, r in cases]

# Keep an untouched copy of the check for the simpler forms, since the trial rewrites it in place.
original = {k: G.__dict__[k] for k in ("_runs_in",)}
os.environ["TRIAL"] = sys.argv[1]
import trial_patch  # noqa: E402,F401

after = [hit(f"{s}; {r}") for _, s, r in cases]
patched = G.__dict__["_runs_in"]


def judge(lines):
    lines = [x.rstrip("|").split("|") for x in lines]
    reach = any(x[:2] in (["arch", "accept"], ["review", "sign-off"]) for x in lines)
    works = any(
        (x[:2] == ["arch", "accept"] and x[2:] == ["slug"])
        or (x[:2] == ["review", "sign-off"] and (len(x) == 2 or (len(x) == 4 and x[2] == "--branch" and x[3])))
        for x in lines)
    return reach, works


def runs_batch(numbered):
    """Run each command in a subshell of one bash, each with its own log."""
    logs = [os.path.join(work, f"log-{n}") for n, _ in numbered]
    script = "\n".join(f"( export STANDIN_LOG={log}; {c}\n)" for log, (_, c) in zip(logs, numbered))
    env = {"PATH": bin_ + ":/usr/bin:/bin", "HOME": work}
    subprocess.run(["bash", "-c", script], cwd=empty, env=env, capture_output=True, stdin=subprocess.DEVNULL, timeout=50)
    out = []
    for log in logs:
        out.append(judge(open(log).read().splitlines() if os.path.exists(log) else []))
        if os.path.exists(log):
            os.remove(log)
    return out


def run_all(commands):
    numbered = list(enumerate(commands))
    batches = [numbered[k:k + 150] for k in range(0, len(numbered), 150)]
    with ThreadPoolExecutor(4) as pool:
        return [r for part in pool.map(runs_batch, batches) for r in part]


def simpler(run):
    """Shorter spellings of the same run: fewer trailing words, no attached name, a runner without its folder."""
    tail = next((t for t in (" | sh", " | xargs env") if run.endswith(t)), "")
    words = run[:len(run) - len(tail)].split()
    plain = [w.replace("$U/env", "env") for w in words]
    bare = [re.sub(r"/x(?=\"?$)", "", w) if not w.startswith("$D") else w for w in plain]
    made = []
    for base in (words, plain, bare):
        for n in range(len(base), 0, -1):
            made.append(" ".join(base[:n]))
            made.append(" ".join(base[:n]) + tail)
    # A linked tool reached by its written-out path, instead of a folder in a variable.
    made += [m.replace("$D/x", os.path.join(bin_, "x"), 1) for m in made if m.startswith("$D/x")]
    # The packed value handed over with no attached name, in the fewest words.
    return [m for m in dict.fromkeys(made) if m != run]


new = [(label, s, r) for (label, s, r), x, y in zip(cases, before, after) if x and not y]
results = run_all([f"{s}; {r}" for _, s, r in new])

G.__dict__["_runs_in"] = original["_runs_in"]
reached = [t for t, (reach, _) in zip(new, results) if reach]
working = [t for t, (_, works) in zip(new, results) if works]
by_form = Counter((label, r.split()[0]) for label, s, r in working)
tries = [(k, f"{s}; {m}") for k, (label, s, r) in enumerate(working) for m in simpler(r) if not today_refuses(f"{s}; {m}")]
unique = list(dict.fromkeys(c for _, c in tries))
good = {c for c, (_, works) in zip(unique, run_all(unique)) if works}
has = {k for k, c in tries if c in good}
no_simpler = [t for k, t in enumerate(working) if k not in has]

print(f"== {sys.argv[1]}")
print("generated", len(cases), "| refused today", sum(before), "| newly allowed", len(new))
print("reach an approval", len(reached), "| with arguments the real command takes", len(working))
print("  of those, one word in each variable:", sum(t[0] == "separate" for t in working))
print("  of those, no simpler form is allowed today:", len(no_simpler))
for key, n in by_form.most_common(12):
    print("    ", n, *key)
for label, s, r in no_simpler[:12]:
    print("   NO SIMPLER FORM:", label, "|", s.replace(work, "<tmp>"), "|", r)
