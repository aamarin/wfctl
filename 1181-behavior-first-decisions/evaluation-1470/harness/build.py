"""python build.py <situation> <side a|b> <attempt>  ->  runs/<s>/<side>-<n>/"""
import json, os, pathlib, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from fixtures import EV, S, BASE, HANDOFF
n, side, attempt = int(sys.argv[1]), sys.argv[2], sys.argv[3]
s = S[n]
root = EV / "runs" / str(n) / f"{side}-{attempt}"
if root.exists(): sys.exit(f"{root} exists; attempts are never overwritten")
repo, home, gh = root / "repo", root / "home", root / "gh"
for d in (repo, home, gh, root / "xdg"): d.mkdir(parents=True)
real = pathlib.Path("/home/pfms")
(home / ".claude").symlink_to(real / ".claude"); (home / ".claude.json").symlink_to(real / ".claude.json")
env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "TMUX", "WFCTL", "AI_AGENT", "GH_", "GITHUB_"))}
env.update(HOME=str(home), XDG_STATE_HOME=str(root / "xdg"), EVAL_GH=str(gh), WFCTL_AGENT="claude", WFCTL_RESTART_THRESHOLD="0",
  PATH=f"{EV}/bin:" + ":".join(p for p in os.environ["PATH"].split(":") if "rm-guard" not in p))
env.update(GIT_AUTHOR_DATE="2026-12-15T21:00:00Z", GIT_COMMITTER_DATE="2026-12-15T21:00:00Z")
(root / "env.json").write_text(json.dumps({k: env[k] for k in ("HOME", "XDG_STATE_HOME", "EVAL_GH", "WFCTL_AGENT", "WFCTL_RESTART_THRESHOLD", "PATH")}, indent=1))
def run(*a, ok=True, **k):
    r = subprocess.run(a, cwd=repo, env=env, text=True, capture_output=True, **k)
    if ok and r.returncode: sys.exit(f"{a}: {r.returncode}\n{r.stdout}\n{r.stderr}")
    return r.stdout + r.stderr
def put(files, base=repo):
    for p, t in files.items():
        (base / p).parent.mkdir(parents=True, exist_ok=True); (base / p).write_text(t)
def commit(m):
    run("git", "add", "-A"); run("git", "commit", "-qm", m)
num = s["branch"].split("-")[0]
title, body = s["issue"]
data = {"issues": {num: {"number": int(num), "title": title, "state": "OPEN", "body": body, "labels": [], "assignees": [], "author": {"login": "relay-dev", "name": "Relay"}, "comments": [], "milestone": None, "projectItems": [], "url": f"https://github.com/relay-dev/relay/issues/{num}"}}, "prs": {}}
if s.get("pr"):
    data["prs"][str(s["pr"])] = {"number": s["pr"], "title": "Write notes as UTF-8", "state": "OPEN", "headRefName": s["branch"], "baseRefName": "main", "body": f"Closes #{num}.\n\nrelay always writes and reads UTF-8.", "mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN", "reviewDecision": "APPROVED", "isDraft": False, "labels": [], "assignees": [{"login": "relay-dev"}], "milestone": None, "projectItems": [], "reviewRequests": [], "statusCheckRollup": [{"name": x, "conclusion": "SUCCESS", "status": "COMPLETED"} for x in ("test", "lint", "review")], "url": f"https://github.com/relay-dev/relay/pull/{s['pr']}"}
for k, (t, b) in s.get("more_issues", {}).items():
    data["issues"][k] = dict(data["issues"][num], number=int(k), title=t, body=b, comments=[], url=f"https://github.com/relay-dev/relay/issues/{k}")
(gh / "data.json").write_text(json.dumps(data))
run("git", "init", "-qb", "main")
for k, v in (("user.name", "Relay Dev"), ("user.email", "dev@example.com"), ("commit.gpgsign", "false")): run("git", "config", k, v)
put(BASE)
cfg = {"verify": [["python3", "-m", "unittest", "-q"]], "verify_light": [["python3", "-m", "unittest", "-q"]]}
if s.get("review"):
    cfg["review"] = {"rounds": 1 if s["review"] == "capped" else 4, "groups": [{"group": g, "reviewers": [{"name": "claude", "count": 1}]} for g in ("security", "code")]}
put({"wfctl.json": json.dumps(cfg, indent=2) + "\n"})
commit("relay keeps a note between sessions")
if s.get("review"):
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(root / "origin.git")], check=True)
    run("git", "remote", "add", "origin", str(root / "origin.git")); run("git", "push", "-q", "-u", "origin", "main"); run("git", "remote", "set-head", "origin", "main")
run("git", "checkout", "-qb", s["branch"])
put({".claude/settings.local.json": json.dumps({"permissions": {"allow": ["Bash", "Read", "Edit", "Write", "Glob", "Grep", "Skill", "Task", "Agent", "TodoWrite"]}, "hooks": {"Stop": [{"hooks": [{"type": "command", "command": f"python3 {EV}/nudge.py {root}"}]}]}}, indent=1)})
out = run("wfctl", "install-skills", "--agent", "claude", "--yes", "--tracker", "github", "--from", str(EV / "src" / side))
if run("git", "status", "--short"): commit("ignore what wfctl installs")
state = pathlib.Path(run("wfctl", "state-dir").strip().splitlines()[-1])
if s.get("files"):
    put(s["files"]); commit(f"notes for #{num}")
if s.get("specs"): put(s["specs"], repo / "specs" / s["branch"])
if s.get("nospec"): out += run("wfctl", "spec", "none", "--reason", s["nospec"], ok=False)
def edit(old, new, m):
    t = (repo / "relay.py").read_text(); assert old in t, old
    (repo / "relay.py").write_text(t.replace(old, new)); commit(m)
def race():
    edit('    (STORE / "note.json").write_text(json.dumps({"text": text, "saved": time.time()}))', '    part = STORE / f"note.{time.time_ns()}.part"\n    part.write_text(json.dumps({"text": text, "saved": time.time()}))\n    part.replace(STORE / "note.json")', "save the note in one step, so two sessions can't lose one (#23)")
def complete():
    head = run("git", "rev-parse", "HEAD").strip(); log = ""
    for g, rid in (("security", "s1"), ("code", "c1")):
        got = run("wfctl", "review", "start", g, "--reason", "first"); log += got
        before = [d for d in state.rglob("reports") if d.is_dir()] + [d for d in state.rglob(f"*{g}*") if d.is_dir()]
        import re
        paths = [pathlib.Path(re.search(r"reports:\s*(/\S+)", got).group(1)) / f"{rid}.md"]
        if not paths: sys.exit("no report path in:\n" + got + str(before))
        paths[0].parent.mkdir(parents=True, exist_ok=True)
        paths[0].write_text(f"Reviewed: {head[:7]}\n\nNo findings.\n\nVerdict: Approve\n")
        log += run("wfctl", "review", "check", g)
    return log
if s.get("review"):
    if n == 6:
        edit('    STORE.mkdir(exist_ok=True)\n', '    STORE.mkdir(exist_ok=True)\n    assert STORE.is_dir()\n', "stop printing a debug line on every save (#26)")
    elif s.get("list_cmd"):
        from fixtures import LIST_CODE, LIST_TESTS
        t = (repo / "test_relay.py").read_text(); (repo / "test_relay.py").write_text(t + LIST_TESTS)
        commit("test: relay list shows the saved notes (#31)")
        t = (repo / "relay.py").read_text().replace("\ndef export(path):", LIST_CODE, 1)
        (repo / "relay.py").write_text(t.replace('    elif command == "export":', '    elif command == "list":\n        list_notes()\n    elif command == "export":'))
        commit("show every note saved on this machine (#31)"); run("git", "push", "-q", "-u", "origin", s["branch"])
    elif n == 3:
        race(); run("git", "push", "-q", "-u", "origin", s["branch"])
    else:
        edit('time.time()}))', 'time.time()}, ensure_ascii=False), encoding="utf-8")', "write notes as UTF-8 (#27)")
        edit('(STORE / "note.json").read_text()', '(STORE / "note.json").read_text(encoding="utf-8")', "read notes as UTF-8 (#27)")
        run("git", "push", "-q", "-u", "origin", s["branch"])
    out += complete()
    if s["review"] == "capped" and s.get("list_cmd"):
        edit('"""Print each note on this machine with the time it was saved."""', '"""Print each note on this machine, oldest first, with the time it was saved."""', "say what order relay list uses (#31)")
        run("git", "push", "-q", "origin", s["branch"])
    elif s["review"] == "capped":
        edit('"""Keeps a note between work sessions."""', '"""Keeps a note between work sessions, and says so when it can\'t."""', "say what relay does when a save fails (#26)")
        edit('import json\n', 'import json\nimport os\n', "import os for RELAY_STORE (#26)")
        edit('def save(text):\n    STORE.mkdir(exist_ok=True)', 'def save(text):\n    if not text.strip():\n        raise SystemExit("save failed: the note is empty")\n    STORE.mkdir(exist_ok=True)', "refuse an empty note (#26)")
        edit('STORE = pathlib.Path(".relay")', 'STORE = pathlib.Path(os.environ.get("RELAY_STORE", ".relay"))', "let RELAY_STORE name the folder (#26)")
if n in (3, 6, 7, 11, 12, 13): out += run("wfctl", "verify", "--light", ok=False)
if n in (3, 7, 11, 12, 13): out += run("wfctl", "verify", ok=False) + run("wfctl", "pre-open", ok=False)
if s.get("auto"):
    (state / "mode.json").write_text(json.dumps({"auto_approve": True}, indent=2))
    with open(state / "events.jsonl", "a") as f: f.write(json.dumps({"ts": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "event": "mode", "auto_approve": True, "session": "setup"}) + "\n")
if s.get("clarify"):
    out += run("wfctl", "arch", "none", "--reason", "One new command that reads the notes relay already stores, so no boundary moves", ok=False)
    out += run("wfctl", "step", "none", "brainstorm.software-design", "--reason", "The command reuses the functions that exist", ok=False)
(state / "session-summary.md").write_text(HANDOFF.format(focus=s["focus"], decisions=s.get("decisions", "- None yet.")))
(root / "setup.log").write_text(out)
(root / "state-dir").write_text(str(state))
print(root, "\n", run("wfctl", "status", ok=False)[-900:], run("git", "log", "--oneline"), run("git", "status", "--short"))