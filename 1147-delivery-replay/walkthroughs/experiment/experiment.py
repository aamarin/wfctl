"""Build and run #1147's experiment. Reads plan.json beside it.

python3 -I experiment.py build <repository> <pairs folder> <out>    free
python3 -I experiment.py run <out> <session id>...                  paid

Sessions run one at a time. Before each one, the money already spent, plus that
session's cap and a reserve, has to fit the total. A session with no result line
counts as having spent its whole cap and the reserve.
"""
import json, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLAN = json.loads((HERE / "plan.json").read_text())
sys.path.insert(0, str(HERE.parent))


def sh(*args, **kw):
    return subprocess.run(args, check=True, capture_output=True, text=True, **kw).stdout.strip()


def build(repo, pairs, out):
    import build as old
    for s in PLAN["sessions"]:
        path = Path(out) / s["id"] / "repo"
        source = Path(pairs) / s["version"]
        path.parent.mkdir(parents=True)
        shutil.copytree(source, path, symlinks=True, ignore=shutil.ignore_patterns(".venv", "__pycache__", ".pytest_cache", ".hypothesis"))
        head = sh("git", "-C", str(path), "rev-parse", "--short=8", "HEAD")
        named = s["version"].split("-")[0]
        case = json.loads((HERE.parent / "packets" / named / "case.json").read_text())
        for file in ("pr-body.md", "checks.md"):
            text = (path / "packet" / file).read_text()
            (path / "packet" / file).write_text(text.replace(case["sha"], head))
        if s["kind"] == "broad":
            old.add_skills(Path(repo), PLAN["skills"], path)
        else:
            (path / ".git/info/exclude").write_text("packet/\n")
        for f in ("FETCH_HEAD", "ORIG_HEAD"):
            (path / ".git" / f).unlink(missing_ok=True)
        shutil.rmtree(path / ".git/logs", ignore_errors=True)
        print(s["id"], s["kind"], s["version"], head, sh("git", "-C", str(path), "status", "--short") or "clean")


def prompt(s):
    return PLAN["prompts"][s["kind"]].replace("{promise}", PLAN["promises"].get(s["version"].split("-")[0], ""))


def main_run(out, ids):
    out = Path(out)
    book = out / "ledger.json"
    spent = json.loads(book.read_text()) if book.exists() else {}
    for i in ids:
        s = next(x for x in PLAN["sessions"] if x["id"] == i)
        if i in spent:
            sys.exit(f"{i} already ran")
        used = sum(spent.values())
        if used + s["cap"] + PLAN["reserve"] > PLAN["total"]:
            print(f"{i} not started: {used:.2f} spent, and {s['cap']} + {PLAN['reserve']} doesn't fit {PLAN['total']}")
            continue
        folder = out / i
        state = folder / "state"
        state.mkdir(exist_ok=True)
        env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "WFCTL"))
               and k not in ("GH_TOKEN", "GITHUB_TOKEN", "TMUX", "TMUX_PANE")}
        if "CLAUDE_CONFIG_DIR" in os.environ:
            env["CLAUDE_CONFIG_DIR"] = os.environ["CLAUDE_CONFIG_DIR"]
        env["WFCTL_STATE_DIR"] = str(state)
        spent[i] = s["cap"] + PLAN["reserve"]
        book.write_text(json.dumps(spent))
        command = ["claude", "-p", prompt(s), "--model", s["model"], "--max-budget-usd", str(s["cap"]),
                   "--output-format", "stream-json", "--verbose", "--setting-sources", "project",
                   "--strict-mcp-config", "--no-chrome", "--permission-mode", "manual",
                   "--allowedTools", *PLAN["allowed"], "--disallowedTools", *PLAN["denied"]]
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
            result = row if row.get("type") == "result" else result
        if result.get("total_cost_usd") is not None:
            spent[i] = result["total_cost_usd"]
        book.write_text(json.dumps(spent))
        (folder / "answer.md").write_text(str(result.get("result", "")))
        print(i, code, result.get("subtype"), result.get("total_cost_usd"), "total", round(sum(spent.values()), 2), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build(*sys.argv[2:])
    else:
        main_run(sys.argv[2], sys.argv[3:])
