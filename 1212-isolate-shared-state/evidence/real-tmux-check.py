"""A session restart through real workmux and tmux, for #1212. No pane stand-in.

    python real-tmux-check.py <path to the branch's wfctl>

It uses its own tmux server (`wfctl-live`) and a new temporary folder, and removes
both at the end. The pane runs a small shell program that writes what it receives
to a file, in place of an agent.
"""
import json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

WFCTL = str(Path(sys.argv[1]).absolute())
TOP = Path(tempfile.mkdtemp(prefix="wfctl-tmux-"))
REPO, GOT = TOP / "liverestart", TOP / "pane-received.log"
ENV = {k: v for k, v in os.environ.items() if not k.startswith(("WFCTL_", "TMUX"))}
ENV |= {"XDG_STATE_HOME": str(TOP / "xdg"), "WFCTL_SPEC_DIR": str(TOP / "specs"),
        "WFCTL_STATE_DIR": str(TOP / "shared"), "WFCTL_SESSION_ID": "live", "NO_COLOR": "1"}


def run(*cmd, cwd=REPO, stdin=None, check=True):
    done = subprocess.run(cmd, cwd=cwd, env=ENV, input=stdin, capture_output=True, text=True)
    print("$", *cmd, "->", done.returncode, (done.stdout + done.stderr).strip()[-600:])
    if check and done.returncode:
        sys.exit("stopped")
    return done.stdout


def received():
    time.sleep(10)
    return GOT.read_text().splitlines() if GOT.exists() else []


try:
    agent = TOP / "agent.sh"
    agent.write_text("#!/usr/bin/env bash\nworkmux set-window-status done\n"
                     f"while IFS= read -r line; do echo \"$line\" >> {GOT}; "
                     "workmux set-window-status done; done\n")
    agent.chmod(0o755)
    run("git", "init", "-q", "-b", "main", str(REPO), cwd=TOP)
    (REPO / ".workmux.yaml").write_text(f"worktree_dir: ../wt\nmode: window\npanes:\n  - command: {agent}\n    focus: true\n")
    (REPO / ".gitignore").write_text(".agents/\n.claude/\n.specify/\n.wf-skills*\n")
    for args in (("config", "user.email", "live@example.com"), ("config", "user.name", "live"),
                 ("add", "-A"), ("commit", "-q", "-m", "init")):
        run("git", *args)
    run("tmux", "-L", "wfctl-live", "-f", "/dev/null", "new-session", "-d", "-s", "live", "-c", str(REPO))
    sock, pane = run("tmux", "-L", "wfctl-live", "display", "-p", "-t", "live",
                     "#{socket_path},#{pid},0 #{pane_id}").split()
    ENV |= {"TMUX": sock, "TMUX_PANE": pane}
    run("workmux", "add", "99-live-restart", "--background")
    wt = Path(run("git", "worktree", "list", "--porcelain").split("worktree ")[-1].split("\n")[0])
    run(WFCTL, "install-skills", "--yes", "--agent", "claude", "--tracker", "none", cwd=wt)
    run(WFCTL, "start", cwd=wt)
    transcript = TOP / "long.jsonl"
    transcript.write_text(json.dumps({"message": {"usage": {"input_tokens": 900000,
                          "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0}}}) + "\n")
    hook = json.dumps({"session_id": "live", "cwd": str(wt), "transcript_path": str(transcript)})
    run(WFCTL, "hook", "session-restart", cwd=wt, stdin=hook)
    first = received()
    print("pane received:", first)
    run(WFCTL, "end", cwd=wt)
    run(WFCTL, "hook", "session-restart", cwd=wt, stdin=hook)
    after = received()
    print("pane received:", after)
    ok = first == ["/end-session restart"] and after[1:] == ["/clear", "/start-session"]
    print("PASS" if ok else "FAIL", "real workmux and tmux session restart")
finally:
    subprocess.run(["tmux", "-L", "wfctl-live", "kill-server"], capture_output=True)
    print("removing", TOP)
    shutil.rmtree(TOP, ignore_errors=True)
