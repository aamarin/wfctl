# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 885c38c01cd71ea8b51686d5a3ee5592d69130b3 | technical strategy |
| plan-review.plan.md | 2eb16d09522dfea88322a10776bafb81e1d8d9c9 | base (plan copy from the earlier review) |
| spec.md | 8fe5362bfd70a1cda9ae219cf84ddaf6e672b69d | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 6c802d4b306d0f1b2ff04187d33396a620cef451 | design-record index |
| research.md | d269331b5e16b2d07d25b7b2de22fac7ee97677e | planning evidence |
| data-model.md | 692c0f31b997e34b6d9239b0ad8a10ce565b222d | planning evidence |
| contracts/agent-accept.md | 1975b449c01877399ffeffcceed95173547d4598 | interface contract |
| quickstart.md | d0dde1838ab321862ef96804359cd9ab24905c5c | verification exercise |
| docs/architecture/agent-accepts-own-records.md | 69be99169dc2882b5078cb7a775af194d617f12f | level-2 record (proposed, binding decision) |
| docs/architecture/prompt-approves-person-commands.md | 916e339ef752da1f74bc393c37d8c021f7291f51 | accepted record the decision cites |
| docs/architecture/a-human-accepts-a-decision.md | 0c66f436a0691370cf4319e08513ed5865be7e97 | proposed record the decision narrows |
| THREAT_MODEL.md | a32b37489999ca6970b757ee39ef0df85b988990 | threat baseline the plan edits (T6, T8) |

## Review scope

- Re-review: the earlier report exists, the plan copy exists, and the copy's identity (2eb16d09…) equals the earlier report's `plan.md` row.
- Plan diff: the Summary names T6 and T8; change 5 now keeps `has_threat_model(body, *, any_case=False)` case-sensitive by default, with the agent's accept passing `any_case=True`; Order of work step 1 says "with `any_case`", step 2 says "the three 'can't tell' cases in change 2", and step 8 names T6 and T8. The review read these with every part that refers to them: changes 1 to 11, Project Structure, the Constitution Check, Order of work steps 0 to 13, Complexity Tracking, the contract's check order, R-004, R-006 and the quickstart.
- Inputs whose identity changed besides `plan.md`: `spec.md` (9f23a674… → 8fe5362b…, FR-010 now names `accepted` or `redrawn` lines) and `docs/architecture/agent-accepts-own-records.md` (c9776947… → 69be9916…, Accepts item 9 and its rationale, and T6 in Consequences). Both were re-read in full and the whole plan reviewed against them. Every other row matches the earlier report.
- `tasks.md` was written after the earlier review and is not a plan-review input. Its "Corrections from the plan review" section was read for context only, to judge whether `plan.md` itself still carries each earlier defect. Its seven corrections override the plan for an implementer who follows the tasks; a finding stays `open` here when `plan.md` or an artifact it relies on still says the wrong thing.
- Design records: design.md's `## Software design decisions` holds prose only, so no level-3 record is listed. The level-2 record was read as the binding decision, with its threat model as the security reference.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification
- Conditional lenses: security and reliability applied, since the feature adds a second path to a person-only decision and loosens a control
- Existing code inspected: `wfctl/_review.py` `review_trunk` (its fallback condition, re-checked for PR-013).
- Reviewers: the four lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 4

No BLOCKER findings identified in this review. Of the six earlier MINOR findings, three are fixed: PR-013 by the record's Accepts item 9, PR-015 by the new change 5, and PR-016 by the Summary, steps 2 and 8, and the record's Consequences. Three stay open in `plan.md` and its artifacts, although `tasks.md` corrections 3, 6 and 7 resolve each for an implementer who follows the tasks: the `check-body` listing still reads the working tree's trunk with `added_only=True`, which the record's new item 9 rationale now contradicts (PR-014); change 9 still rests on a frontmatter key that doesn't exist (PR-018); and change 10 still deletes the scratch record before step 5 (PR-017). One new MINOR finding (PR-019) collects stale text the latest edits left behind.

## Findings

### PR-001 to PR-012

- Status: fixed in the earlier review, and nothing since reopens them. Change 1 still reads the trunk through `review_trunk`; changes 3, 4 and 8 to 11 are unchanged; change 5's rewrite keeps PR-007's fix for the agent's accept (`any_case=True`), which is the reader PR-007 was about.

### PR-013: `review_trunk` falls back to the working tree's trunk when the clone has no default branch to trust

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `agent-accepts-own-records.md §Accepts` item 9: "A clone with no `origin/HEAD`, where wfctl falls back to the trunk the working tree's `wfctl.json` names, edited to an older branch: `git remote set-head origin -d`", with the rationale that the `Log` line limits it and the PR diff shows the trunk record's new `Log` line.
  - `tasks.md` T007's fixture builds "an `origin` with `origin/HEAD` set to `main`", the fixture requirement the earlier report asked change 1 to state.
- Finding: Fixed: the user now decides the fallback by accepting the record. One residue forces no code change: `review_trunk` also falls back when `origin` doesn't fetch every branch (`wfctl/_review.py` line 355, `not _origin_fetches_every_branch(...)`), and item 9 names only the missing `origin/HEAD`. A narrowed `remote.origin.fetch` reaches the same result with the same limit, so item 9 could add it before the user accepts. `plan.md` change 1 still doesn't state the fixture, which `tasks.md` carries.
- Corroborated by: security and reliability

### PR-014: The `check-body` finding still reads the working tree's trunk

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `research.md §R-006`: the finding lists records with `branch_records(..., added_only=True)`, whose base is `merge-base(trunk_branch(repo_root), HEAD)`, the working tree's trunk. No item in `plan.md §Changes from the plan review` overrides it, and change 7 still argues only the git-failure case.
  - `agent-accepts-own-records.md §Accepts` rationale, new since the earlier review: "`wfctl check-body` reports a missing record only when the `Log` line has the agent's wording, so items 2, 3, and 7 depend on the user reading the diff." That sentence counts item 9 among the records `check-body` reports. Under item 9 the agent accepts a trunk record, which `added_only=True` leaves out of the listing, so R-006 as written would not report it.
  - `tasks.md` correction 3 switches the listing to `added_only=False` and cites PR-013 and PR-014.
- Finding: `plan.md` and R-006 still build a listing that misses item 9's record and that an uncommitted `"trunk": "<this branch>"` empties, and the record now states a property that listing doesn't have. `tasks.md` correction 3 fixes this downstream, so an implementer who follows the tasks builds the right thing; one who reads the plan and research does not.
- Why it matters: SC-005 rests on this finding, and the record's limit on item 9 now depends on it. The `Log` line still sits in the PR diff, which keeps this MINOR.
- Suggested response: Add a change item saying the finding lists with `added_only=False`, matching `tasks.md` correction 3, so the plan and the record agree.
- Corroborated by: security and reliability, architecture and boundaries

### PR-015: A case-insensitive heading parts the pass from `reviewing-security`'s grep

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` change 5: `has_threat_model(body, *, any_case=False)` stays case-sensitive by default, so it keeps matching `reviewing-security`'s `git grep -l '^## Threat model'`; the agent's accept passes `any_case=True`. Order of work step 1 follows it.
- Finding: Fixed. `wfctl status` and the security reviewers' grep keep agreeing, and the agent's accept takes the safer reading. `tasks.md` T002 tests both sides.
- Corroborated by: architecture and boundaries

### PR-016: Order of work and the Summary still carry text change 1 and change 4 replaced

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Summary` and Order of work step 8 now name T6 and T8; step 2 names "the three 'can't tell' cases in change 2".
  - `agent-accepts-own-records.md §Consequences` now names T6 as well as T8.
  - `contracts/agent-accept.md` still says `main` is the trunk "as `trunk_branch` returns it", but change 1 overrides the contract under the changes section's rule, and `tasks.md` correction 5 restates it.
- Finding: Fixed for every location cited. Places the edit missed are filed as PR-019.
- Corroborated by: requirements and traceability

### PR-017: The exercise deletes a record a later step uses, and expects a refusal step 0 makes unreachable

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md` change 10, unchanged: "Quickstart steps 2 to 4 use an uncommitted record, `scratch-decision.md` … and delete it after."
  - `quickstart.md §5`, unchanged: `wfctl arch agent-accept scratch-decision` after the review groups. `quickstart.md §4`, unchanged: the threat-model refusal on `agent-accepts-own-records`, which step 0 has the user accept first.
  - `tasks.md` correction 7 keeps `scratch-decision.md` until after the auto-approve-off check and adds a second scratch record for the threat-model refusal.
- Finding: The plan and quickstart still say what the earlier report found. `tasks.md` correction 7 fixes the exercise downstream. The earlier report's other half, an uncommitted agent-accepted record sitting in the working tree while the review groups run, is not addressed by correction 7 either, since keeping the record until step 5 keeps it there through Order of work steps 10 to 12.
- Why it matters: SC-004 is observed only in step 5, and the review groups and `records_on_this_branch` would see a scratch record that never ships.
- Suggested response: Fold correction 7 into change 10, and say whether the review groups run with `scratch-decision.md` present or with it removed and written again for step 5.
- Corroborated by: adversarial implementation and verification

### PR-018: Change 9's grant rests on a frontmatter key `architecture-decisions` doesn't have

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md` change 9, unchanged: "`architecture-decisions` gains `Bash(wfctl arch agent-accept *)` in its `allowed-tools`, if its frontmatter has the key".
  - `tasks.md` correction 6: the skill gets a new `allowed-tools` line, "since it has no such key today".
- Finding: The plan still leaves the condition open; `tasks.md` settles it by adding the key. Whether a new `allowed-tools` key narrows what `architecture-decisions` may run today is unstated in either.
- Why it matters: FR-016's later-step case depends on it under Claude Code's default mode.
- Suggested response: State the decision in change 9, and note whether adding the key restricts the skill's other tool use.
- Corroborated by: requirements and traceability

### PR-019: Stale text the latest edits left behind

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Project Structure`: `THREAT_MODEL.md                  # T8`, where the Summary, change 4 and step 8 now say T6 and T8.
  - `spec.md §FR-015`: "`THREAT_MODEL.md` T8 MUST say a forged grant now also lets the agent accept records", with no T6, while the plan's change 4 cites FR-015 for the T6 edit and the record's Consequences names both.
  - `plan.md` change 6: "This goes past FR-010's wording on purpose", but FR-010 now names `accepted` or `redrawn` lines, so the change no longer goes past it.
- Finding: Three lines describe the state before the latest edits. None changes what gets built, since step 8 and change 4 name T6 and the spec now agrees with change 6.
- Why it matters: A reader tracing FR-015 into the plan sees a requirement narrower than the work, and change 6 claims a deviation that is gone.
- Suggested response: Change the Project Structure comment to T6 and T8, add T6 to FR-015, and drop the "goes past FR-010" sentence from change 6.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | Order of work 3, 5; R-001 | covered |
| FR-002 | R-002; Order of work 4 (MKC 1–4); change 3 | covered |
| FR-003 | R-002; contract §Refusals | covered |
| FR-004 | change 1; Order of work 2, 4 | covered |
| FR-005 | changes 1, 2; Order of work 2, MKC 9 | covered |
| FR-006 | R-004; change 5; MKC 8 | covered |
| FR-007 | R-001; MKC 10 | covered |
| FR-008 | R-001 item 2; change 3 | covered |
| FR-009 | R-005 | covered |
| FR-010 | R-006; changes 6, 7; Order of work 6 | covered; PR-014, PR-019 (change 6 wording) |
| FR-011 | R-007; Order of work 7 | covered |
| FR-012 | Order of work 3 | covered |
| FR-013 | Order of work 4 | covered |
| FR-014 | R-008; Order of work 8 | covered |
| FR-015 | change 4; Order of work 8 (T6 and T8) | covered; PR-019 (spec names T8 only) |
| FR-016 | R-008; change 9 | PR-018 |
| SC-001 | change 9; quickstart §2 | covered by inspection |
| SC-002 | Order of work 4 | covered |
| SC-003 | Order of work 4, 7 | covered |
| SC-004 | change 10; quickstart §5 | PR-017 |
| SC-005 | Order of work 6 | covered; PR-014 |
| Record MKC 1–11 | Order of work 2, 4; changes 1, 2, 5 | covered |
| Record MLT 1–5 | Order of work 4, 7; R-007 | covered |
| Record Accepts 6–9 | change 4; Order of work 0 | decided by the user's accept; item 9's `check-body` claim depends on PR-014 |

## Assumptions challenged

- The record's Accepts item 9 covers every fallback in `review_trunk`. Mostly: a narrowed fetch refspec also falls back, with the same limit (PR-013 residue).
- The `check-body` listing reports item 9's record, as the record's Accepts rationale now implies. False under R-006's `added_only=True`; true under `tasks.md` correction 3 (PR-014).
- Keeping `has_threat_model` case-sensitive by default breaks nothing: it is today's behavior, and the agent's accept opts into the wider match.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- Change 5 keeps the reviewers' grep and `wfctl status` in step while giving the agent's accept the stricter reading, with a keyword the call site states.
- The record now names the `origin/HEAD` fallback for the user to decide, rather than leaving it to the implementer.
- The earlier strengths hold: one accept body for three commands, the trunk read through the reader reviews already trust, a three-answer trunk check, one `Log` constant for writer and reader, and no guard or `ask` rule change.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
