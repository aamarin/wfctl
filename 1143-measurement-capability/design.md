# Delivery measurement as a tested wfctl command

Contexts: evidence-and-derivation, consumer-repo, agent-host

## Problem Statement

A maintainer comparing delivery methods reads, for any measured branch, what it cost and how each review iteration ran, from files that outlast the agent's logs. The report answers why each verification ran, what it accomplished, and what it cost.

## Recommended Direction

Promote `docs/architecture/scans/1062-measure.py` into `wfctl measure [branch]`, with readers that turn each source into records and one summary computed from the records. The full contract is in `measurement-contract.md`, approved on 2026-12-12 with five conditions that it reflects.

## Boundaries and Ownership

wfctl records facts and never judges quality. The maintainer and #1088's retrospective judge whether a method improved outcomes, or whether an iteration was needed.

| Fact | Owner |
| --- | --- |
| Cost, time, models, and review iterations | #1143 |
| Finding identity, duplicates, disposition, and correction | #1159 |
| Text of each reviewed version | #1122 and #1121 |
| Where a defect started and whether a review added confidence | #1088 |
| Which pilot note fields are kept | #1062 |

## Software design decisions

- docs/architecture/design/1143-summary-derives-from-records.md — the summary is computed from a records file that only grows

## Key Assumptions to Validate

- Reviewer calls can be linked to their review slot from the launch description often enough to compare reviewers.
- The requested model for a subagent is in its launch record. Seen on this machine's Claude Code logs, and not for any other agent.

## MVP Scope

The `wfctl measure` command with the Claude Code reader, collection at review check, session end, and pre-open, `--recover`, and the three files.

## Not Doing (and Why)

- Publishing from a collection, which the maintainer ruled out.
- Finding identities, which are #1159.
- Any verdict on a method or an iteration.
- New recording for secondary facts, such as who started a review. They're kept when a source already has them.

## Open Questions

- None. The maintainer decided on 2026-12-12 that each review run saves why it was started and the method versions, and not who asked.
