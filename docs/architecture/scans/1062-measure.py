"""Summarize the usage of one branch's agents while the branch was selected for measurement (#1062).

Usage:
  python3 docs/architecture/scans/1062-measure.py BRANCH [--out FILE] [--json] [--records FILE]
  python3 docs/architecture/scans/1062-measure.py BRANCH --recover START END [--out FILE]
  python3 docs/architecture/scans/1062-measure.py BRANCH --from-records FILE [--recover START END]

One script serves every worktree. Run it from any checkout, naming the branch,
rather than copying it into a branch's spec folder. It makes no model call, so
two runs over the same evidence give the same summary and the same digest.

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

Two layers. A reader turns one agent's logs into measurement records, and the
summary reads only those records plus wfctl's own event log. The Claude Code
reader is the only one today. Another agent needs its own reader that writes
the same records, and `--from-records` summarizes them. `--records` writes the
records the Claude Code reader produced, one JSON object per line, after a
header line naming the format and counting what the reader skipped. They hold
counts, timestamps, and flags, and no message text, command, path, or subagent
description. Every record has `kind`, `agent`, `session`, and `ts`:

1. `call`: one model call. `role` is `coordinator` or `subagent`, with
   `subagent` naming it. `model`, the four token counts `input`, `cache_write`,
   `cache_read`, and `output`, and the flags `review`, `verify`, `commit`,
   `writes`, and `measurement`. A coordinator call also has its `turn`.
2. `prompt`: a message that started a coordinator turn. `sender` is `person`,
   `hook`, or `agent`, and `origin` says whether the agent recorded the
   sender or the reader inferred it. `wait_s` is the time since the agent's
   last message in the same session, or null for a session's first prompt.
3. `compaction`: one compaction. It has the four token counts when the agent
   recorded the call, and null counts when it recorded only that the
   compaction happened.
4. `final-context`: the agent's own token figure for a finished subagent.
5. `install`: a skill install the agent's logs show, with the version and
   where the skills came from.
6. `host`: the agent's own version, with `records` counting the log entries
   that named it.

Claude Code specifics. Claude Code writes one transcript record per content
block of a message, and each record repeats the message's usage. When a
session is branched or forked, the new file gets a copy of the earlier
messages. That's why the reader counts a call once per message ID across
every file in the folder. A record with usage but no message ID is counted
once per record UUID, and the summary reports how many there were. Records
whose model is `<synthetic>` are left out, since Claude Code writes those
itself without an API call.

Claude Code reports a token figure for each finished subagent in the
notification that tells the coordinator it's done. That figure is the token
count of the subagent's last call alone: its final context plus its reply.
It isn't what the subagent used across its calls. On 2026-12-10 it matched
the last call exactly for all 2,196 notifications on the maintainer's
machine, so the summary prints it beside the counted calls as final context
size and never adds it to usage.

Claude Code records a compaction call's usage in the session's
`subagents/model-calls/*.record` files. Before 2026-12-08 it recorded only the
compaction summary, so an older compaction counts as unknown usage.

Prompts. Claude Code marks a typed prompt with `origin.kind == "human"`. The
summary counts a prompt that arrived within 3 seconds of a wfctl
`session-restart-send` event as the restart hook's, since that hook types
into the pane. The auto-continue hook's message is a meta record that starts
with "Stop hook feedback", and a message another session sent carries a
`body` in its origin. Records written before Claude Code recorded an origin
are inferred from their shape.

Time. Agent time is, for each turn, the time from its prompt to the
coordinator's last call before the next prompt. It includes running tools and
any permission prompt the agent waited at. Waiting time is the time from the
agent's last message to the person's next prompt, so it includes the time the
person spent reading. The person's active effort isn't in any log, so the
summary reports it as unknown.

Stages. The script gives each counted call one stage, using the first rule
that matches. These are classification rules, not measurements, and the
summary says so.
1. review: a subagent whose description names a review, such as
   "Security reviewer s2 round 3", "Plan review re-review", or
   "Pre-code testing review".
2. verification: a call that runs `wfctl verify`, `wfctl pre-open`,
   `wfctl arch check`, pytest, ruff, or mypy.
3. After the branch's first `review-start` event: a call that edits a file
   or commits is correction, and so is every call of a subagent that isn't
   a reviewer. The coordinating agent's other calls are review, since they
   dispatch reviewers and reconcile their reports.
4. Before that event: the pipeline step from wfctl's last `start` or `resume`
   event. brainstorm to decompose, plan review, and test planning are
   planning, and any other step is implementation. A call before any such
   event is unattributed.

Measurement overhead. A coordinator turn that runs this script, or one of
the per-branch extractors written before it, is a measurement turn. Its calls are left out of the stages and reported on their
own line, beside this run's own time. The script can't split a turn, so a
turn that also did other work counts as measurement in full. Run the script
in a turn of its own to keep that line exact.

Skill identity. The summary reads the worktree's `.wf-skills-manifest.json`
for the installed version, content hash, and install time, and lists the
installs the logs show. When the last install came after the interval began,
the hash of the skills used before it is unknown, since wfctl doesn't keep
the earlier manifest.

Unknowns. If wfctl assigned a reviewer slot to a model other than Claude, that
reviewer ran outside Claude Code. Its usage isn't in these transcripts, so the
summary reports it as unknown. If a branch has no transcript folder, all of
its usage is unknown.

Output. A Markdown summary with no message content, command line, path, or
subagent description, so it can be committed with the spec folder. `--out`
replaces the whole file, so a second extraction rewrites the summary instead
of adding to it. The digest line is a hash of the counted calls and their
usage, so two extractions over the same evidence print the same digest.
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

VERSION = "1062-measure 2"
RECORDS = "measure-records 1"
LABEL = "measure"
TOKENS = ("input", "cache_write", "cache_read", "output")
CC_TOKENS = dict(input="input_tokens", cache_write="cache_creation_input_tokens",
                 cache_read="cache_read_input_tokens", output="output_tokens")
PLANNING_STEPS = {"brainstorm", "specify", "clarify", "plan", "plan-review", "tasks",
                  "test-planning", "analyze", "decompose"}
REVIEWER = re.compile(r"\b(security|code|plan|testing)\s+(re-)?review(er)?\b|\bre-review\b", re.I)
VERIFY = re.compile(r"\bwfctl\s+(verify|pre-open|arch\s+check)\b|\bpytest\b|\bruff\s+check\b|\bmypy\b")
COMMIT = re.compile(r"\bgit\s+commit\b")
# This script, and the per-branch extractors written before it, so a
# recovered summary also separates the turns that measured it.
MEASURE = re.compile(r"\b(1062-measure|metrics-extract|extract-\d+|tok\d*)\.py\b")
WRITERS = {"Edit", "Write", "NotebookEdit", "MultiEdit"}
FINAL_CONTEXT = re.compile(r"<task-id>(\w+)</task-id>(?:(?!<task-id>).)*?<subagent_tokens>(\d+)</subagent_tokens>", re.S)
INSTALLED = re.compile(r"Installed from wfctl ([0-9][\w.+-]*) (?:—|\\u2014) ([^\"\\]+)")
# Claude Code's own records that start no turn: tool output it echoes, and
# the caveat it writes around a local command.
NOT_A_PROMPT = ("<local-command-stdout>", "<local-command-caveat>", "<local-command-stderr>",
                "<task-notification>", "<bash-stdout>", "<bash-stderr>")
HOOK_FEEDBACK = "Stop hook feedback"
RESTART_MATCH = 3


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


def read_manifest(worktree):
    try:
        data = json.loads((worktree / ".wf-skills-manifest.json").read_text())
    except (OSError, ValueError):
        return {}
    return {layer: {k: v.get(k) for k in ("wfctl_version", "content_hash", "installed_at")}
            for layer, v in data.items() if isinstance(v, dict)}


# --- Claude Code reader ---------------------------------------------------


def _text(msg):
    content = (msg or {}).get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
            return None
        return " ".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    return ""


def _sender(e, text):
    """Who sent a user record that starts a turn, or None for one that doesn't."""
    origin = e.get("origin")
    if e.get("isCompactSummary") or text is None:
        return None
    if e.get("isMeta"):
        return ("hook", "inferred") if text.lstrip().startswith(HOOK_FEEDBACK) else None
    if isinstance(origin, dict):
        if origin.get("kind") == "human":
            return "person", "recorded"
        if "body" in origin:
            return "agent", "recorded"
        return None
    text = text.lstrip()
    if not text or text.startswith(NOT_A_PROMPT):
        return None
    return "person", "inferred"


def _call(e, role, subagent, desc):
    msg = e.get("message") or {}
    tools, commands = set(), []
    for block in msg.get("content") or []:
        if isinstance(block, dict) and block.get("type") == "tool_use":
            tools.add(block.get("name"))
            if block.get("name") == "Bash":
                commands.append(str((block.get("input") or {}).get("command", "")))
    usage = msg.get("usage") or {}
    return dict(kind="call", agent="claude-code", session=None, ts=e["timestamp"], role=role, subagent=subagent,
                model=msg.get("model"), review=bool(subagent and REVIEWER.search(desc)),
                verify=any(VERIFY.search(c) for c in commands),
                commit=any(COMMIT.search(c) for c in commands), writes=bool(tools & WRITERS),
                measurement=any(MEASURE.search(c) for c in commands),
                **{k: usage.get(v) or 0 for k, v in CC_TOKENS.items()})


def claude_code_records(tdir):
    """Measurement records for every transcript in one Claude Code project folder."""
    calls, stats, other, hosts = {}, Counter(), [], Counter()
    for main in sorted(tdir.glob("*.jsonl")):
        session = main.stem
        files = [(main, "coordinator", None, "")]
        for sub in sorted((tdir / session / "subagents").glob("agent-*.jsonl")):
            desc = ""
            try:
                desc = json.loads(sub.with_suffix(".meta.json").read_text()).get("description") or ""
            except (OSError, ValueError):
                pass
            files.append((sub, "subagent", sub.stem[len("agent-"):], desc))
        stats["sessions"] += 1
        stats["subagent files"] += len(files) - 1
        for path, role, subagent, desc in files:
            turn, last_assistant, undated = 0, None, []
            for line in path.open(errors="replace"):
                if "subagent_tokens" in line:
                    undated += [dict(kind="final-context", agent="claude-code", session=session,
                                     subagent=m.group(1), tokens=int(m.group(2)))
                                for m in FINAL_CONTEXT.finditer(line)]
                if "Installed from wfctl" in line:
                    # The origin names a path for a working copy, which the
                    # summary leaves out.
                    undated += [dict(kind="install", agent="claude-code", session=session, version=m.group(1),
                                     source="working copy" if "working copy" in m.group(2) else m.group(2).strip())
                                for m in INSTALLED.finditer(line)]
                try:
                    e = json.loads(line)
                except ValueError:
                    stats["unreadable lines"] += 1
                    continue
                if e.get("version"):
                    hosts[e["version"]] += 1
                ts = e.get("timestamp")
                if not ts:
                    continue
                # A notice or install line on a record with no timestamp of
                # its own takes the next timestamped record's.
                other += [dict(r, ts=ts) for r in undated]
                undated = []
                if e.get("type") == "assistant":
                    msg = e.get("message") or {}
                    if not msg.get("usage"):
                        continue
                    if msg.get("model") == "<synthetic>":
                        stats["synthetic messages"] += 1
                        continue
                    last_assistant = ts
                    key = msg.get("id")
                    if not key:
                        key = "uuid:" + str(e.get("uuid"))
                        stats["records without a message ID"] += 1
                    call = _call(e, role, subagent, desc)
                    call.update(session=session, turn=turn if role == "coordinator" else None)
                    prior = calls.get(key)
                    if prior is None:
                        calls[key] = dict(call, _file=path, _id=key)
                    elif prior["_file"] == path:
                        stats["repeated records of one message"] += 1
                        for flag in ("verify", "commit", "writes", "measurement"):
                            prior[flag] = prior[flag] or call[flag]
                        prior.update({k: call[k] for k in TOKENS})
                    else:
                        # A branched or forked session's copy of an earlier
                        # message. The earliest record's file stays the source.
                        stats["copies in another session file"] += 1
                        if ts < prior["ts"]:
                            prior.update(call, _file=path)
                    continue
                if e.get("type") != "user" or role != "coordinator":
                    continue
                if e.get("isCompactSummary"):
                    other.append(dict(kind="compaction", agent="claude-code", session=session, ts=ts,
                                      recorded=False, **{k: None for k in TOKENS}))
                    continue
                text = _text(e.get("message"))
                who = _sender(e, text)
                if not who:
                    continue
                turn += 1
                wait = (parse_ts(ts) - parse_ts(last_assistant)).total_seconds() if last_assistant else None
                other.append(dict(kind="prompt", agent="claude-code", session=session, ts=ts,
                                  sender=who[0], origin=who[1], wait_s=wait, turn=turn))
        for rec in sorted((tdir / session / "subagents" / "model-calls").glob("*.record")):
            for line in rec.open(errors="replace"):
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                a = e.get("attachment") or {}
                usage = (a.get("came") or {}).get("usage")
                if usage and a.get("source") == "compact":
                    other.append(dict(kind="compaction", agent="claude-code", session=session,
                                      ts=e.get("timestamp"), recorded=True,
                                      model=(a.get("sent") or {}).get("model"),
                                      **{k: usage.get(v) or 0 for k, v in CC_TOKENS.items()}))
    # A turn that runs this script is a measurement turn, every call of it.
    measuring = {(c["session"], c["turn"]) for c in calls.values() if c["measurement"] and c["turn"] is not None}
    for c in calls.values():
        if (c["session"], c["turn"]) in measuring:
            c["measurement"] = True
    out = [{k: v for k, v in c.items() if k != "_file"} for c in calls.values()]
    out += [r for r in other if r["ts"]]
    out += [dict(kind="host", agent="claude-code", session=None, ts=None, version=v, records=n)
            for v, n in sorted(hosts.items())]
    return out, stats


def write_records(path, records, stats):
    # The reader's counts of what it skipped travel in the header, so a
    # summary from the records says the same as one from the transcripts.
    lines = [json.dumps(dict(format=RECORDS, skipped=dict(stats)), sort_keys=True)]
    lines += [json.dumps({k: v for k, v in r.items() if not k.startswith("_")}, sort_keys=True)
              for r in sorted(records, key=lambda r: (r["kind"], r["ts"] or "", r.get("_id") or ""))]
    write_whole(path, "\n".join(lines) + "\n")


def read_records(path):
    lines = Path(path).read_text().splitlines()
    head = json.loads(lines[0]) if lines else {}
    if head.get("format") != RECORDS:
        sys.exit(f"{path} isn't in the {RECORDS} format")
    return [json.loads(line) for line in lines[1:] if line.strip()], Counter(head.get("skipped") or {})


# --- Summary ----------------------------------------------------------------


def branch_commits(branch, since):
    """Commit times on the branch's own line since the interval began, or None with no ref.

    Following first parents rather than excluding the trunk keeps a branch's
    commits countable after its PR merges into the trunk."""
    for ref in (branch, f"origin/{branch}"):
        if run("git", "rev-parse", "--verify", "--quiet", ref).returncode == 0:
            out = run("git", "log", "--first-parent", "--no-merges", "--format=%cI",
                      f"--since={iso(since)}", ref).stdout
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


def stage_of(c, events, review_began):
    if c["review"]:
        return "review"
    if c["verify"]:
        return "verification"
    if review_began and c["_ts"] >= review_began:
        if c["role"] == "subagent" or c["writes"] or c["commit"]:
            return "correction"
        return "review"
    step = step_at(events, c["_ts"])
    if step is None:
        return "unattributed"
    return "planning" if step in PLANNING_STEPS else "implementation"


def within(ts, intervals, now):
    return any(start <= ts < (end or now) for start, end in intervals)


def add(counter, rec):
    counter["calls"] += 1
    for k in TOKENS:
        counter[k] += rec.get(k) or 0


def summarize(branch, issue, mode, intervals, interval_source, records, stats, events, sdir, manifest, now, began):
    unknowns = []
    if not records:
        unknowns.append("All agent usage: the branch has no transcript folder on this machine, so its"
                        " sessions ran elsewhere or their transcripts were removed")
    if not events:
        unknowns.append("Stages and review runs: the branch has no wfctl event log")
    for r in records:
        r["_ts"] = parse_ts(r["ts"]) if r.get("ts") else None
    by_kind = defaultdict(list)
    for r in records:
        by_kind[r["kind"]].append(r)
    calls = by_kind["call"]
    counted = [c for c in calls if within(c["_ts"], intervals, now)]
    before = sum(1 for c in calls if c["_ts"] < intervals[0][0])
    outside = len(calls) - len(counted) - before
    delivery = [c for c in counted if not c.get("measurement")]
    measuring = [c for c in counted if c.get("measurement")]

    review_starts = [e for e in events if e["event"] == "review-start"]
    review_began = review_starts[0]["_ts"] if review_starts else None
    table = defaultdict(Counter)
    for c in delivery:
        add(table[(stage_of(c, events, review_began), c["role"] + "s" if c["role"] == "subagent" else c["role"])], c)
    overhead = Counter()
    for c in measuring:
        add(overhead, c)
    models = Counter(c["model"] for c in counted)
    sessions = {c["session"] for c in counted}
    subagents = {c["subagent"] for c in counted if c["role"] == "subagent"}

    compactions = [r for r in by_kind["compaction"] if within(r["_ts"], intervals, now)]
    recorded = [r for r in compactions if r.get("recorded")]
    compaction = Counter()
    for r in recorded:
        add(compaction, r)
    # Claude Code writes both a summary record and, since 2026-12-08, a call
    # record for one compaction, so a summary within a minute of a call
    # record is the same compaction.
    unmatched = [r for r in compactions if not r.get("recorded") and not any(
        q["session"] == r["session"] and abs((q["_ts"] - r["_ts"]).total_seconds()) <= 60 for q in recorded)]
    if unmatched:
        unknowns.append(f"Compaction usage for {len(unmatched)} compactions: the agent recorded that they"
                        " happened but not what they used")

    per_subagent = defaultdict(Counter)
    last_call = {}
    for c in counted:
        if c["role"] == "subagent":
            add(per_subagent[c["subagent"]], c)
            if c["subagent"] not in last_call or c["_ts"] >= last_call[c["subagent"]]["_ts"]:
                last_call[c["subagent"]] = c
    final = {r["subagent"]: r["tokens"] for r in by_kind["final-context"] if r["subagent"] in subagents}
    final_matches = sum(1 for s, t in final.items() if t == sum(last_call[s].get(k) or 0 for k in TOKENS))
    final_used = sum(sum(per_subagent[s][k] for k in TOKENS) for s in final)

    restart_sends = [e["_ts"] for e in events if e["event"] == "session-restart-send"]
    prompts = [p for p in by_kind["prompt"] if within(p["_ts"], intervals, now)]
    for p in prompts:
        if p["sender"] == "person" and any(abs((p["_ts"] - t).total_seconds()) <= RESTART_MATCH
                                           for t in restart_sends):
            p["sender"] = "hook"
    senders = Counter(p["sender"] for p in prompts)
    inferred = sum(1 for p in prompts if p.get("origin") == "inferred")
    person = [p for p in prompts if p["sender"] == "person"]
    waited = [p for p in person if p.get("wait_s") is not None]
    longest = sorted((p["wait_s"] for p in waited), reverse=True)[:3]

    turn_end = {}
    for c in counted:
        if c["role"] == "coordinator" and c.get("turn") is not None:
            key = (c["session"], c["turn"])
            turn_end[key] = max(turn_end.get(key, c["_ts"]), c["_ts"])
    agent_time = Counter()
    for p in prompts:
        end = turn_end.get((p["session"], p["turn"]))
        if end:
            measured = any(c.get("measurement") for c in counted
                           if c["session"] == p["session"] and c.get("turn") == p["turn"])
            agent_time["measurement" if measured else "delivery"] += (end - p["_ts"]).total_seconds()

    # Claude Code repeats a tool's output in more than one record, so one
    # install can appear several times within a second.
    installs = list({(r["session"], r["ts"][:19], r["version"], r["source"]): r
                     for r in by_kind["install"] if within(r["_ts"], intervals, now)}.values())
    hosts = {r["version"]: r["records"] for r in by_kind["host"]}
    layers = {k: v for k, v in manifest.items() if v.get("content_hash")}
    for layer, v in layers.items():
        at = parse_ts(v["installed_at"]) if v.get("installed_at") else None
        if at and at > intervals[0][0]:
            unknowns.append(f"Skill bundle hash for the `{layer}` layer before {iso(at)}: it was reinstalled"
                            " during the interval, and wfctl keeps only the latest install's manifest")
    if not layers:
        unknowns.append("Skill bundle hash: the worktree has no install manifest on this machine")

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

    commits = branch_commits(branch, intervals[0][0])
    if commits is None:
        unknowns.append("Commits: neither the branch nor `origin/` has a ref for it on this machine")
        commits = []
    in_commits = [t for t in commits if within(t, intervals, now)]
    after_review = [t for t in in_commits if review_began and t >= review_began]

    if not rounds and table.get(("review", "subagents")):
        unknowns.append("Review runs and correction: reviewer subagents ran, but wfctl recorded no review run in"
                        " the interval, so fixes after the review are counted as implementation")
    if len(person) > len(waited):
        unknowns.append(f"Waiting time before {len(person) - len(waited)} prompts: each opened a session, so no"
                        " earlier message in the same session marks when the wait began")
    unknowns.append("The person's active effort: no log records when someone was reading or working, so"
                    " waiting time is an upper bound on it, not a measure")

    stamps = [c["_ts"] for c in counted]
    digest = hashlib.sha256("\n".join(sorted(
        f"{c['ts']} {c['session']} {c.get('subagent') or ''} " + " ".join(str(c.get(k) or 0) for k in TOKENS)
        for c in counted)).encode()).hexdigest()

    return dict(
        version=VERSION, branch=branch, issue=issue, mode=mode, interval_source=interval_source,
        intervals=[(iso(s), iso(e) if e else "open") for s, e in intervals], extracted_at=iso(now),
        sessions=len(sessions), subagents=len(subagents), calls=len(counted),
        excluded_before=before, excluded_outside=outside, stats=dict(stats),
        table={f"{s}|{r}": dict(c) for (s, r), c in sorted(table.items())}, overhead=dict(overhead),
        compaction=dict(compaction), compactions=len(recorded) + len(unmatched), compactions_unmatched=len(unmatched),
        final_context=dict(n=len(final), matches=final_matches, sum=sum(final.values()), used=final_used),
        models=dict(models), hosts=hosts, layers=layers,
        installs=[(iso(r["_ts"]), r["version"], r["source"]) for r in installs],
        senders=dict(senders), inferred=inferred, wait_s=sum(p["wait_s"] for p in waited),
        waited=len(waited), person=len(person), longest=longest,
        hook_wait_s=sum(p["wait_s"] or 0 for p in prompts if p["sender"] == "hook"),
        agent_s=dict(agent_time),
        commits=len(in_commits), commits_after_review=len(after_review),
        rounds=dict(rounds), sign_offs=sign_offs, restarts=restarts, verifies=dict(verifies),
        slots=dict(slots), first=iso(min(stamps)) if stamps else "unknown",
        last=iso(max(stamps)) if stamps else "unknown",
        unknowns=unknowns, digest=digest, seconds=round(time.monotonic() - began, 2),
    )


def fmt(n):
    return f"{n:,}"


def duration(seconds):
    seconds = int(round(seconds))
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f"{h}h {m:02d}m {s:02d}s" if h else f"{m}m {s:02d}s"


def row(label, who, c):
    return (f"| {label} | {who} | {fmt(c.get('calls', 0))} | {fmt(c.get('input', 0))} |"
            f" {fmt(c.get('cache_write', 0))} | {fmt(c.get('cache_read', 0))} | {fmt(c.get('output', 0))} |")


def render(s):
    st = s["stats"]
    out = [f"# Measurement summary for {s['branch']}", "",
           f"- Extraction: {s['version']}, at {s['extracted_at']}, in {s['seconds']} s, with no model call [tool]"]
    if s["mode"] == "prospective":
        out.append(f"- Mode: prospective, selected by the `{LABEL}` label on #{s['issue']} [tool]")
    else:
        out.append(f"- Mode: recovery, over an interval chosen afterward ({s['interval_source']}) [agent]")
    out += [f"- Interval: {start} to {end}" for start, end in s["intervals"]]
    out.append(f"- Sources: {s['sessions']} sessions, {s['subagents']} subagents, and {fmt(s['calls'])} model"
               " calls, each counted once [tool]")
    out.append(f"- Not counted: {s['excluded_before']} calls before the interval,"
               f" {s['excluded_outside']} after it or between intervals,"
               f" {fmt(st.get('repeated records of one message', 0))} repeated records of a counted call,"
               f" {st.get('copies in another session file', 0)} copies in a branched or forked session,"
               f" and {fmt(st.get('synthetic messages', 0))} records the agent wrote without an API call [tool]")
    if st.get("records without a message ID"):
        out.append(f"- Records without a message ID, counted once each: {st['records without a message ID']} [tool]")

    joined = lambda d: ", ".join(f"{k} {v}" for k, v in sorted(d.items())) or "none"  # noqa: E731
    out += ["", "## Environment", "",
            f"- Agent versions: {joined(s['hosts'])} log entries [tool]",
            f"- Models: {joined(s['models'])} calls [tool]"]
    for layer, v in sorted(s["layers"].items()):
        out.append(f"- Skills, `{layer}` layer: wfctl {v['wfctl_version']}, bundle"
                   f" `{(v['content_hash'] or '')[:12]}`, installed {v['installed_at']} [tool]")
    for at, version, source in s["installs"]:
        out.append(f"- Install during the interval: {at}, wfctl {version}, {source} [tool]")

    out += ["", "## Usage by stage", "",
            "The token counts are what the agent recorded [tool]. The script assigns each stage by its rules,"
            " and nobody recorded it.", "",
            "| Stage | Agent | Calls | Input | Cache writes | Cache reads | Output |",
            "|---|---|---|---|---|---|---|"]
    total = Counter()
    for key, c in s["table"].items():
        stage, role = key.split("|")
        out.append(row(stage, role, c))
        total.update(c)
    out.append(row("delivery total", "", total))
    out.append(row("compaction", "", s["compaction"]))
    out.append(row("measurement turns", "coordinator", s["overhead"]))
    fc = s["final_context"]
    out += ["", f"Compactions: {s['compactions']}, of which {s['compactions_unmatched']} have no recorded usage [tool].",
            "",
            f"The agent reported a final context size for {fc['n']} subagents, adding up to {fmt(fc['sum'])} tokens."
            f" For {fc['matches']} of them, it equals the token count of the subagent's last call. Those subagents"
            f" used {fmt(fc['used'])} tokens across all their calls [tool]."]

    agent = s["agent_s"]
    longest = ", ".join(duration(w) for w in s["longest"]) or "none"
    out += ["", "## People and time", "",
            f"- Prompts: {joined(s['senders'])}. The agent recorded the sender for"
            f" {sum(s['senders'].values()) - s['inferred']} of them, and the script inferred the rest [tool]",
            f"- Agent time: {duration(agent.get('delivery', 0))} on delivery and"
            f" {duration(agent.get('measurement', 0))} on measurement, from each prompt to the agent's last call"
            " before the next one. It includes tool runs and permission prompts [tool]",
            f"- Waiting on the person: {duration(s['wait_s'])} across {s['waited']} of {s['person']} prompts,"
            f" longest {longest}. It includes reading time [tool]",
            f"- Idle until a hook prompted the agent: {duration(s['hook_wait_s'])} [tool]",
            f"- Review runs started: {joined(s['rounds'])}; sign-offs: {s['sign_offs']};"
            f" reviewer slots: {joined(s['slots'])} [tool]",
            f"- Commits: {s['commits']}, of which {s['commits_after_review']} came after the first review run"
            " [tool]",
            f"- Verify runs: {joined(s['verifies'])}; session restarts by wfctl: {s['restarts']} [tool]",
            f"- First and last counted call: {s['first']}, {s['last']} [tool]",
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
    began = time.monotonic()
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("branch")
    p.add_argument("--recover", nargs=2, metavar=("START", "END"),
                   help="measure this interval of a branch that wasn't enrolled (ISO 8601, UTC)")
    p.add_argument("--label", default=LABEL)
    p.add_argument("--worktree", help="the worktree's path, if it isn't beside this one")
    p.add_argument("--transcripts", help="the transcript folder, instead of the one the worktree path gives")
    p.add_argument("--from-records", help="summarize these measurement records instead of reading transcripts")
    p.add_argument("--records", help="also write the measurement records to this file")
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

    worktree = worktree_path(a.branch, a.worktree)
    if a.from_records:
        records, stats = read_records(a.from_records)
    else:
        tdir = Path(a.transcripts) if a.transcripts else transcript_dir(worktree)
        records, stats = claude_code_records(tdir) if tdir.is_dir() else ([], Counter())
        if a.records:
            write_records(a.records, records, stats)
    sdir = state_dir(a.branch, a.state_dir)
    s = summarize(a.branch, issue, mode, intervals, source, records, stats, read_events(sdir), sdir,
                  read_manifest(worktree), now, began)
    if a.json:
        print(json.dumps(s, indent=1, default=str))
        return
    text = render(s)
    if a.out:
        write_whole(a.out, text)
    print(text)


if __name__ == "__main__":
    main()
