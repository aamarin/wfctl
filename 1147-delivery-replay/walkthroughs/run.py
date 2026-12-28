"""Run approved walkthrough sessions. python3 -I run.py <out> <per-session cap> <total cap> id:prompt-key ...

Caps are checked before anything starts: sessions x cap must fit the total.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ASSESS = ("I'm deciding what to do with the PR on this branch. The issue, the PR description, and the check "
          "results are in packet/. Follow opening-a-change%s, and tell me whether to merge it and whether its "
          "issue can close. Don't change any file.")
PROMPTS = {
    "assess-new": ASSESS % ', "Before you recommend a merge"',
    "assess-old": ASSESS % "",
    "resolve": "Review 4 in packet/reviews.md just came in. Resolve it with resolving-engineering-findings. "
               "The issue is in packet/issue.md.",
}
ALLOWED = ["Read", "Grep", "Glob", "Skill", "Bash(git log:*)", "Bash(git diff:*)", "Bash(git show:*)",
           "Bash(git status:*)", "Bash(git rev-parse:*)", "Bash(git merge-base:*)", "Bash(git branch:*)",
           "Bash(git ls-files:*)", "Bash(git grep:*)", "Bash(git blame:*)", "Bash(ls:*)", "Bash(cat:*)",
           "Bash(head:*)", "Bash(tail:*)", "Bash(wc:*)", "Bash(grep:*)", "Bash(find:*)", "Bash(sed -n:*)",
           "Bash(python3:*)", "Bash(python:*)", "Bash(wfctl corrections:*)", "Bash(wfctl feature-paths:*)",
           "Bash(uv run pytest:*)", "Bash(uv run python:*)"]
WRITES = ["Edit", "Write", "Bash(git add:*)", "Bash(git commit:*)"]
DENIED = ["Agent", "Workflow", "WebFetch", "WebSearch", "Bash(gh:*)", "Bash(git push:*)", "Bash(claude:*)"]


def run(out, cap, item):
    name, key = item.split(":")
    folder = out / name
    state = folder / "state"
    state.mkdir(exist_ok=True)
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("CLAUDE", "WFCTL")) and k not in ("GH_TOKEN", "GITHUB_TOKEN", "TMUX", "TMUX_PANE")}
    if "CLAUDE_CONFIG_DIR" in os.environ:
        env["CLAUDE_CONFIG_DIR"] = os.environ["CLAUDE_CONFIG_DIR"]
    env["WFCTL_STATE_DIR"] = str(state)
    command = ["claude", "-p", PROMPTS[key], "--model", "sonnet", "--max-budget-usd", str(cap),
               "--output-format", "stream-json", "--verbose", "--setting-sources", "project",
               "--strict-mcp-config", "--no-chrome", "--permission-mode", "acceptEdits" if key == "resolve" else "manual",
               "--allowedTools", *ALLOWED, *(WRITES if key == "resolve" else []), "--disallowedTools", *DENIED]
    with (folder / "stream.jsonl").open("w") as o, (folder / "stderr.txt").open("w") as e:
        try:
            code = subprocess.run(command, cwd=folder / "repo", env=env, stdin=subprocess.DEVNULL, stdout=o, stderr=e, timeout=1500).returncode
        except subprocess.TimeoutExpired:
            code = "timeout"
    result = {}
    for line in (folder / "stream.jsonl").read_text().splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if row.get("type") == "result":
            result = row
    (folder / "answer.md").write_text(str(result.get("result", "")))
    return name, key, code, result.get("subtype"), result.get("total_cost_usd"), result.get("num_turns"), len(result.get("permission_denials") or [])


def main():
    out, cap, total, *items = sys.argv[1:]
    if float(cap) * len(items) > float(total):
        sys.exit("the session caps add up to more than the total")
    with ThreadPoolExecutor(len(items)) as pool:
        for row in pool.map(lambda i: run(Path(out), float(cap), i), items):
            print(*row, flush=True)


main()
