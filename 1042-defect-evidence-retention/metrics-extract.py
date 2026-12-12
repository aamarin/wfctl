"""Recover token usage by stage and by agent for the 1042-defect-evidence-retention worktree.

Version 1042-1, derived from #1065's metrics-extract.py and #1101's tok3.py.

Usage: python3 metrics-extract.py <transcript folder> <events.jsonl> <output.json>

It reads every session transcript in the folder and each session's subagent
transcripts, counts usage once per assistant message ID, keeping the last usage
record for each ID, and assigns each coordinator message to the stage whose
start time precedes it. A subagent is assigned to the stage its first message
falls in. It writes counts only, never message content.
"""
import glob
import json
import os
import sys
from collections import defaultdict
from datetime import datetime

# Stage starts, from events.jsonl and git. The branch ran no spec pipeline
# (`wfctl spec none`), so the stages are the delivery's own phases.
STAGES = [
    ("evaluation", "2026-12-09T21:19:00Z"),           # worktree created 21:19:40Z
    ("review panel", "2026-12-09T21:33:19Z"),         # security run 1 review-start
    ("final fix and verify", "2026-12-09T23:35:35Z"),  # first prompt after code run 4's relay
    ("handoff and restart", "2026-12-10T00:10:50Z"),  # session-restart decision 'end'
    ("sign-off and PR", "2026-12-10T00:11:30Z"),      # second session starts
    ("follow-ups", "2026-12-10T00:16:00Z"),           # user asks for the inventory and issues
    ("metrics", "2026-12-10T01:18:40Z"),              # user asks for this collection
]


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


BOUNDS = [(n, ts(t)) for n, t in STAGES]
FIELDS = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")


def stage_of(t):
    name = "before start"
    for n, b in BOUNDS:
        if t >= b:
            name = n
    return name


def read(path):
    msgs, repeats, first, last, compactions = {}, 0, None, None, []
    for line in open(path):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        t = r.get("timestamp")
        if t:
            first = t if first is None or t < first else first
            last = t if last is None or t > last else last
        if r.get("type") == "system" and r.get("subtype") == "compact_boundary":
            compactions.append(t)
        if r.get("type") != "assistant" or not t:
            continue
        m = r.get("message") or {}
        if not m.get("usage") or not m.get("id"):
            continue
        if m["id"] in msgs:
            repeats += 1
        msgs[m["id"]] = (t, m.get("model"), m["usage"])
    return msgs, repeats, first, last, compactions


def totals(msgs):
    acc = defaultdict(int)
    for _, _, u in msgs:
        acc["calls"] += 1
        for f in FIELDS:
            acc[f] += u.get(f) or 0
    return dict(acc)


def main(folder, events, out):
    data = {"version": "1042-1", "sessions": [], "stages": {}, "subagents": [], "repeats_skipped": 0}
    by_stage = defaultdict(list)
    for path in sorted(glob.glob(os.path.join(folder, "*.jsonl"))):
        sid = os.path.basename(path)[:-6]
        msgs, rep, first, last, comp = read(path)
        data["repeats_skipped"] += rep
        models = sorted({m for _, m, _ in msgs.values() if m})
        data["sessions"].append({"id": sid, "first": first, "last": last, "models": models,
                                 "compactions": comp, **totals(msgs.values())})
        for v in msgs.values():
            by_stage[stage_of(ts(v[0]))].append(v)
        for meta in sorted(glob.glob(os.path.join(folder, sid, "subagents", "*.meta.json"))):
            md = json.load(open(meta))
            smsgs, rep, sf, sl, _ = read(meta[: -len(".meta.json")] + ".jsonl")
            data["repeats_skipped"] += rep
            data["subagents"].append({
                "session": sid, "description": md.get("description"),
                "model": md.get("pickedEffortModel"), "first": sf, "last": sl,
                "stage": stage_of(ts(sf)) if sf else None, **totals(smsgs.values())})
    data["stages"] = {k: totals(v) for k, v in by_stage.items()}
    data["events"] = [json.loads(l) for l in open(events)
                      if json.loads(l).get("event") in ("review-start", "review-relay", "verify",
                                                         "review-sign-off", "session-restart", "start", "end")]
    for e in data["events"]:
        e.pop("commands", None)
    json.dump(data, open(out, "w"), indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:4])
