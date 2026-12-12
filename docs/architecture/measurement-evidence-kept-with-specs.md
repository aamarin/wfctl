---
status: proposed
diagram: data-flow
governs: evidence-and-derivation, consumer-repo, agent-host
---

# wfctl records delivery measurements beside the specs

## Decision

wfctl derives the facts about a delivery from agent transcripts and its own engineering records, and writes them into the branch's spec folder. The measurement records are kept apart from the measurement summary, earlier versions come from the spec store's Git history, and wfctl never judges quality.

## Boundary

![wfctl records measurement facts beside the specs, and never judges quality.](drawings/measurement-evidence-kept-with-specs-data-flow.svg)

A dotted arrow is a file read later. A solid arrow is a write.

## Context

The maintainer wants to know whether changes to the engineering method improve outcomes. Answering that takes two kinds of evidence: agent usage, such as tokens and waiting time, and engineering activity, such as review runs and verification results. The transcripts that hold usage stay on one machine and can be deleted, so usage has to be recorded while they exist.

## Direct baseline

Keep `1062-measure.py` under the scans folder and run it by hand. It already counts usage and writes a Markdown summary, but it has no tests, keeps no records unless asked, reads no review records, and depends on wfctl's own layout.

## Owns truth

wfctl owns "what happened in this delivery, and how do we know?". The evaluating agent cannot compute it: the transcripts are local and can be deleted, and a count made by a model call spends tokens and isn't reproducible. The maintainer owns "is the method improving?", which wfctl cannot compute, since that takes judgment about defects and outcomes that no record holds.

## Considered

- New timestamped snapshot files for each extraction. Not chosen, because the spec store's Git history already keeps earlier versions, and a second copy duplicates data.
- One file holding the summary and every record. Not chosen, because the evaluating agent would load thousands of records to read a few totals.
- Records in the state directory only. Not chosen, because it reaches Git only when the state directory is its own repository, so reproduction would depend on one machine.
- A database or a telemetry service. Not chosen, because it needs something running or a new store, and the spec store already works offline.

## Consequences

A repository whose spec folder isn't in its own Git repository keeps only the latest measurement, and the summary says so. A public repository's spec store is public, so a private repository's measurements stay in that repository's own store.

## Log

- 2026-12-12  proposed    — #1143: the maintainer asked for the storage and measurement contract before implementation
