"""Token and time extraction for one worktree's Claude Code transcripts.

Version 1065-1. Derived from tok3.py (#1101): usage is counted once per
assistant message ID, keeping the last usage record seen for that ID, since a
streamed message is written as several records that repeat its usage.

Stage attribution: each assistant message is assigned to the wfctl step named
by the latest `start` or `resume` event in the worktree's events.jsonl at or
before the message's timestamp. A subagent is attributed the same way, per
message.

Usage: python3 -I extract.py <transcript-dir> <events.jsonl> <out.json>
"""
import bisect, collections, glob, json, os, sys

K = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")
tdir, events_path, out = sys.argv[1:4]

timeline = []
for line in open(events_path):
    e = json.loads(line)
    if e.get("event") in ("start", "resume") and e.get("step"):
        step = e["step"]
        if e.get("event") == "resume" and e.get("command") == "/plan-walkthrough":
            step = "plan (walkthrough of the other #1065 feature)"
        timeline.append((e["ts"], step))
timeline.sort()
tss = [t for t, _ in timeline]


# After 21:57:07 the pipeline sat at review and then `complete`, so session
# 8f034c64's work is split at the user-prompt timestamps events.jsonl holds.
SEG = [
    ("2026-12-09T21:57:07", "review: sign-off, full verify, pre-open"),
    ("2026-12-09T23:09:51", "open PR"),
    ("2026-12-09T23:16:48", "post-PR: comment check and spec-folder fixes"),
    ("2026-12-10T01:18:00", "measurement (this summary)"),
]


def stage(ts):
    if ts[:19] >= SEG[0][0]:
        return [lab for t, lab in SEG if ts[:19] >= t][-1]
    i = bisect.bisect_right(tss, ts[:19] + "Z") - 1
    return timeline[i][1] if i >= 0 else "before first event"


def read(path):
    per = {}
    stamps = []
    models = collections.Counter()
    dup_records = 0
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
        if key in per:
            dup_records += 1
        per[key] = (e.get("timestamp"), m.get("model"), u)
    for ts, model, u in per.values():
        stamps.append(ts)
        models[model] += 1
    return per, stamps, models, dup_records


rows = []
for main in sorted(glob.glob(os.path.join(tdir, "*.jsonl"))):
    sess = os.path.basename(main)[:-6]
    files = [(main, "coordinator", "main session", None)]
    for meta in sorted(glob.glob(os.path.join(tdir, sess, "subagents", "*.meta.json"))):
        m = json.load(open(meta))
        files.append((meta[:-10] + ".jsonl", "subagent", m.get("description"), m.get("model")))
    for path, role, desc, req_model in files:
        per, stamps, models, dups = read(path)
        by_stage = collections.defaultdict(collections.Counter)
        for ts, model, u in per.values():
            s = stage(ts)
            by_stage[s]["calls"] += 1
            for k in K:
                by_stage[s][k] += u.get(k) or 0
        rows.append(dict(
            session=sess[:8], role=role, desc=desc, requested_model=req_model,
            models=dict(models), calls=len(per), duplicate_records=dups,
            first=min(stamps) if stamps else None, last=max(stamps) if stamps else None,
            by_stage={s: dict(c) for s, c in by_stage.items()},
        ))

json.dump(rows, open(out, "w"), indent=1)
for r in rows:
    tot = collections.Counter()
    for c in r["by_stage"].values():
        tot.update(c)
    print(r["session"], r["role"][:5], (r["desc"] or "")[:34].ljust(34), r["models"], r["calls"], r["duplicate_records"],
          (r["first"] or "")[11:19], (r["last"] or "")[11:19],
          *(tot[k] for k in K))
