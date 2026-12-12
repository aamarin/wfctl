"""Token and time extraction for #1108, after tok3.py (#878/#1101).

Reads every Claude Code transcript under this worktree's project folder:
the coordinating sessions (<session>.jsonl) and their subagents
(<session>/subagents/agent-*.jsonl with a .meta.json beside each). Usage is
counted once per message id, keeping the last record for that id, since a
streamed message repeats its usage on several lines.

Each assistant message is assigned to a stage by its own timestamp, against
boundaries taken from the branch's wfctl events.jsonl. Reviewer subagents are
also attributed to their group, round, and slot from their description.

Usage: python3 -I extract_1108.py <project-dir> <events.jsonl>
Prints JSON to stdout.
"""
import collections
import json
import os
import re
import sys

EXTRACTION_VERSION = "1108-extract v1"
K = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")

project, events_path = sys.argv[1], sys.argv[2]


def boundaries(events_path):
    ev = [json.loads(line) for line in open(events_path)]
    first = lambda pred: next(e["ts"] for e in ev if pred(e))  # noqa: E731
    start = first(lambda e: e.get("event") == "start")
    review = first(lambda e: e.get("event") == "resume" and e.get("step") == "review")
    signoff = first(lambda e: e.get("event") == "review-sign-off")
    preopen = first(lambda e: e.get("event") == "resume" and e.get("step") == "pre-open")
    return [
        ("research and pilot (implement)", start, review),
        ("code review rounds 1-4", review, signoff),
        ("full verify", signoff, preopen),
        ("pre-open and open PR", preopen, None),
    ]


def stage_of(ts, stages, pr_opened):
    if ts < stages[0][1]:
        return "before wfctl start"
    for name, lo, hi in stages[:-1]:
        if lo <= ts < hi:
            return name
    if ts < pr_opened:
        return stages[-1][0]
    return "after PR opened"


def read(path):
    per, ts = {}, {}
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
        per[key] = (u, m.get("model"))
        ts[key] = e.get("timestamp", "")[:19] + "Z"
    return per, ts


def role(meta):
    d = (meta.get("description") or "")
    m = re.match(r"(Security|Code) reviewer (\w\d)( stand-in)?(?: round (\d))?", d)
    if m:
        group = m.group(1).lower()
        return f"reviewer {group}", int(m.group(4) or 1), m.group(2) + (" stand-in" if m.group(3) else "")
    return "research subagent", None, d


pr_opened = sys.argv[3] if len(sys.argv) > 3 else "9999"
stages = boundaries(events_path)
by_stage = collections.defaultdict(lambda: collections.Counter())
by_run = collections.defaultdict(lambda: collections.Counter())
agents, sessions, models = [], [], collections.Counter()

for name in sorted(os.listdir(project)):
    if not name.endswith(".jsonl"):
        continue
    sid = name[:-6]
    files = [("coordinating", os.path.join(project, name), {})]
    sub = os.path.join(project, sid, "subagents")
    if os.path.isdir(sub):
        for f in sorted(os.listdir(sub)):
            if f.endswith(".meta.json"):
                files.append(("subagent", os.path.join(sub, f[:-10] + ".jsonl"),
                              json.load(open(os.path.join(sub, f)))))
    for kind, path, meta in files:
        per, ts = read(path)
        if not per:
            continue
        who = "coordinating" if kind == "coordinating" else role(meta)[0]
        tot = collections.Counter()
        for key, (u, model) in per.items():
            c = {k: u.get(k) or 0 for k in K}
            c["calls"] = 1
            st = stage_of(ts[key], stages, pr_opened)
            by_stage[(st, who)].update(c)
            tot.update(c)
            models[(who, model)] += 1
        span = (min(ts.values()), max(ts.values()))
        row = dict(session=sid[:8], kind=kind, who=who, start=span[0], end=span[1], **tot)
        if kind == "subagent":
            _, rnd, slot = role(meta)
            row.update(round=rnd, slot=slot)
            if rnd:
                by_run[(who, rnd)].update(tot)
                by_run[(who, rnd)]["agents"] += 1
            agents.append(row)
        else:
            sessions.append(row)

out = dict(
    extraction=EXTRACTION_VERSION,
    stages=[dict(name=n, start=lo, end=hi) for n, lo, hi in stages],
    pr_opened=pr_opened,
    sessions=sessions,
    agents=agents,
    by_stage=[dict(stage=s, who=w, **c) for (s, w), c in sorted(by_stage.items())],
    by_run=[dict(who=w, round=r, **c) for (w, r), c in sorted(by_run.items())],
    models=[dict(who=w, model=m, messages=n) for (w, m), n in sorted(models.items(), key=str)],
)
json.dump(out, sys.stdout, indent=1)
