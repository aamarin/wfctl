# Research: A branch's measurement counts only the reviews it can prove are its own

The decisions below settle how the plan meets the spec. The last section lists the evidence the future baseline report needs and doesn't have, as the maintainer asked on 2026-12-21.

## R1. Where the round entry is written

- Decision: `record_round` in `wfctl/evidence/_rounds.py` takes the branch's state folder and appends a `review-round` event with `core.append_event`, inside the spec folder lock and after the round file is written. `cli.py` passes `resolve_agent_dir(repo_root, branch)`, which it already resolves for review groups.
- Rationale: the component that creates the round knows whether this save created it, its `recorded_at`, and the file it wrote. The accepted record and `design.md` place ownership there.
- Alternatives considered: writing the event in `cli.py` after `record_round` returns. We didn't choose this because `cli.py` can't tell a new round from a re-record without reading the file again, and a second caller of `record_round` would skip the event.

## R2. What a failed write does

- Decision: `record_round` catches `OSError` from the append, keeps the saved round, and returns `RecordedRound` with `ownership_logged=False`. The CLI prints `⚠ round NNN is saved, but wfctl couldn't log it to this branch, so its ownership will read as unknown` and exits 0.
- Rationale: FR-009 and the accepted record say the round is still saved and the command still succeeds.
- Alternatives considered: failing the command. We didn't choose this because the round is already saved, and a failure would invite a re-record that changes nothing.

## R3. What confirms a round

- Decision: a round in a shared folder is confirmed when the branch's events hold exactly one `review-round` event with `created: true` for that review and round, and its `recorded_at` equals the round file's `recorded_at`. That shows the branch raised the round's findings. Each decision in the round is the branch's only when the entry's digest, as the file now holds it, is one the branch's own saves logged in `decisions`, or reached through a chain of their `rewrote` pairs from one they logged. A decision that fails this counts in `unknown_decisions`.
- Rationale: `recorded_at` is written once when the round is created and kept on every re-record (`_rounds._record`), so it identifies the round across saves. A sibling's round with the same number has a different `recorded_at`. A sibling that records the latest round again, with the shared report unchanged, keeps the `recorded_at` and writes its own decisions, and a later save of the branch's carries those forward. So the file's content builds up from several writers, and only a per-decision record can say whose each one is (security run 008, s3 F1; security run 009, s2 F1; maintainer, chat 2026-12-22).
- Alternatives considered: comparing the file's checksum with the branch's latest save of it, which the branch shipped before security run 009. We didn't choose this because a branch's later save carries a sibling's decision forward and makes the checksum match again, and because two saves in one second sorted by an ID that hashes their content, so "latest" wasn't defined (security run 009, s2 F1 and s1 F1). A chain of custody over whole-file checksums would close the first gap and not the second, since ordering would still decide it.
- Cost: an entry a sibling rewrote to the same bytes the branch wrote reads as the branch's, since the digests can't tell two writers of identical content apart. Rounds recorded before events carried `decisions` have no vouched decisions, so in a shared folder their decisions read unknown, which fails closed.

## R4. Which records carry the evidence

- Decision: `event_records` keeps `review`, `round`, `created`, `recorded_at`, and `checksum` for a `review-round` event, the same way it keeps `review-authorize`'s own fields. `_round_records` adds the file's own `recorded_at` to each round's `finding-table` record, separate from `ts`, which can fall back to the file's modification time.
- Rationale: the summary is built from the records only, so the evidence has to be in them. A round with no `recorded_at` in its file has nothing to match, so it reads `unknown`.
- Alternatives considered: reading the event log in `summarize`. We didn't choose this because the records are what the spec store keeps, and a later rebuild has to reach the same answer without the state folder.

## R5. Where ownership is decided

- Decision: a new `_ownership` step in `_summary.py` replaces `_leave_out_inherited`'s "kept and marked uncertain" branch. It keeps the "left out before the start" rule, then marks each remaining pass and round. `_pass_entries`, `_run_entries`, and `_findings` read the marks. In a shared folder, `_pass_entries` no longer attaches a round to a pass by time. Each round gets its own entry in a new `rounds` list instead, and the `ownership` block is built from the marks. `uncertain` goes back to `mixed` only. `data-model.md` states every rule this step applies.
- Rationale: one place decides ownership, and every count reads it, so the confirmed totals and the per-review marks can't disagree (P4).
- Alternatives considered: filtering unknown reviews out of `by_kind`. We didn't choose this because FR-021 keeps unknown reviews listed with their marks.

## R6. How the cost estimate reads the summary

- Decision: `round_cost` in `_cap_facts.py` reads only entries with `kind` `run`, `ownership.review` `confirmed`, and measured tokens, and takes each group's last such entry by `run`. A last run with unavailable tokens falls back to the run before it, which is what `round_cost` does today. The cost is unknown for schema 1, a missing mark, or a group with no such entry (`data-model.md`, Cost estimate).
- Rationale: FR-017 to FR-019 and the accepted record.
- Alternatives considered: none credible. Matching by group name is the defect.

## R7. Schema and rules

- Decision: `SCHEMA` 1 → 2 and `RULES` forward one, in `_summary.py`'s constants. The records `FORMAT` stays, since the new record fields are additions that an older reader ignores.
- Rationale: `read_summary` has no callers, and the cost estimate is the only reader of review entries.

## R8. No new dependency on #1341 or #1342

- Decision: nothing in the plan reads or waits on either. A shared plan review's verdict and counts read `unknown` with the reason `shared-plan-results`, which is true today and stays true until #1341 ships its own change. Nothing records release or deployment milestones, so #1342 stays an independent evaluation.

## Evidence gaps for the baseline report

The future baseline report evaluates review effectiveness, accuracy, reliability, and efficiency, and keeps review findings, development rework, and escaped production defects apart. This branch keeps the evidence it already has and adds ownership. The gaps below remain, and none is closed here.

| # | Question the report has to answer | What the records hold | Gap |
| --- | --- | --- | --- |
| G1 | Effectiveness: how many distinct real problems did each group catch | Raised, distinct, repeated, and duplicate counts per group and slot; dispositions; evidence kind | A disposition is the agent's decision. Nothing records an independent validation of a finding, so "applied" isn't "validated" (#1340 covers agent judgments). |
| G2 | Accuracy: what share of findings were right | `applied`, `accepted`, `rejected`, and the rest, with evidence kind | Same as G1: no adjudication by someone other than the deciding agent, and no record of who adjudicated. |
| G3 | Reliability: does a group find the same problems on equivalent inputs | Each run's head and base, method bundle, trunk config, requested and observed models; each pass's inputs | Nothing marks two runs as equivalent, and successive rounds review changed code. Repeated runs on frozen inputs are part of the offline replay, not delivery records. |
| G4 | Efficiency: what each validated catch cost | Tokens per run and per pass; seconds per run | A plan or testing pass has no elapsed time (`not-recorded`). Tokens aren't attributed to one finding (`not-attributable`, #1180). A shared plan review's results stay unknown until #1341. |
| G5 | Development rework: why each review-driven change was made | Commits per fixed finding, whether each fix was verified, commits after a run, from-fixes counts, the finding's rule | No reason category on a finding, such as a correction to agreed behavior, a test gap, a clarification, cleanup, or new scope. |
| G6 | Escaped production defects: which failures were first found after shipping | Nothing beyond the PR number | No merged PR, release, or deployment milestone, and no link from a later fix back to the shipped change. The merged PR field goes to the follow-up issue this branch's handoff names. Release and deployment stay out, with no deployment integration (#1342). |
| G7 | Ownership history | Rounds recorded from this branch on are confirmable | Rounds recorded before the round entry existed stay unknown in a shared folder unless the maintainer corrects them. |

G1, G2, and G5 need a decision about who validates and classifies, which belongs to the baseline report's own design. G4's per-finding tokens are #1180's. G6 needs release evidence nobody records today.
