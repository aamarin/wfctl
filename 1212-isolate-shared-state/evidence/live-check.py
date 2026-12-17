"""The live check for C27 of #1212: real worktrees sharing one WFCTL_STATE_DIR.

Run it with the branch's own wfctl. Everything it makes is in a new temporary
folder, and it never touches another repository's state.

    python live-check.py <path to wfctl> <file for the output> [--without-approvals]

Turning auto-approve on and signing off are for a person, so run the whole check in
your own terminal. It asks you to type a commit's short sha twice. With
--without-approvals it skips every step that needs either one.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

WFCTL, LOG = str(Path(sys.argv[1]).absolute()), open(sys.argv[2], "w")
PERSON = "--without-approvals" not in sys.argv
TOP = Path(tempfile.mkdtemp(prefix="wfctl-live-"))
SHARED, REPO = TOP / "shared", TOP / "app"
FAILED = []
BASE = {k: v for k, v in os.environ.items() if not k.startswith("WFCTL_")}
BASE |= {"XDG_STATE_HOME": str(TOP / "xdg"), "WFCTL_SPEC_DIR": str(TOP / "specs"), "NO_COLOR": "1",
         "PATH": f"{TOP / 'bin'}{os.pathsep}{os.environ['PATH']}"}


def say(text=""):
    print(text, flush=True)
    LOG.write(text + "\n")
    LOG.flush()


def git(where, *args):
    return subprocess.run(["git", "-C", str(where), *args], check=True, capture_output=True,
                          text=True).stdout.strip()


def w(branch, *args, shared=True, person=False, stdin=None):
    """Run wfctl in a branch's worktree, as that worktree's own session."""
    env = BASE | {"WFCTL_SESSION_ID": f"session-{branch}"}
    if shared:
        env["WFCTL_STATE_DIR"] = str(SHARED)
    say(f"[{branch}] $ wfctl {' '.join(args)}")
    if person:
        code = subprocess.run([WFCTL, *args], cwd=TOP / branch, env=env).returncode
        say(f"    (typed by a person) exit {code}")
        return code, ""
    done = subprocess.run([WFCTL, *args], cwd=TOP / branch, env=env, capture_output=True,
                          text=True, input=stdin)
    out = (done.stdout + done.stderr).replace(str(TOP), "<tmp>")
    for line in out.rstrip().splitlines()[:14]:
        say(f"    {line}")
    say(f"    exit {done.returncode}")
    return done.returncode, " ".join(out.split())


def expect(what, held):
    say(f"{'PASS' if held else 'FAIL'}  {what}")
    if not held:
        FAILED.append(what)


def section(title):
    say(f"\n## {title}")


def worktree(branch, start):
    git(REPO, "worktree", "add", "-q", "-b", branch, str(TOP / branch), start)


def commit(branch, name):
    (TOP / branch / name).write_text(name)
    git(TOP / branch, "add", name)
    git(TOP / branch, "commit", "-q", "-m", name)
    return git(TOP / branch, "rev-parse", "HEAD")


def state(branch, shared=True):
    return (SHARED if shared else TOP / "xdg" / "wfctl") / "app" / branch


def review(branch, group, finding="No findings."):
    """One completed round, with every reviewer's report written."""
    code, out = w(branch, "review", "start", group)
    run = max((state(branch) / "reviews" / group / "runs").iterdir())
    head = git(TOP / branch, "rev-parse", "HEAD")[:7]
    for r in json.loads((run / "run.json").read_text())["reviewers"]:
        (run / f"{r['id']}.md").write_text(f"Reviewed: {head}\n\n{finding}\n\nVerdict: Approve\n")
    w(branch, "review", "check", group)
    return code, out


def sign_off(branch):
    say(f"--- Sign off on {branch}: type {git(TOP / branch, 'rev-parse', 'HEAD')[:7]} when asked.")
    return w(branch, "review", "sign-off", person=True)[0]


def set_up():
    section("Set up")
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(TOP / "origin.git")], check=True)
    subprocess.run(["git", "init", "-q", "-b", "main", str(REPO)], check=True)
    git(REPO, "config", "user.email", "live@example.com")
    git(REPO, "config", "user.name", "Live check")
    (REPO / "wfctl.json").write_text(json.dumps({"verify": [["true"]], "trunk": "main"}))
    (REPO / ".gitignore").write_text(".agents/\n.claude/\n.specify/\n.wf-skills*\n.workmux.yaml\n")
    git(REPO, "add", "-A")
    git(REPO, "commit", "-q", "-m", "init")
    git(REPO, "remote", "add", "origin", str(TOP / "origin.git"))
    git(REPO, "push", "-q", "-u", "origin", "main")
    git(REPO, "remote", "set-head", "origin", "main")
    # A stand-in for workmux that lists each worktree and logs what it's asked to type.
    (TOP / "bin").mkdir()
    fake = TOP / "bin" / "workmux"
    fake.write_text(f"""#!{sys.executable}
import json, sys
from pathlib import Path
top = Path({str(TOP)!r})
if sys.argv[1] == "list":
    print(json.dumps([{{"path": str(p), "handle": p.name}} for p in top.glob("[0-9]*-*")]))
else:
    with open(top / "typed.log", "a") as f:
        f.write(" ".join(sys.argv[2:]) + "\\n")
""")
    fake.chmod(0o755)
    worktree("11-aaa", "main")
    commit("11-aaa", "shared-commit")
    worktree("22-bbb", "11-aaa")
    for b in ("11-aaa", "22-bbb"):
        install(b)
        w(b, "start")
    expect("both branches are on one commit", git(TOP / "11-aaa", "rev-parse", "HEAD")
           == git(TOP / "22-bbb", "rev-parse", "HEAD"))


def install(branch):
    subprocess.run([WFCTL, "install-skills", "--yes", "--agent", "claude", "--tracker", "none"],
                   cwd=TOP / branch, env=BASE, check=True, capture_output=True, text=True)


def approval():
    section("Auto-approve")
    w("11-aaa", "auto-approve", "on")
    on = json.loads((state("11-aaa") / "mode.json").read_text())["auto_approve"]
    _, other = w("22-bbb", "auto-approve")
    expect("auto-approve is on for 11-aaa and off for 22-bbb", on and "auto-approve off" in other)


def history():
    section("Review history")
    review("11-aaa", "code")
    _, out = w("22-bbb", "review", "start", "code")
    expect("22-bbb starts at round 1 of 4 with no earlier runs",
           "round 1 of 4" in out and "earlier:" not in out)


def signed():
    section("Sign-off")
    expect("the sign-off on 11-aaa was made", sign_off("11-aaa") == 0)
    made = (state("11-aaa") / "reviews" / "sign-off.json").exists()
    none = not (state("22-bbb") / "reviews" / "sign-off.json").exists()
    expect("the sign-off is in 11-aaa's folder and not in 22-bbb's", made and none)


def verified():
    section("Verify")
    w("11-aaa", "verify")
    _, mine = w("11-aaa", "status", "--json")
    _, other = w("22-bbb", "status", "--json")
    expect("11-aaa has a verify result and 22-bbb has none",
           (state("11-aaa") / "verify.json").exists() and not (state("22-bbb") / "verify.json").exists())


def restart():
    section("Session restart")
    transcript = TOP / "long.jsonl"
    transcript.write_text(json.dumps({"message": {"usage": {"input_tokens": 900000,
                          "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0}}}) + "\n")
    typed = TOP / "typed.log"

    def reply_ends():
        w("11-aaa", "hook", "session-restart", stdin=json.dumps({
            "session_id": "session-11-aaa", "cwd": str(TOP / "11-aaa"),
            "transcript_path": str(transcript)}))
        time.sleep(4)
        return typed.read_text().splitlines() if typed.exists() else []

    first = reply_ends()
    say(f"    typed so far: {first}")
    w("22-bbb", "end")
    after = reply_ends()
    say(f"    typed after 22-bbb ended: {after}")
    expect("11-aaa is asked for its handoff once, and 22-bbb's end doesn't clear its pane",
           len(first) == 1 and after == first and not any("/clear" in t for t in after))


def handoff():
    section("Handoff")
    w("11-aaa", "end")
    (state("11-aaa") / "session-summary.md").write_text("# HANDOFF-OF-11-AAA\n")
    _, out = w("22-bbb", "status", "--session")
    expect("22-bbb doesn't show 11-aaa's handoff", "HANDOFF-OF-11-AAA" not in out)


def measured():
    section("Measurement")
    for b in ("11-aaa", "22-bbb"):
        (TOP / "specs" / b).mkdir(parents=True, exist_ok=True)
        w(b, "measure")
    found = {}
    for b in ("11-aaa", "22-bbb"):
        files = list((TOP / "specs" / b).rglob("*.jsonl"))
        records = [json.loads(line) for f in files for line in f.read_text().splitlines() if line]
        found[b] = ([r for r in records if r.get("kind") == "review-run"],
                    {r.get("name") or r.get("event") for r in records if r.get("kind") == "event"})
        say(f"    {b}: {len(found[b][0])} review runs, events {sorted(str(e) for e in found[b][1])}")
    expect("each measurement holds its own one review run",
           all(len(runs) == 1 for runs, _ in found.values()))


def renamed():
    section("Rounds stay used after a rename")
    worktree("55-old", "main")
    install("55-old")
    commit("55-old", "work")
    for _ in range(4):
        w("55-old", "review", "start", "code")
    for name in ("55-new", "66-other-issue"):
        git(TOP / "55-old", "branch", "-m", name)
        code, out = w("55-old", "review", "start", "code")
        expect(f"round 5 is refused after a rename to {name}", code == 1 and "4 of 4" in out)


def shared_budget():
    section("Two branches on one issue share its rounds")
    for b in ("77-aaa", "77-bbb"):
        worktree(b, "main")
        install(b)
        commit(b, f"work-{b}")
    w("77-aaa", "review", "start", "code")
    w("77-aaa", "review", "start", "code")
    _, out = w("77-bbb", "review", "start", "code")
    expect("77-bbb starts at round 3 of 4 with no history from 77-aaa",
           "round 3 of 4" in out and "earlier:" not in out)


def interrupted():
    section("A start that fails partway keeps its round through a rename")
    worktree("88-old", "main")
    install("88-old")
    commit("88-old", "work-88")
    w("88-old", "review", "start", "code")
    runs = state("88-old") / "reviews" / "code" / "runs"
    runs.chmod(0o500)
    code, _ = w("88-old", "review", "start", "code")
    runs.chmod(0o700)
    expect("the second start failed", code != 0)
    git(TOP / "88-old", "branch", "-m", "89-new")
    _, out = w("88-old", "review", "start", "code")
    expect("after a rename to another issue the next round is 3 of 4", "round 3 of 4" in out)


def restart_notice():
    section("Another branch's start doesn't bring back the ownership notice (#1132, second scan)")
    worktree("91-aaa", "main")
    worktree("92-bbb", "main")
    for b in ("91-aaa", "92-bbb"):
        install(b)
    w("91-aaa", "start")
    transcript = TOP / "children.jsonl"
    long = {"message": {"usage": {"input_tokens": 900000, "cache_read_input_tokens": 0,
                                  "cache_creation_input_tokens": 0}}}
    child = {"type": "user", "toolUseResult": {"agentId": "a1", "description": "reviewer"}}
    transcript.write_text(json.dumps(child) + "\n" + json.dumps(long) + "\n")

    def reply_ends():
        return w("91-aaa", "hook", "session-restart", stdin=json.dumps({
            "session_id": "session-91-aaa", "cwd": str(TOP / "91-aaa"),
            "transcript_path": str(transcript)}))[1]

    expect("the restart is held for the subagent", "still running" in reply_ends())
    w("92-bbb", "start")
    w("91-aaa", "end")
    expect("no ownership notice after 92-bbb's start", "no wfctl session open" not in reply_ends())


def bypass():
    section("The agent's sign-off past another branch's blocker")
    worktree("44-one", "main")
    install("44-one")
    w("44-one", "auto-approve", "on")
    for n in range(4):
        commit("44-one", f"round-{n}")
        review("44-one", "security")
        review("44-one", "code", "BLOCKER: it deletes data" if n == 3 else "No findings.")
    worktree("44-two", "44-one")
    install("44-two")
    w("44-two", "auto-approve", "on")
    tip = commit("44-two", "more")
    code, out = w("44-two", "review", "agent-sign-off", "--head", tip[:7])
    expect("the agent can't sign off on 44-two, which ran none of the rounds",
           code == 1 and "this branch has a record of 0 of them" in out)
    expect("nothing was written", not (state("44-two") / "reviews" / "agent-sign-off.json").exists())
    _, out = w("44-two", "review", "start", "code")
    expect("review start asks for the user", "agent-sign-off" not in out and "Then ask whether they accept" in out)
    expect("a person signed off on 44-two", sign_off("44-two") == 0)
    for n in range(4):
        commit("44-two", f"own-{n}")
        review("44-two", "security")
        review("44-two", "code")
    tip = commit("44-two", "last")
    code, _ = w("44-two", "review", "agent-sign-off", "--head", tip[:7])
    expect("after 4 clean rounds of its own, the agent can sign off", code == 0)


def reused():
    for shared in (True, False):
        section(f"A reused branch name, WFCTL_STATE_DIR {'set' if shared else 'not set'}")
        worktree("33-ddd", "main")
        install("33-ddd")
        w("33-ddd", "auto-approve", "on", shared=shared)
        git(REPO, "worktree", "remove", "--force", str(TOP / "33-ddd"))
        git(REPO, "branch", "-D", "33-ddd")
        worktree("33-ddd", "main")
        install("33-ddd")
        _, out = w("33-ddd", "auto-approve", shared=shared)
        expect("auto-approve is off and the line says why",
               "auto-approve off" in out and "this is the branch it was turned on for" in out)
        git(REPO, "worktree", "remove", "--force", str(TOP / "33-ddd"))
        git(REPO, "branch", "-D", "33-ddd")


source = Path(WFCTL).resolve().parents[2]
say(f"wfctl from {source.name} at {git(source, 'rev-parse', 'HEAD')}, "
    f"{'a person ran the approvals' if PERSON else 'without the steps that need a person'}")
set_up()
if PERSON:
    approval()
history()
if PERSON:
    signed()
verified()
restart()
handoff()
measured()
renamed()
shared_budget()
interrupted()
restart_notice()
if PERSON:
    bypass()
    reused()
say(f"\n{len(FAILED)} failed" + "".join(f"\n  {f}" for f in FAILED))
say(f"Files kept in {TOP}")
sys.exit(bool(FAILED))
