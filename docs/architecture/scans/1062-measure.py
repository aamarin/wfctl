"""Summarize the usage of one branch's agents while the branch was selected for measurement (#1062).

Usage:
  python3 docs/architecture/scans/1062-measure.py BRANCH [--out FILE] [--json]
  python3 docs/architecture/scans/1062-measure.py BRANCH --recover START END [--out FILE]

Selection. The maintainer selects an issue for measurement by adding the
`measure` label to it, and stops measuring by removing the label. The script
reads the issue's timeline with `gh api` and measures each interval the label
was on. That's how a branch enrolled partway through counts only the work
after the label was added. The issue is the number the branch name starts
with. If the issue never had the label, the branch isn't enrolled, so the
script says so, writes nothing, and exits 0.

Recovery. `--recover START END` measures an interval someone chose
afterward, for a branch that was never enrolled. The summary says `recovery`
and names the interval as given, so a recovered summary can't be mistaken for
a prospective one.

The script reads two sources in place and copies neither:
1. Claude Code's transcripts for the branch's worktree, under
   `~/.claude/projects/<encoded worktree path>/`. A session's own file holds
   the coordinating agent's messages. The files under `<session>/subagents/`
   hold its subagents' messages, and each has a `.meta.json` with the
   subagent's description.
2. wfctl's event log and review runs, in the branch's state directory.

Counting. Claude Code writes one transcript record per content block of a
message, and each record repeats the message's usage. When a session is
branched or forked, the new file gets a copy of the earlier messages. That's
why the script counts usage once per message ID across every file in the
folder. If a record has usage but no message ID, the script counts it once
per record UUID and reports how many there were, since their copies can't be
matched. Only records of type `assistant` carry usage. The script leaves out
records whose model is `<synthetic>`, since Claude Code writes those itself
without an API call, and reports how many there were.

Stages. The script gives each counted message one stage, using the first rule
that matches. These are classification rules, not measurements, and the
summary says so.
1. review: a subagent whose description names a review, such as
   "Security reviewer s2 round 3", "Plan review re-review", or
   "Pre-code testing review".
2. verification: a message that runs `wfctl verify`, `wfctl pre-open`,
   `wfctl arch check`, pytest, ruff, or mypy.
3. After the branch's first `review-start` event: a message that edits a file
   or commits is correction, and so is every message of a subagent that isn't
   a reviewer. The coordinating agent's other messages are review, since they
   dispatch reviewers and reconcile their reports.
4. Before that event: the pipeline step from wfctl's last `start` or `resume`
   event. brainstorm to decompose, plan review, and test planning are
   planning, and any other step is implementation. A message before any such
   event is unattributed.

Unknowns. If wfctl assigned a reviewer slot to a model other than Claude, that
reviewer ran outside Claude Code. Its usage isn't in these transcripts, so the
summary reports it as unknown. If a branch has no transcript folder, all of
its usage is unknown.

Output. A Markdown summary with no message content, command line, path, or
subagent description, so it can be committed with the spec folder. `--out`
replaces the whole file, so a second extraction rewrites the summary instead
of adding to it. The digest line is a hash of the counted message IDs and
their usage, so two extractions over the same evidence print the same digest.
Standard library only, plus `git`, `gh`, and `wfctl` on PATH.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

VERSION = "1062-measure 1"
LABEL = "measure"
USAGE_KEYS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")
PLANNING_STEPS = {"brainstorm", "specify", "clarify", "plan", "plan-review", "tasks",
                  "test-planning", "analyze", "decompose"}
REVIEWER = re.compile(r"\b(security|code|plan|testing)\s+(re-)?review(er)?\b|\bre-review\b", re.I)
VERIFY = re.compile(r"\bwfctl\s+(verify|pre-open|arch\s+check)\b|\bpytest\b|\bruff\s+check\b|\bmypy\b")
COMMIT = re.compile(r"\bgit\s+commit\b")
WRITERS = {"Edit", "Write", "NotebookEdit", "MultiEdit"}
# A gap longer than this between two messages isn't counted as active time.
IDLE = 300


def parse_ts(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if dt else "unknown"


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def worktree_path(branch, override):
    if override:
        return Path(override).resolve()
    path = None
    for line in run("git", "worktree", "list", "--porcelain").stdout.splitlines():
        if line.startswith("worktree "):
            path = line[len("worktree "):]
        elif line == f"branch refs/heads/{branch}":
            return Path(path)
    # A removed worktree's transcripts stay under the path it had, and
    # workmux puts every worktree beside this one.
    here = Path(run("git", "rev-parse", "--show-toplevel").stdout.strip())
    return here.parent / branch


def transcript_dir(path):
    return Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9-]", "-", str(path))


def state_dir(branch, override):
    if override:
        return Path(override)
    own = run("wfctl", "state-dir").stdout.strip()
    if not own:
        sys.exit("`wfctl state-dir` printed nothing; pass --state-dir")
    return Path(own).parent / branch


def label_intervals(issue, label):
    """The intervals the label was on, from the issue's timeline, oldest first."""
    jq = (f'.[] | select((.event == "labeled" or .event == "unlabeled") and .label.name == "{label}")'
          ' | [.event, .created_at] | @tsv')
    proc = run("gh", "api", "--paginate", f"repos/{{owner}}/{{repo}}/issues/{issue}/timeline", "--jq", jq)
    if proc.returncode != 0:
        sys.exit(f"couldn't read #{issue}'s timeline: {proc.stderr.strip()}")
    intervals, start = [], None
    for line in proc.stdout.splitlines():
        event, ts = line.split("\t")
        if event == "labeled" and start is None:
            start = parse_ts(ts)
        elif event == "unlabeled" and start is not None:
            intervals.append((start, parse_ts(ts)))
            start = None
    if start is not None:
        intervals.append((start, None))
    return intervals


def read_events(sdir):
    path = sdir / "events.jsonl"
    if not path.exists():
        return []
    events = []
    for line in path.read_text(errors="replace").splitlines():
        try:
            e = json.loads(line)
            e["_ts"] = parse_ts(e["ts"])
        except (ValueError, KeyError, TypeError):
            continue
        events.append(e)
    return sorted(events, key=lambda e: e["_ts"])


def read_messages(tdir):
    """One entry per message ID across every transcript in the folder."""
    messages, stats, sessions = {}, Counter(), set()
    for path in sorted(tdir.rglob("*.jsonl")):
        if "tool-results" in path.parts:
            continue
        subagent = path.parent.name == "subagents"
        desc = ""
        if subagent:
            stats["subagent files"] += 1
            meta = path.with_suffix(".meta.json")
            if meta.exists():
                try:
                    desc = json.loads(meta.read_text()).get("description") or ""
                except ValueError:
                    pass
        else:
            stats["coordinator files"] += 1
            sessions.add(path.stem)
        for line in path.open(errors="replace"):
            try:
                e = json.loads(line)
            except ValueError:
                stats["unreadable lines"] += 1
                continue
            if e.get("type") != "assistant":
                continue
            msg = e.get("message") or {}
            usage, ts = msg.get("usage"), e.get("timestamp")
            if not usage or not ts:
                continue
            if msg.get("model") == "<synthetic>":
                # Claude Code writes these itself, with zero usage, and no API
                # call stands behind them.
                stats["synthetic messages"] += 1
                continue
            key = msg.get("id")
            if not key:
                key = "uuid:" + str(e.get("uuid"))
                stats["records without a message ID"] += 1
            tools, commands = set(), []
            for block in msg.get("content") or []:
                if isinstance(block, dict) and block.get("type") == "tool_use":
                    tools.add(block.get("name"))
                    if block.get("name") == "Bash":
                        commands.append(str((block.get("input") or {}).get("command", "")))
            stamp = parse_ts(ts)
            prior = messages.get(key)
            if prior is None:
                messages[key] = dict(ts=stamp, usage=usage, model=msg.get("model"), subagent=subagent,
                                     desc=desc, tools=tools, commands=commands, file=path)
            elif prior["file"] == path:
                stats["repeated records of one message"] += 1
                prior["tools"] |= tools
                prior["commands"] += commands
                prior["usage"] = usage
            else:
                # A branched or forked session's copy of an earlier message,
                # counted once per file it was copied into. The earliest
                # record's file stays the source.
                copies = prior.setdefault("copies", set())
                if path not in copies:
                    copies.add(path)
                    stats["copies in another session file"] += 1
                if stamp < prior["ts"]:
                    prior.update(ts=stamp, subagent=subagent, desc=desc, file=path)
    return messages, stats, sessions


def branch_commits(branch):
    """Commit times on the branch and not on the trunk, or None with no ref."""
    for ref in (branch, f"origin/{branch}"):
        if run("git", "rev-parse", "--verify", "--quiet", ref).returncode == 0:
            out = run("git", "log", "--format=%cI", f"origin/HEAD..{ref}").stdout
            return [parse_ts(line) for line in out.split()]
    return None


def step_at(events, ts):
    step = None
    for e in events:
        if e["_ts"] > ts:
            break
        if e["event"] in ("start", "resume") and e.get("step"):
            step = e["step"]
    return step


def stage_of(m, events, review_began):
    if m["subagent"] and REVIEWER.search(m["desc"]):
        return "review"
    if any(VERIFY.search(c) for c in m["commands"]):
        return "verification"
    if review_began and m["ts"] >= review_began:
        if m["subagent"] or m["tools"] & WRITERS or any(COMMIT.search(c) for c in m["commands"]):
            return "correction"
        return "review"
    step = step_at(events, m["ts"])
    if step is None:
        return "unattributed"
    return "planning" if step in PLANNING_STEPS else "implementation"


def within(ts, intervals, now):
    return any(start <= ts < (end or now) for start, end in intervals)


def active_seconds(stamps):
    stamps = sorted(stamps)
    gaps = ((b - a).total_seconds() for a, b in zip(stamps, stamps[1:]))
    return sum(g for g in gaps if g <= IDLE)


def summarize(branch, issue, mode, intervals, interval_source, tdir, sdir, now):
    began = time.monotonic()
    events = read_events(sdir)
    review_starts = [e for e in events if e["event"] == "review-start"]
    review_began = review_starts[0]["_ts"] if review_starts else None
    unknowns = []
    if tdir.is_dir():
        messages, stats, sessions = read_messages(tdir)
    else:
        messages, stats, sessions = {}, Counter(), set()
        unknowns.append("All Claude Code usage: the branch has no transcript folder on this machine, so its"
                        " sessions ran elsewhere or their transcripts were removed")
    if not events:
        unknowns.append("Stages and review runs: the branch has no wfctl event log")

    counted = {k: m for k, m in messages.items() if within(m["ts"], intervals, now)}
    before = sum(1 for m in messages.values() if m["ts"] < intervals[0][0])
    outside = len(messages) - len(counted) - before

    table = defaultdict(Counter)
    for m in counted.values():
        row = (stage_of(m, events, review_began), "subagents" if m["subagent"] else "coordinator")
        table[row]["messages"] += 1
        for k in USAGE_KEYS:
            table[row][k] += m["usage"].get(k) or 0
    models = Counter(m["model"] for m in counted.values())
    counted_sessions = {m["file"].parent.parent.name if m["subagent"] else m["file"].stem
                        for m in counted.values()}
    subagents = {m["file"] for m in counted.values() if m["subagent"]}

    in_window = [e for e in events if within(e["_ts"], intervals, now)]
    rounds = Counter(e["group"] for e in in_window if e["event"] == "review-start")
    sign_offs = sum(1 for e in in_window if e["event"] in ("review-sign-off", "sign-off"))
    restarts = sum(1 for e in in_window if e["event"] == "session-restart-send" and e.get("text") == "/clear")
    verifies = Counter(e.get("kind", "full") for e in in_window if e["event"] == "verify")

    slots = Counter()
    for e in in_window:
        if e["event"] != "review-start":
            continue
        rj = sdir / "reviews" / e["group"] / "runs" / f"{e['run']:03d}" / "run.json"
        try:
            reviewers = json.loads(rj.read_text()).get("reviewers") or []
        except (OSError, ValueError):
            unknowns.append(f"Reviewer models for {e['group']} run {e['run']}: its run.json is missing or unreadable")
            continue
        for r in reviewers:
            slots[r.get("model") or "unnamed"] += 1
    for model, n in sorted(slots.items()):
        if model != "claude":
            unknowns.append(f"{model} reviewer slots ({n}): these run outside Claude Code, so their usage isn't in"
                            " these transcripts. A Claude subagent standing in for one is counted under review")

    commits = branch_commits(branch)
    if commits is None:
        unknowns.append("Commits: neither the branch nor `origin/` has a ref for it on this machine")
        commits = []
    in_commits = [t for t in commits if within(t, intervals, now)]
    after_review = [t for t in in_commits if review_began and t >= review_began]

    if not rounds and table.get(("review", "subagents")):
        unknowns.append("Review runs and correction: reviewer subagents ran, but wfctl recorded no review run in"
                        " the interval, so fixes after the review are counted as implementation")

    stamps = [m["ts"] for m in counted.values()]
    digest = hashlib.sha256("\n".join(
        f"{k} " + " ".join(str(counted[k]["usage"].get(u) or 0) for u in USAGE_KEYS) for k in sorted(counted)
    ).encode()).hexdigest()

    return dict(
        version=VERSION, branch=branch, issue=issue, mode=mode, interval_source=interval_source,
        intervals=[(iso(s), iso(e) if e else "open") for s, e in intervals], extracted_at=iso(now),
        sessions=len(counted_sessions), sessions_in_folder=len(sessions), subagents=len(subagents),
        messages=len(counted), excluded_before=before, excluded_outside=outside, stats=dict(stats),
        table={f"{s}|{r}": dict(c) for (s, r), c in sorted(table.items())}, models=dict(models),
        commits=len(in_commits), commits_after_review=len(after_review),
        rounds=dict(rounds), sign_offs=sign_offs, restarts=restarts, verifies=dict(verifies),
        slots=dict(slots), first=iso(min(stamps)) if stamps else "unknown",
        last=iso(max(stamps)) if stamps else "unknown",
        active_minutes=round(active_seconds(stamps) / 60, 1) if stamps else None,
        unknowns=unknowns, digest=digest, seconds=round(time.monotonic() - began, 2),
    )


def fmt(n):
    return f"{n:,}"


def render(s):
    st = s["stats"]
    out = [f"# Measurement summary for {s['branch']}", "",
           f"- Extraction: {s['version']}, at {s['extracted_at']}, in {s['seconds']} s [tool]"]
    if s["mode"] == "prospective":
        out.append(f"- Mode: prospective, selected by the `{LABEL}` label on #{s['issue']} [tool]")
    else:
        out.append(f"- Mode: recovery, over an interval chosen afterward ({s['interval_source']}) [agent]")
    out += [f"- Interval: {start} to {end}" for start, end in s["intervals"]]
    out.append(f"- Sources: {s['sessions']} of the {s['sessions_in_folder']} sessions in the transcript folder,"
               f" {s['subagents']} subagents, and {fmt(s['messages'])} messages, each counted once [tool]")
    out.append(f"- Not counted: {s['excluded_before']} messages before the interval,"
               f" {s['excluded_outside']} after it or between intervals,"
               f" {fmt(st.get('repeated records of one message', 0))} repeated records of a counted message,"
               f" {st.get('copies in another session file', 0)} copies in a branched or forked session,"
               f" and {fmt(st.get('synthetic messages', 0))} records Claude Code wrote without an API call [tool]")
    if st.get("records without a message ID"):
        out.append(f"- Records without a message ID, counted once each: {st['records without a message ID']} [tool]")
    out += ["", "## Usage by stage", "",
            "The token counts are what the host recorded [tool]. The script assigns each stage by its rules,"
            " and nobody recorded it.", "",
            "| Stage | Agent | Messages | Input | Cache writes | Cache reads | Output |",
            "|---|---|---|---|---|---|---|"]
    total = Counter()
    for key, c in s["table"].items():
        stage, role = key.split("|")
        out.append(f"| {stage} | {role} | {fmt(c['messages'])} | {fmt(c['input_tokens'])} |"
                   f" {fmt(c['cache_creation_input_tokens'])} | {fmt(c['cache_read_input_tokens'])} |"
                   f" {fmt(c['output_tokens'])} |")
        total.update(c)
    out.append(f"| total | | {fmt(total['messages'])} | {fmt(total['input_tokens'])} |"
               f" {fmt(total['cache_creation_input_tokens'])} | {fmt(total['cache_read_input_tokens'])} |"
               f" {fmt(total['output_tokens'])} |")
    joined = lambda d: ", ".join(f"{k} {v}" for k, v in sorted(d.items())) or "none"  # noqa: E731
    active = f"{s['active_minutes']} min" if s["active_minutes"] is not None else "unknown"
    out += ["", "## Reviews and time", "",
            f"- Review runs started: {joined(s['rounds'])}; sign-offs: {s['sign_offs']};"
            f" reviewer slots: {joined(s['slots'])} [tool]",
            f"- Commits: {s['commits']}, of which {s['commits_after_review']} came after the first review run"
            " [tool]",
            f"- Verify runs: {joined(s['verifies'])}; session restarts by wfctl: {s['restarts']} [tool]",
            f"- Models: {joined(s['models'])} [tool]",
            f"- First and last counted message: {s['first']}, {s['last']}. Active time is {active},"
            f" counting gaps of up to {IDLE // 60} minutes between messages [tool]",
            "", "## Unknown", ""]
    out += [f"- {u}" for u in s["unknowns"]] or ["- none"]
    out += ["", f"digest: {s['digest']}", ""]
    return "\n".join(out)


def write_whole(path, text):
    path = Path(path)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    with os.fdopen(fd, "w") as f:
        f.write(text)
    os.replace(tmp, path)


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("branch")
    p.add_argument("--recover", nargs=2, metavar=("START", "END"),
                   help="measure this interval of a branch that wasn't enrolled (ISO 8601, UTC)")
    p.add_argument("--label", default=LABEL)
    p.add_argument("--worktree", help="the worktree's path, if it isn't beside this one")
    p.add_argument("--transcripts", help="the transcript folder, instead of the one the worktree path gives")
    p.add_argument("--state-dir", help="the branch's wfctl state directory")
    p.add_argument("--out", help="write the summary to this file, replacing it")
    p.add_argument("--json", action="store_true", help="print the summary's data as JSON")
    a = p.parse_args()

    match = re.match(r"(\d+)-", a.branch)
    issue = match.group(1) if match else None
    now = datetime.now(timezone.utc)
    if a.recover:
        intervals = [(parse_ts(a.recover[0]), parse_ts(a.recover[1]))]
        mode, source = "recovery", f"{a.recover[0]} to {a.recover[1]}"
    else:
        if not issue:
            sys.exit(f"{a.branch} names no issue, so no label can select it; use --recover")
        intervals = label_intervals(issue, a.label)
        if not intervals:
            print(f"{a.branch}: not enrolled. #{issue} has never had the `{a.label}` label,"
                  " so nothing is measured and nothing is written.")
            return
        mode, source = "prospective", f"`{a.label}` label on #{issue}"

    tdir = Path(a.transcripts) if a.transcripts else transcript_dir(worktree_path(a.branch, a.worktree))
    s = summarize(a.branch, issue, mode, intervals, source, tdir, state_dir(a.branch, a.state_dir), now)
    if a.json:
        print(json.dumps(s, indent=1, default=str))
        return
    text = render(s)
    if a.out:
        write_whole(a.out, text)
    print(text)


if __name__ == "__main__":
    main()
