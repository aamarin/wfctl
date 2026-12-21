# A branch's measurement counts only the reviews it can prove are its own

Contexts: evidence-and-derivation

## Problem Statement

A branch's measurement reports the reviews, findings, and tokens it can prove are its own, and keeps the rest visible as unknown. When an epic's children share one spec folder, each child's summary separates what is confirmed from what might be, and no reader of the summary can mistake unknown ownership for confirmed, or an unknown token figure for 0.

## Who it's for

The maintainer, who compares deliveries to judge whether the engineering method is improving, and who reads a shared folder's numbers as evidence. The readers of `measurement.json` come second: the cost estimate wfctl prints at the review round limit today, and the baseline report #1038 plans later.

## Recommended Direction

Previously, every branch read every review in its spec folder as its own. An epic's children share the epic's folder, so a child counted the plan and testing reviews the epic and its earlier siblings ran. The fix committed at the start of this branch leaves out reviews recorded before the child's first record. It still counts a later review that nothing ties to the child, and marks the whole summary uncertain.

Currently, that uncertain mark is the only signal, and a reader that skips it overstates the child's reviews. The maintainer decided on 2026-12-21 that a review in a shared folder counts toward confirmed totals only with evidence in the branch's own records, and that the summary reports confirmed figures and the possible range separately. The amended `measurement-evidence-kept-with-specs` record states the contract, and the maintainer accepted it.

This change does three things:

1. It marks each fact about each review as confirmed or unknown, on that fact's own evidence.
2. It makes wfctl write an ownership entry to the branch's event log when it records a review round, so new rounds carry their own evidence.
3. It makes every reader of the summary, starting with the round-limit cost estimate, use only confirmed figures and tell review types apart by a field rather than a group name.

## Behavior

### Which facts are confirmed

A branch with its own spec folder confirms every fact about its reviews, and its figures don't change.

In a shared spec folder, wfctl confirms each fact on its own evidence:

1. A review group run, such as `security` or `code`, lives in the branch's own state folder, so it is confirmed.
2. A testing review is built only from writes in the branch's own logs, so it is confirmed.
3. A plan review is confirmed as having happened when the branch's own reviewer wrote to `plan-review.md`. Its tokens are confirmed when the branch's logs hold them. Its verdict and finding counts are unknown, because every branch writes its results into the one shared `plan-review.md` and nothing records which section a branch wrote. #1341 tracks recording that link.
4. A plan or testing round is confirmed only when the branch's event log holds the entry wfctl wrote when it created that round, and the entry matches the round file. Its findings then count, each one once.
5. Every other review or round has unknown ownership. Timing never confirms anything.

For example, a child branch's shared folder holds 5 plan reviews and 4 rounds recorded after the child started. The child's own reviewer wrote 2 of the plan reviews, and the child's event log has entries for 2 of the rounds. The summary confirms 2 plan reviews with their tokens and 2 rounds with their 30 findings. It reports the other 3 reviews and 2 rounds as unknown, and gives the possible range: 2 - 5 reviews and 30 - 41 findings.

### What the summary says

Each review in `measurement.json` carries three new marks:

1. `kind`, either `run` for a review group run or `pass` for a plan or testing review.
2. `ownership`, with one value for whether the review happened and one for its results, each `confirmed` or `unknown`, and a reason code for each unknown.
3. Its existing `tokens` figure, whose availability stays separate from ownership. A confirmed review can still have unknown tokens, for example when its reviewer's log was deleted. A review of unknown ownership reports its tokens as unavailable, with the reason `unknown-ownership`, never as 0.

Each round's dispositions carry the same `ownership` mark.

The summary also gains an ownership block holding the confirmed totals, the count of unknown reviews and rounds, and the possible range for reviews, rounds, and findings. It always has the block, including a branch with its own folder, so a reader never has to guess what a missing block means. The block marks the confirmed token total as incomplete when any confirmed review's tokens are unknown.

The schema number in `measurement.json` goes from 1 to 2, and the classification rules version moves forward with it.

### What the report says

`measurement.md` adds lines only when ownership is uncertain:

1. Some confirmed: "Unknown ownership: 3 review passes and 2 rounds in the shared spec folder have no evidence tying them to this branch, and the confirmed figures leave them out. Counting them, reviews would be 5 instead of 2, and findings 41 instead of 30. Their token use is unknown." The review table marks each such review "plan 3 (unknown ownership)".
2. None confirmed: "Unknown ownership: none of the 5 review passes and 4 rounds in the shared spec folder can be tied to this branch, so the records can't establish its review total. It is between 0 and 5 reviews, and findings are between 30 and 41. Their token use is unknown." The findings range is left out when the unknown reviews don't widen it, and one unknown pass with no round reads "That pass's token use".
3. A confirmed plan review with unknown results reads "plan 2 (results unknown)" in the table, with its tokens shown.

The compact line reads "reviews 2 confirmed, 3 unknown (plan 5)". The existing "Left out" line for reviews recorded before the branch's first record stays. The existing `UNCERTAIN` line goes back to meaning only that a record may be another branch's, since unknown ownership now has its own line.

### What recording a round writes

When `wfctl review findings --report plan-review` or `--report testing-review` saves a round, the component that records the round also appends a `review-round` event to the branch's event log. The event names the review, the round number, whether this save created the round, the round's `recorded_at`, and a checksum of the file it wrote.

If the event can't be written, the round is still saved and the command still succeeds. wfctl prints a warning saying the round's ownership will read as unknown. A round confirms only when this branch has exactly one creating event for it whose `recorded_at` matches the file. A second creating event, a mismatched time, or an entry that can't be read leaves the round unknown.

### What the readers do

The round-limit cost estimate picks each group's last review with `kind` set to `run`, confirmed ownership, and measured tokens. It no longer matches plan or testing reviews by group name, so a custom review group named `plan` or `testing` gets its own cost. A summary written before these marks existed has no `kind` or `ownership`. The estimate treats it as unmarked and reports the cost as unknown until the next `wfctl measure` rebuilds it, which it does from the stored records.

## Boundaries and Ownership

The amended `measurement-evidence-kept-with-specs` record governs this change. wfctl decides which reviews in a shared spec folder belong to the branch, and confirms one only from evidence in the branch's own records. The maintainer decides when the evidence supports correcting an older ownership mark.

The component that records a round establishes its ownership at that moment, rather than leaving the measurement to work it out later. That is why the event is written by the round recorder in `wfctl/evidence/_rounds.py`, and not by the command wiring in `cli.py` or by the measurement code.

This branch changes the measurement code in `wfctl/evidence/_measure/`, the round recorder's save, and the cost estimate in `wfctl/evidence/_cap_facts.py`. It reads `_scope.py` and the finding record fields in `_findings.py` and changes neither, since a sibling branch owns both.

## Software design decisions

No structural choice here weighed alternatives beyond the ones the amended record already carries: transcripts against an event for round ownership, and timing against evidence for every fact. The new fields extend the existing summary shape, so this change records no separate software design decision.

## Key Assumptions to Validate

1. Recording a round always runs in a session on the branch, so the branch's state folder is where its event log lives. Verified by reading `cli.py`, which resolves the branch before it records the round.
2. A testing review's evidence comes only from the branch's own writes. Verified by reading `_sources.pass_records`.
3. Historical rounds can't be placed from transcripts. Verified on 2026-12-21 against the transcripts on the maintainer's machine. Most outputs of the recording command came through background jobs, carried no timestamps, or were copies. In the one shared epic folder, every round was recorded from inside a script, and the logged times came after the rounds were created. The record's Considered section carries the same reasoning with a synthetic example.
4. No reader depends on schema 1. `read_summary` has no callers, and the cost estimate is the only reader of review entries.

## MVP Scope

1. The `kind` and `ownership` marks on each review and round, the ownership block, and the schema and rules bump.
2. The `review-round` event, written when a round is saved, with a warning when it can't be written.
3. The report lines and the compact line above.
4. The cost estimate reading `kind`, ownership, and token availability, and reporting unknown for an unmarked summary.
5. Tests for each guarantee, listed in `test-plan.md`, including overlapping sibling activity in a shared folder.

## Not Doing (and Why)

1. Recording which section of `plan-review.md` a branch wrote. #1341 tracks it, and until it ships a shared plan review's verdict and counts stay unknown.
2. Working out older rounds' owners from transcripts, for the reasons in Key Assumptions item 3.
3. Rewriting stored measurements. `wfctl measure` rebuilds a summary from its records when it next runs.
4. The baseline report, the merged PR, the install source, and the bundle hash. They stay in #1038's later work or a follow-up issue.

## Open Questions

None. The maintainer settled ownership, tokens, the round event, and plan reviews in shared folders on 2026-12-21.
