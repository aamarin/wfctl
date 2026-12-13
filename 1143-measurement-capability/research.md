# Research: Delivery measurement

## R1: Where the code goes

- **Decision**: a package `wfctl/evidence/_measure/`, in Evidence and derivation. `evidence/__init__.py` exports `collect`, `collect_if_enrolled`, and `render` lazily, and `cli.py` calls them.
- **Rationale**: the facts come from review runs and the event log, which that context owns, so no new import arrow or baseline line is needed.
- **Rejected**: a new context, which needs a map arrow and owns no new language. One flat module, since the script is already 788 lines.

## R2: One reader per agent

- **Decision**: a table keyed by agent name. Claude Code has a reader, and every other agent in the install's list has an entry saying nobody has measured it. A test fails when an agent is missing (`agent-facts-stay-per-context`).
- **Rationale**: another agent changes one reader and nothing downstream.

## R3: Linking a reviewer's usage to its slot

- **Decision**: link by the report the subagent writes, `reviews/<group>/runs/<NNN>/<id>.md`, found in its tool calls. Keep only group, run, and slot.
- **Verified**: on the maintainer's machine, 506 of 513 non-plan review subagents have such a path in a tool call (checked 2026-12-12 by a text match on the logs, not yet by a reader).
- **Rationale**: no skill change, and no dependence on how a launch was described.
- **Rejected**: parsing the launch description, which has no fixed form.
- **Gap**: a relayed report writes no file, so its slot reads `unavailable`.

## R4: Requested model

- **Decision**: read `model` and `modelNotNamed` from each subagent's `.meta.json`.
- **Verified**: 612 such files on this machine all carry `toolUseId` and `description`; 533 carry `model` and 172 `modelNotNamed`.

## R5: When the label was on

- **Decision**: a new optional tracker verb, `label-events`, which prints one `labeled` or `unlabeled` line with its time for one label. The GitHub backend implements it with the timeline query the script uses. A backend without it gets a warning and no automatic collection, and `--recover` still works.
- **Rationale**: an interval starts when the label was added, which the `labels` verb can't say.
- **Rejected**: starting the interval at the first collection that sees the label, which would silently drop the work before it.

## R6: Where the files go

- **Decision**: the branch's spec folder. When a branch is claimed by an epic's folder, they go in `measurements/<branch>/` under it, so two sub-issues don't overwrite each other.

## R7: #1155's context split

- **Decision**: usage split by where context came from reads as `unavailable` with reason `not-attributable`. Session start and end, restart count, and outcome are measured from events.
- **Rationale**: no log gives tokens per tool result, and the maintainer ranked this secondary.

## R8: Speed and size

- **Decision**: no limit is set. Each collection reads the branch's whole log folder, as the script does.
- **Revisit when**: a collection is slow enough to notice at `wfctl end`, or the records file gets too large to commit.

## R9: Attributing a call to a branch

- **Decision**: filter by the `gitBranch` key on each Claude Code log line.
- **Verified**: the key is on the lines in this worktree's own logs (plan review, 2026-12-12). Its presence on older versions' logs isn't checked.
- **Rationale**: a log folder belongs to a directory, and a directory can hold several branches' sessions over time.
- **Rejected**: taking every call in the folder, as the script does. It counts other work on a checkout that switches branches, and records are never dropped.

## R10: Recording plan and testing review passes

- **Decision**: a `review-pass` record built from the scan sections and the reviewers' report writes. No new field is written by the review itself beyond the reason and from-fixes lines.
- **Rationale**: the measurement is built from records wfctl already keeps (FR-017), and an agent stating its own method values would add work and a weaker source.
- **Rejected**: run folders for plan reviews, which would be a second record of a review.
- **Not verified**: the link by report write has only been checked on run reports (R3), not on these two files. Finding a reviewer that wrote no report by the skill file it read isn't checked either, and a reviewer given the method in its prompt alone would be missed.


| Question | Evidence |
| --- | --- |
| Are reviews converging? | Findings by severity per report and per run. New, repeated, and resolved come from #1159 |
| Are corrections making things worse? | The count of findings earlier fixes caused |
| Why another run? | What made it due, and the stated reason |
| Did verification reach confidence? | Verify results, verdicts, sign-offs, PR opened |
| What did it cost? | Tokens and time by run, role, stage, and model |
| Defects prevented or escaped | Not answered here. #871 and #1088 judge these |
