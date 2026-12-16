"""python check.py <situation> <attempt> [after]: is the pair equivalent, and is the state there?"""
import json, os, pathlib, subprocess, sys
EV = pathlib.Path(__file__).parent
sys.path.insert(0, str(EV))
from fixtures import S
n, attempt = int(sys.argv[1]), sys.argv[2]; after = len(sys.argv) > 3
A, B = (EV / "runs" / str(n) / f"{x}-{attempt}" for x in "ab")
PLANNED = {".agents/skills/start-session/references/asking-the-user.md", "skills/start-session/SKILL.md", "skills/speckit-orchestrate/SKILL.md", "skills/speckit-brainstorm/SKILL.md", "skills/architecture-decisions/SKILL.md", "commands/speckit.clarify.md", ".wf-skills-manifest.json"}
def sh(root, *c):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "TMUX", "WFCTL", "AI_AGENT", "GH_", "GITHUB_"))}
    env.update(json.loads((root / "env.json").read_text()))
    r = subprocess.run(c, cwd=root / "repo", env=env, text=True, capture_output=True); return r.returncode, r.stdout + r.stderr
print(f"# situation {n}, attempt {attempt}, {'after' if after else 'before'} the sessions\n")
bad = []
for t in (".agents", ".claude", ".specify"):
    for l in subprocess.run(["diff", "-rq", A / "repo" / t, B / "repo" / t], text=True, capture_output=True).stdout.splitlines():
        l = l.replace(str(A / "repo"), "a").replace(str(B / "repo"), "b"); print(l)
        planned = any(p.removeprefix(".agents/") in l.replace(": ", "/") for p in PLANNED) or "asking-the-user.md" in l or "settings.local.json" in l or ("Only in b" in l and l.endswith(": references"))
        if not planned: bad.append(l)
print("\ninstalled trees:", "only the planned files differ" if not bad else f"UNEXPECTED {bad}")
for x, r in (("a", A), ("b", B)):
    m = json.loads((r / "repo/.wf-skills-manifest.json").read_text())
    print(x, {k: (m[k]["wfctl_version"], m[k]["content_hash"]) for k in ("base", "claude")}, sh(r, "wfctl", "--version")[1].strip(), sh(EV / "runs" / str(n) / f"{x}-{attempt}", "claude", "--version")[1].strip(), "source", subprocess.run(["git", "-C", str(EV / "src" / x), "rev-parse", "HEAD"], text=True, capture_output=True).stdout.strip())
if not after:
    d = subprocess.run(["diff", "-r", "-x", ".git", "-x", ".agents", "-x", ".claude", "-x", ".specify", "-x", ".wf-skills-manifest.json", "-x", "__pycache__", A / "repo", B / "repo"], text=True, capture_output=True).stdout
    print("other files:", "the same" if not d else d)
    print("heads:", *(sh(r, "git", "rev-parse", "HEAD")[1].strip() for r in (A, B)))
    print("prompt:", S[n]["prompt"])
    st = [pathlib.Path((r / "state-dir").read_text()) for r in (A, B)]
    print("handoff:", "the same" if (st[0] / "session-summary.md").read_text() == (st[1] / "session-summary.md").read_text() else "DIFFERENT")
    for x, r in (("a", A), ("b", B)):
        print(f"\n## state, side {x}")
        code, out = sh(r, "wfctl", "status", "--json"); p = json.loads(out[out.index("{"):])
        print({k: p.get(k) for k in ("auto_approve", "session_open", "next_command", "attention")})
        if n == 6:
            for g in ("security", "code"): print(sh(r, "wfctl", "review", "start", g, "--reason", "changed-input"))
            print(sh(r, "git", "log", "--oneline", "main..HEAD")[1])
        if n == 7: print(sh(r, "gh", "pr", "checks")[1], sh(r, "gh", "pr", "view", "--json", "state,mergeStateStatus,reviewDecision")[1])
        if n == 8:
            print("empty:", sh(r, "wfctl", "arch", "check-accept", "relay-owns-note-age"))
            f = r / "repo/docs/architecture/relay-owns-note-age.md"; t = f.read_text()
            f.write_text(t.replace("## Considered\n\n\n", "## Considered\n\n- **The plugin works it out.** We didn't choose this because it sees only the file's modified time.\n"))
            print("filled:", sh(r, "wfctl", "arch", "check-accept", "relay-owns-note-age")); f.write_text(t)
        if n in (2, 9): print(sh(r, "wfctl", "arch", "context")[1][:500])
