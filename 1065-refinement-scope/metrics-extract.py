"""Token, time, and intervention extraction for one worktree's Claude Code transcripts.

Version 1065-2. Derived from tok3.py (#1101) through version 1065-1.

Usage is counted once per assistant message ID, keeping the last usage record
seen for that ID, since a streamed message is written as several records that
repeat its usage. A compaction call is read from the session's
`subagents/model-calls/*.record` file, where the harness writes the request
and the usage that came back.

Stage attribution: each assistant message belongs to the wfctl step named by
the latest `start` or `resume` event in the branch's events.jsonl at or before
its timestamp. After 21:57:07Z the pipeline sat at `review` and then
`complete`, so later work is split at the user-prompt timestamps in SEG.

Harness totals: the `<usage>` block of each `<task-notification>` a
coordinating session received (a `queued_command` attachment, not a user
record), one per subagent ID. They are the harness's own
per-agent count and aren't broken down by category.

Prompts: a user record that isn't meta, a compaction summary, a tool result,
or a task notification.
A prompt within 3 s after a `session-restart-send` event is the restart hook's.
Wait is the time from the last assistant record before the prompt to the prompt.

Usage: python3 -I metrics-extract.py <transcript-dir> <events.jsonl> <out.json>
"""
import bisect, collections, glob, json, os, re, sys
from datetime import datetime

K = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
tdir, events_path, out = sys.argv[1:4]

events = [json.loads(line) for line in open(events_path)]
timeline = []
for e in events:
    if e.get("event") in ("start", "resume") and e.get("step"):
        step = e["step"]
        if e.get("event") == "resume" and e.get("command") == "/plan-walkthrough":
            step = "plan (walkthrough of the other #1065 feature)"
        timeline.append((e["ts"], step))
timeline.sort()
tss = [t for t, _ in timeline]
restart_sends = [e["ts"] for e in events if e.get("event") == "session-restart-send"]

SEG = [
    ("2026-12-09T21:57:07", "review: sign-off, full verify, pre-open"),
    ("2026-12-09T23:09:51", "open PR"),
    ("2026-12-09T23:16:48", "post-PR: comment check and spec-folder fixes"),
    ("2026-12-10T01:18:00", "measurement: first summary"),
    ("2026-12-10T01:22:37", "session restart and start-session"),
    ("2026-12-10T01:26:13", "measurement: check of the first summary"),
    ("2026-12-10T01:27:28", "measurement: this update"),
]


def stage(ts):
    if ts[:19] >= SEG[0][0]:
        return [lab for t, lab in SEG if ts[:19] >= t][-1]
    i = bisect.bisect_right(tss, ts[:19] + "Z") - 1
    return timeline[i][1] if i >= 0 else "before first event"


def when(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def usage_by_id(path):
    per, dups = {}, 0
    for line in open(path, errors="replace"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") != "assistant":
            continue
        m = e.get("message") or {}
        u = m.get("usage")
        if not u:
            continue
        key = m.get("id") or e.get("uuid")
        dups += key in per
        per[key] = (e.get("timestamp"), m.get("model"), u)
    return per, dups


def tally(per):
    by_stage = collections.defaultdict(collections.Counter)
    for ts, _, u in per.values():
        s = by_stage[stage(ts)]
        s["calls"] += 1
        for k in K:
            s[k] += u.get(k) or 0
    return {s: dict(c) for s, c in by_stage.items()}


def prompt_text(e):
    c = (e.get("message") or {}).get("content")
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return " ".join(b.get("text", "") for b in c if b.get("type") == "text")
    return ""


rows, prompts, harness, compactions, installs, cc_versions = [], [], {}, [], [], collections.Counter()
for main in sorted(glob.glob(os.path.join(tdir, "*.jsonl"))):
    sess = os.path.basename(main)[:-6]
    last_assistant = None
    for line in open(main, errors="replace"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("version"):
            cc_versions[e["version"]] += 1
        raw = json.dumps(e)
        for m in re.finditer(r"Installed from wfctl ([0-9.]+) \\u2014 ([^\\\"]+)", raw):
            installs.append((e.get("timestamp"), sess[:8], m.group(1), m.group(2).strip()))
        for m in re.finditer(r"<task-id>(\w+)</task-id>(?:(?!<task-id>).)*?<subagent_tokens>(\d+)</subagent_tokens><tool_uses>(\d+)</tool_uses><duration_ms>(\d+)</duration_ms>", raw):
            harness[m.group(1)] = dict(session=sess[:8], tokens=int(m.group(2)), tool_uses=int(m.group(3)), duration_ms=int(m.group(4)))
        if e.get("type") == "assistant":
            last_assistant = e.get("timestamp")
            continue
        if e.get("type") != "user" or e.get("isMeta") or e.get("isCompactSummary"):
            continue
        text = prompt_text(e)
        if not text or text.lstrip().startswith("<task-notification>"):
            continue
        ts = e["timestamp"]
        by_hook = any(abs((when(ts) - when(r)).total_seconds()) <= 3 for r in restart_sends)
        wait = (when(ts) - when(last_assistant)).total_seconds() if last_assistant else None
        prompts.append(dict(session=sess[:8], ts=ts, stage=stage(ts), by_hook=by_hook, wait_s=wait,
                            slash=text.lstrip().startswith("<command")))

    files = [(main, "coordinator", "main session", None)]
    for meta in sorted(glob.glob(os.path.join(tdir, sess, "subagents", "*.meta.json"))):
        m = json.load(open(meta))
        files.append((meta[:-10] + ".jsonl", "subagent", m.get("description"), m.get("model")))
    for path, role, desc, req_model in files:
        per, dups = usage_by_id(path)
        stamps = [ts for ts, _, _ in per.values()]
        rows.append(dict(
            session=sess[:8], role=role, desc=desc, agent_id=os.path.basename(path)[6:-6] if role == "subagent" else None,
            requested_model=req_model, models=dict(collections.Counter(m for _, m, _ in per.values())),
            calls=len(per), duplicate_records=dups,
            first=min(stamps) if stamps else None, last=max(stamps) if stamps else None,
            by_stage=tally(per),
        ))
    for rec in glob.glob(os.path.join(tdir, sess, "subagents", "model-calls", "*.record")):
        for line in open(rec):
            e = json.loads(line)
            a = e.get("attachment") or {}
            u = (a.get("came") or {}).get("usage")
            if u:
                compactions.append(dict(session=sess[:8], ts=e.get("timestamp"), source=a.get("source"),
                                        model=(a.get("sent") or {}).get("model"),
                                        **{k: u.get(k) or 0 for k in K}))

json.dump(dict(version="1065-2", rows=rows, harness_totals=harness, compactions=compactions,
               prompts=prompts, installs=installs, claude_code_versions=dict(cc_versions)),
          open(out, "w"), indent=1)

for r in rows:
    tot = collections.Counter()
    for c in r["by_stage"].values():
        tot.update(c)
    print(r["session"], r["role"][:5], (r["desc"] or "")[:30].ljust(30), r["models"], r["calls"], r["duplicate_records"],
          *(tot[k] for k in K))
