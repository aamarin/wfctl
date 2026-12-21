# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 47b2b94afbbe0b17fa1d118aab26f8af915bb614 | technical strategy |
| spec.md | ddce62684025145182d8cc8a94b2323969006caf | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | f9801261eed441abd389c4e517a91ad2bc8461db | design-record index |
| docs/architecture/measurement-evidence-kept-with-specs.md | 8a348633aeb9eca73ea520cfd3fbca0ee3d377b5 | accepted record |
| research.md | cae7c213c1fe6c93e3854d2b525a9bd62cc3fd94 | planning evidence |
| data-model.md | a49eeebba7a23d2faabfe991cf5a7fdcaac47a0a | planning evidence |
| contracts/cli-and-report.md | e01592b9e197f8694e8bc2db2e78e80ac136ec2f | planning evidence |
| quickstart.md | 15bf9dcc38ec5351ec81fe75557e6891378c27f7 | planning evidence |
| agreed-scope.md | 7ac37aa7781d53c3c1e5ed5b3287496d01ebceab | agreed scope |
| test-plan.md (planned part) | c853285c27b1dcc20fe0da66b2c1bc2289bbad19 | test plan |
| testing-review.md | aaa74c2b2d46d025d3d2948df0a192f1e31bb513 | testing review |
| plan-review.plan.md | 735b7ec92e5e78d85ec0b8b7abc6c2f7cc0dbc58 | base of this re-review |

## Review scope

- Re-review: the earlier report exists, and the plan copy's identity equals its `plan.md` row (735b7ec9…).
- Changed in `plan.md` since the earlier report: the Constitution Check's complexity gate and post-design re-check now name the `rounds` list; the Project Structure lines for `_summary.py` and `_render.py` name the `rounds` list and the rounds table; "Rules settled by the first plan review" is replaced by "Where the review rules are stated", which points each rule at `data-model.md`, `research.md` R5 and R6, and the contract; and a new `## Reassessment` section holds a delivery note and subsections for PR-032 and PR-033. The review read these together with the parts that refer to them: § Summary, § Evidence for the future baseline report, § Risks, spec FR-005, FR-006, FR-011, FR-012, FR-014, FR-017 - FR-019, and FR-021.
- Other inputs: `research.md`, `data-model.md`, `contracts/cli-and-report.md`, and `test-plan.md (planned part)` changed since the earlier report. Each was re-read in full and the whole of `plan.md` reviewed against it. Every other row matches its file. The `testing-review.md` row changes on every review and isn't a finding.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity.
- Conditional lenses: reliability applied as in the earlier reviews, and the moved rules change no write path. Security applied narrowly and found nothing new: the rules moved between files without changing what is recorded, and no gate reads the ownership figures.
- Constitution: `.specify/memory/constitution.md` is absent, and the review went on without it.
- Agreed criteria: `wfctl scope check` prints `✓ scope: issue #1038 matches the agreed scope` and `ℹ acceptance-coverage: the agreed scope lists no acceptance criteria, so there is nothing to cover`. There is no `✗` or `⚠` line to report.
- Testing review: `testing-review.md` round 005 reports TR-025 - TR-029 fixed, so PR-032 - PR-036 are marked fixed. TR-015 - TR-019 stay open as PR-010 - PR-014, and the new TR-030 is carried as PR-038 at its MINOR priority.
- Repeats families: {PR-005, PR-024, PR-032} and {PR-006, PR-025, PR-033} each now hold three fixed findings. `plan.md` § Reassessment has a subsection for each, headed `### PR-032` and `### PR-033` rather than by the family's first ID, each with a `- Round:` line, the five answers, and the choice `continue`. `wfctl/evidence/_plan_corrections.py` (`_reassessments`, `_family`) reads a baseline under any family member's heading, so the counter finds both. {PR-027, PR-034} and {PR-009, PR-035} each hold two fixed findings.
- Maintainer answers: E1, Q1, A, and B under the test plan's Open clarifications are recorded with who gave them and where. The plan reserves no other decision for the maintainer, and the sign-off of 2026-12-21T15:44Z in `scans/plan-review.md` covers plan.md 47b2b94a.
- Existing code inspected, to check claims the moved rules make: `wfctl/evidence/_measure/_render.py` (no security line is rendered, as `data-model.md` § Existing figures item 3 now says), `wfctl/evidence/_measure/_summary.py` (`inside("event")` still filters events to the enrollment intervals, PR-019), `docs/reference.md` ("An incomplete run writes no review state and no note", which `data-model.md` § Review entry item 6 cites), and `wfctl/evidence/_plan_corrections.py` (how the Reassessment headings are read).
- Reviewers: the lenses above, run in sequence by one agent.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 12

No BLOCKER findings identified in this review. Seven earlier findings are fixed: PR-031, since `data-model.md` now states each counting rule and the contract names the "Review rounds" table; PR-032 - PR-036, with their testing review findings; and PR-037, since the complexity gate and structure lines name the `rounds` list. The twelve open findings are all MINOR. Six are carried from the testing review (PR-010 - PR-014 and the new PR-038). Five are earlier plan findings the cleanup didn't touch (PR-019 - PR-023). One is new: the findings range has no stated unknown count (PR-039).

## Findings

### PR-001: TR-002, a shared reviewer agent's later passes and report line aren't shown

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-002, fixed
  - `test-plan.md` § Obligations O5, § Cases C5
- Finding: O5 and C5 covered the shared agent's tokens only.
- Why it matters: a change that counted the shared agent's calls on every pass passed C5.
- Suggested response: fixed. O5 credits tokens and calls once, and C5 asserts the rendered line.
- Corroborated by: testing review

### PR-002: TR-003, an own-folder round dated before the first record isn't shown

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-003, fixed
  - `test-plan.md` § Cases C3
- Finding: C3 didn't date its round before the branch's first event.
- Why it matters: a change that dropped early rounds in an own folder passed C3 and C4.
- Suggested response: fixed. C3 dates the section and the round before the first event.
- Corroborated by: testing review

### PR-003: TR-008, a sibling's round with a fix on the branch's commits isn't shown

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-008, fixed
  - `test-plan.md` § Cases C13 second parameter
- Finding: no case gave a sibling's round a fix citing a commit on the branch.
- Why it matters: confirming a round from a fix commit passed C13.
- Suggested response: fixed. C13's second parameter asserts the round still reads `unknown`.
- Corroborated by: testing review

### PR-004: TR-009, no case asserts the reason code on an unknown mark

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-009, fixed
  - `test-plan.md` § Cases C10, C12
- Finding: the cases asserted `unknown` without a reason.
- Why it matters: one generic reason passed every case.
- Suggested response: fixed. C10 and C12 name each reason code.
- Corroborated by: testing review

### PR-005: TR-010, the ownership block's rounds figures aren't asserted

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-010, fixed
  - `test-plan.md` § Cases C18
- Finding: C18 didn't assert the unknown counts or the rounds range.
- Why it matters: a block missing `unknown.rounds` or `range.rounds` passed.
- Suggested response: fixed. C18 asserts 3 unknown reviews, 2 unknown rounds, and the rounds range 2 - 4.
- Corroborated by: testing review

### PR-006: TR-011, an unknown round's fix commits staying out of rework isn't shown

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-011, fixed
  - `test-plan.md` § Obligations O29, § Cases C25
- Finding: C25 gave the unknown round no fix commits.
- Why it matters: counting an unknown round's fix commits overstated rework and passed.
- Suggested response: fixed. C25 gives the unknown round a fixed finding with two fix commits and asserts `findings.effort` lists none of them.
- Corroborated by: testing review

### PR-007: TR-012, no case saves a round through the CLI and then confirms it

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-012, fixed
  - `test-plan.md` § Obligations O34, § Cases C30
- Finding: nothing joined the event writer to the reader.
- Why it matters: a writer and reader that disagreed on `recorded_at` passed every case.
- Suggested response: fixed. C30 saves a round through the CLI, records it again, and asserts it reads `confirmed`.
- Corroborated by: testing review

### PR-008: TR-013, no case covers a round or an event with no `recorded_at`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-013, fixed
  - `test-plan.md` § Cases C12
- Finding: C12 had no parameter for a missing `recorded_at`.
- Why it matters: a reader that compared two missing values as equal confirmed a round.
- Suggested response: fixed. C12 adds both parameters with `round-event-mismatch`.
- Corroborated by: testing review

### PR-009: TR-014, no own-folder report and no unknown row's token cell are rendered

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-014, fixed
  - `test-plan.md` § Cases C19
- Finding: C19 rendered no own-folder summary and didn't assert an unknown row's token cell.
- Why it matters: a report printing 0 tokens on an unknown row passed.
- Suggested response: fixed. C19 renders the C8 summary and asserts the token cell reads unavailable.
- Corroborated by: testing review

### PR-010: TR-015, C15 doesn't assert the event holds no extra field

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-015
  - `data-model.md` § `review-round` event ("No other field is written")
  - `test-plan.md` § Cases C15
- Finding: C15 asserts the fields the event holds, not that it holds no others.
- Why it matters: the branch's event log could gain a path or a summary unnoticed.
- Suggested response: assert the event's keys equal the data model's list.
- Corroborated by: testing review

### PR-011: TR-016, O1 and O2 cite a source missing from `Inputs` that this branch rewrites

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-016
  - `test-plan.md` § Obligations O1, O2, § Inputs
- Finding: O1 and O2 cite `docs/reference.md` "Measuring a delivery", which has no `Inputs` row and changes on this branch.
- Why it matters: a later reader can't tell whether O1 and O2 still match their source.
- Suggested response: cite spec.md FR-013 and design.md, or add the row.
- Corroborated by: testing review

### PR-012: TR-017, C6 points at a withdrawn obligation and its evidence row holds private details

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-017
  - `test-plan.md` § Cases C6, § Completion criteria item 3, § Implementation case evidence row C6
- Finding: C6 still shows O8, which is withdrawn. The C6 evidence row below the planned part names a private project's data, which the plan's third completion criterion forbids in any public file.
- Why it matters: the spec folder is stored to a public branch, and the maintainer asked on 2026-12-21 that private project details be removed before it is stored.
- Suggested response: withdraw C6, and replace the C6 evidence row with a line saying the walkthrough was withdrawn, before `wfctl store specs` runs.
- Corroborated by: testing review

### PR-013: TR-018, completion criteria leave out verify, the measure run, and the docs update

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-018
  - `test-plan.md` § Completion criteria, § Failure families P11
  - `spec.md` § Validation Strategy
- Finding: the criteria don't name the `wfctl verify` commands, the `uv run wfctl measure` run on this branch, or the `docs/reference.md` update P11 relies on.
- Why it matters: a reader checking done can't tell those three are part of it.
- Suggested response: add the three as criteria.
- Corroborated by: testing review

### PR-014: TR-019, C2 and C7 keep test names that state the replaced behavior

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-019
  - `test-plan.md` § Cases C2, C7
- Finding: both test names say a review is "kept and marked uncertain", which O20 and O21 replace.
- Why it matters: after the change, each name says the opposite of what its test asserts.
- Suggested response: say in C2 and C7 that each test is renamed.
- Corroborated by: testing review

### PR-015: The plan doesn't say which existing summary figures read only confirmed records

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md` § Existing figures that count only confirmed records, items 1 - 4
- Finding: the earlier plan didn't say whether `findings.groups`, `findings.effort`, and `findings.security` became confirmed-only.
- Why it matters: an unknown round's fix commits could still count as this branch's rework.
- Suggested response: fixed. The rule now lives in `data-model.md`, which also says `measurement.md` prints no security line, checked against `_render.py`.
- Corroborated by: requirements and traceability

### PR-016: A confirmed plan review still takes fields from a section and neighbouring passes that timing paired with it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `data-model.md` § Review entry items 2 - 4
- Finding: the earlier plan marked only the verdict and finding counts unknown.
- Why it matters: a sibling's `from_fixes` could reach the branch's rework.
- Suggested response: fixed. Every section-derived and neighbour-derived field reads unavailable with `shared-plan-results`, and `method` and `inputs` are left out.
- Corroborated by: adversarial implementation

### PR-017: The cost estimate's rule for a group whose last confirmed run has no measured tokens differs between sources

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md` § Cost estimate
  - `research.md` R6
  - `contracts/cli-and-report.md` § Cost estimate at the round cap item 1
- Finding: research.md R6 and O24 read the rule differently from FR-018, design.md, and the contract.
- Why it matters: the two rules printed different costs for one summary.
- Suggested response: fixed. R6 now states the fallback to the run before, as the data model and the contract do.
- Corroborated by: requirements and traceability

### PR-018: The ownership block doesn't define what counts as a review or a round

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § Ownership block items 1 - 7, § Review entry item 6
- Finding: the earlier plan didn't say whether `reviews` counts review group runs and unfinished passes, or what `rounds` counts.
- Why it matters: the same branch could report "reviews 4" or "reviews 2".
- Suggested response: fixed. PR-039 covers the findings range, which the block still leaves partly unstated.
- Corroborated by: adversarial implementation

### PR-019: The plan doesn't say whether ownership reads every round event or only those inside the measured intervals

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md` R3, R5
  - `data-model.md` § Round entry ("the branch's events hold exactly one creating `review-round` event")
  - `wfctl/evidence/_measure/_summary.py` `summarize`: `events = inside("event")` keeps only events inside the enrollment intervals, while `_leave_out_inherited` and attribution read every event
- Finding: a `review-round` event written while the branch wasn't enrolled falls outside `inside("event")`. Neither the moved rules nor the rewritten R5 say which list the ownership step reads.
- Why it matters: if the step reads the filtered list, a branch's own round recorded outside an interval reads `unknown` with no reason code that says why.
- Suggested response: say in `data-model.md` § Round entry that the ownership step reads every event record, as the leave-out rule does.
- Corroborated by: adversarial implementation

### PR-020: The contract prints a plain "unknown" for an older summary, while FR-019 asks readers to say it's unmarked

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md` FR-019 ("Readers MUST treat it as unmarked, say so")
  - `docs/architecture/measurement-evidence-kept-with-specs.md` § Consequences
  - `contracts/cli-and-report.md` § Cost estimate at the round cap item 2
- Finding: the contract gives no line saying the summary predates the marks, or that `wfctl measure` rebuilds it.
- Why it matters: the maintainer sees an unknown cost at the round cap with no hint that one `wfctl measure` would give a figure.
- Suggested response: give the contract a schema 1 line, such as "Cost of another round: unknown, since the measurement predates ownership marks; run `wfctl measure` to rebuild it."
- Corroborated by: requirements and traceability

### PR-021: The evidence gaps table leaves out human effort, input and cache tokens, and plan review effectiveness in shared folders

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - maintainer, chat 2026-12-21 (flag every evidence gap that would stop the baseline report answering effectiveness, efficiency, reliability, and accuracy)
  - `agreed-scope.md` § Measurement definitions, § Acceptance-driven delivery evaluation, § Separate review performance from released bugs
  - `research.md` § Evidence gaps for the baseline report, G1 - G7, unchanged in substance by the rewrite
  - `data-model.md` § Review entry item 3 (`method` and `inputs` left out of a plan pass with unknown results)
- Finding: G1 - G7 still don't cover five questions the baseline report has to answer: human effort and interventions per round; input and cache tokens per review, since each entry holds output tokens only; plan review effectiveness and accuracy in an epic child, which G4 lists under efficiency only; correction-induced defects; and reliability inputs for an epic child's plan passes, which the summary leaves out while the records keep them.
- Why it matters: the maintainer asked for every such gap to be flagged now, so the baseline report's design starts from a complete list.
- Suggested response: add a row for each of the five to the research.md table, or extend G3 and G4, without closing any of them on this branch.
- Corroborated by: requirements and traceability

### PR-022: The test plan still lists E1 as held with the superseded outcome

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `test-plan.md` § Escalations E1 ("Held: the plan keeps such a review counted and marks the summary `uncertain`")
  - `test-plan.md` § Obligations O3, O9 (withdrawn, citing "E1 answered"), O20; § Open clarifications, `E1 answered`
  - `spec.md` FR-013
- Finding: the Escalations section still describes the held behavior that the answered E1, O20, and FR-013 replace.
- Why it matters: an implementer reading the planned part top to bottom meets two opposite rules for the same review.
- Suggested response: mark E1 answered in the Escalations section, pointing at the `E1 answered` line.
- Corroborated by: requirements and traceability

### PR-023: The quickstart runs C18 from a test file the plan doesn't place it in

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `quickstart.md` step 3 (`tests/test_measure_collect.py -k shared` for C13 and C18)
  - `plan.md` § Project Structure (`test_measure_summary.py` holds ownership marks, ranges, tokens, and the block)
- Finding: C18 is a summary-level case, which the plan places in `test_measure_summary.py`, and its name needn't contain "shared".
- Why it matters: the quickstart's command can select C13 and miss C18 without saying so.
- Suggested response: name both test files in step 3, or give the cases' node IDs once `/speckit.tasks` places them.
- Corroborated by: single reviewer

### PR-024: TR-020, no case puts a review group run or an unfinished pass in the ownership block's counts

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-020, fixed
  - `test-plan.md` § Cases C18 third parameter
- Finding: C18's summaries held plan and testing passes only.
- Why it matters: an implementation that left runs out of `reviews` passed C18 and C19.
- Suggested response: fixed. C18's third parameter adds `code` runs and asserts the counts and the compact line.
- Corroborated by: testing review
- Repeats: PR-005 (ownership block counts not asserted)

### PR-025: TR-021, no case keeps an unknown round's security findings out of `findings.security`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-021, fixed
  - `test-plan.md` § Obligations O29, § Cases C25
- Finding: O29 and C25 covered `findings.groups` and `findings.effort` only.
- Why it matters: a summary that counted an unknown round's security findings passed every case.
- Suggested response: fixed. C25 gives the unknown round a security finding and asserts `findings.security` counts none of it.
- Corroborated by: testing review
- Repeats: PR-006 (an unknown round reaching a confirmed figure isn't shown)

### PR-026: TR-022, C10 doesn't assert a plan pass with unknown results leaves out `method` and `inputs`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-022, fixed
  - `test-plan.md` § Cases C10
- Finding: neither O12 nor C10 said `method` and `inputs` are left out or that the reviewer is kept.
- Why it matters: a sibling's method and inputs could be attached to the branch's pass.
- Suggested response: fixed. C10 asserts the unknown-field shape, no `method` or `inputs`, and the kept reviewer and tokens.
- Corroborated by: testing review

### PR-027: TR-023, O22 and C18 don't say where a round's ownership mark sits in a shared folder

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-023, fixed
  - `data-model.md` § Round entry
  - `test-plan.md` § Obligations O22, § Cases C18
- Finding: the earlier O22 and C18 put the round's mark on a pass's dispositions, which the PR-016 rule detaches in a shared folder.
- Why it matters: a summary with no per-round mark passed C18.
- Suggested response: fixed. O22 cites the `rounds` list, and C18 asserts `ownership` on every `rounds` entry.
- Corroborated by: testing review

### PR-028: TR-024, O22's `Cases` doesn't list C10 and C12

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-024, fixed
  - `test-plan.md` § Obligations O22
- Finding: O22's `Cases` listed C18 only.
- Why it matters: one-way reference.
- Suggested response: fixed. O22's `Cases` lists C10, C12, and C18.
- Corroborated by: testing review

### PR-029: A shared folder's summary has no per-round entry once rounds are detached from passes

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md` § Round entry, § Summary top level
  - `spec.md` FR-005, FR-014, FR-021
- Finding: an earlier plan took rounds off passes in a shared folder and gave no per-round entry in their place.
- Why it matters: each round's mark and counts would have left the summary for every epic child.
- Suggested response: fixed. The `rounds` list is now described in `data-model.md`, and the contract's item 3 says the "Review rounds" table reads it.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-030: The rules say fields "read `unknown`" without saying which value they hold

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § Ownership marks (the unavailable shape), § Review entry item 3
- Finding: the earlier rule didn't say which of the summary's two unknown shapes the six fields take.
- Why it matters: the report code and the later baseline report read these fields.
- Suggested response: fixed. Each unknown field holds `{"availability": "unavailable", "reason": "shared-plan-results"}`.
- Corroborated by: adversarial implementation

### PR-031: `data-model.md` and `research.md` still state the rules the plan overrides

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Where the review rules are stated
  - `data-model.md` opening line, § Ownership marks reason code 2 (now covers a testing pass's `dispositions`), § Round entry, § Existing figures, § Ownership block, § Cost estimate
  - `contracts/cli-and-report.md` § `measurement.md` item 3 (the "Review rounds" table)
  - `research.md` R5 (rounds get their own entries), R6 (falls back to the run before)
- Finding: the plan used to settle its rules by precedence and leave the field reference, the contract, and the decisions file saying something else.
- Why it matters: `/speckit.tasks` and the implementer read `data-model.md` as the field reference.
- Suggested response: fixed. The plan no longer states rules, and the four files now agree on every rule this review compared. `research.md` R6 still restates the cost rule rather than only pointing at the data model, which the "Assumptions challenged" section notes.
- Corroborated by: requirements and traceability

### PR-032: TR-025, C18 counts a `code` run that never completed as a confirmed review, which no input states

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-025, fixed
  - `test-plan.md` § Cases C18 third parameter, § Obligations O20
  - `data-model.md` § Review entry item 6
- Finding: the earlier C18 pinned an outcome for an incomplete run that no input stated.
- Why it matters: a test written from C18 would have bent the implementation to count incomplete runs.
- Suggested response: fixed. C18's third parameter now uses an unfinished plan pass and a pass with no own write, and `data-model.md` item 6 says an incomplete run gets no entry, citing `docs/reference.md`, which this review checked.
- Corroborated by: testing review
- Repeats: PR-024 (ownership block counts not shown correctly in C18)

### PR-033: TR-026, no case shows `findings.security` still counts a confirmed round's security finding

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-026, fixed
  - `test-plan.md` § Obligations O29, § Cases C25
  - `data-model.md` § Existing figures item 3
- Finding: C25 put a security finding in the unknown round only.
- Why it matters: a summary that emptied `findings.security` in every shared folder passed C25.
- Suggested response: fixed. C25 gives the confirmed round a security finding and asserts it counts as 1 raised and 1 confirmed, and that the report has no security line.
- Corroborated by: testing review
- Repeats: PR-025 (an ownership rule on a confirmed figure isn't shown in both directions)

### PR-034: TR-027, no case asserts a testing pass's `dispositions` in a shared folder

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-027, fixed
  - `test-plan.md` § Obligations O11, § Cases C9
  - `data-model.md` § Review entry item 4
- Finding: C9 asserted the testing pass `confirmed` and said nothing about its `dispositions`.
- Why it matters: a time-paired round's dispositions could still attach to a testing pass.
- Suggested response: fixed. O11 states and C9 asserts the unavailable `dispositions`, with the round's counts in its `rounds` entry.
- Corroborated by: testing review
- Repeats: PR-027 (where a round's evidence sits in a shared folder isn't shown)

### PR-035: TR-028, no case asserts the "Review rounds" table lists and marks unknown rounds

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-028, fixed
  - `test-plan.md` § Obligations O23, § Cases C19
  - `contracts/cli-and-report.md` § `measurement.md` item 3
- Finding: O23 and C19 didn't name the "Review rounds" table.
- Why it matters: unknown rounds could be left out of the table, or listed unmarked.
- Suggested response: fixed. C19 asserts a confirmed and an unknown round there, with only the unknown one marked.
- Corroborated by: testing review
- Repeats: PR-009 (an unknown item's report rendering isn't asserted)

### PR-036: TR-029, O12 and O20 don't state or cite the plan rules C10 and C18 assert

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-029, fixed
  - `test-plan.md` § Obligations O12, O20
- Finding: O12 and O20 didn't cite the rules C10 and C18 assert.
- Why it matters: a reader couldn't find the source of those assertions.
- Suggested response: fixed. O12 and O20 cite the `data-model.md` sections that now state the rules.
- Corroborated by: testing review

### PR-037: The Constitution Check and Project Structure don't count the new `rounds` list

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Constitution Check, "Complexity is justified" and the post-design re-check
  - `plan.md` § Project Structure, the `_summary.py` and `_render.py` lines
- Finding: the complexity gate and structure lines didn't name the `rounds` list or the rounds table.
- Why it matters: `/speckit.tasks` reads the structure lines to place work.
- Suggested response: fixed. The gate names the `rounds` list with FR-005 and FR-021, and both structure lines name it.
- Corroborated by: scope and simplicity

### PR-038: TR-030, C8 doesn't assert an own folder's block has `shared: false` and equal-ended ranges

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-030
  - `data-model.md` § Ownership block item 7
  - `test-plan.md` § Obligations O10, § Cases C8
- Finding: C8 asserts the block shows no unknown, and O10 says the confirmed totals equal the counts, but neither names `shared` or the ranges.
- Why it matters: a summary that sets `shared` to `true` for an own folder, or leaves its ranges out, passes C8.
- Suggested response: have C8 assert `shared` is `false` and each range's two ends equal its confirmed count.
- Corroborated by: testing review
- Repeats: PR-032 (ownership block counts not shown)

### PR-039: The findings range has no stated unknown count

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `data-model.md` § Ownership block: the example's `unknown` holds `reviews` and `rounds` only, while `range.findings` is `[30, 41]`; item 6 says "Each range runs from the confirmed count to the confirmed count plus the unknown count"
  - `data-model.md` § Ownership block item 3 (`confirmed.findings` counts distinct findings once each)
  - `spec.md` FR-006 (the block holds unknown counts for reviews and rounds, and ranges for reviews, rounds, and findings)
  - `test-plan.md` § Cases C18 ("the matching finding ranges"), C25 ("the findings range reaches 6")
- Finding: the block has no unknown findings count, so item 6 doesn't say what the findings range adds. It doesn't say whether the upper end counts the unknown rounds' findings as raised or as distinct, or whether a finding already counted in a confirmed round, such as a repeat in a later unknown round, is added again.
- Why it matters: two implementers could give different upper ends for the same folder, and C25's figure of 6 is consistent with either reading because its two rounds share no finding. The bounded choice forces no architectural decision, and the range is an advisory figure no gate reads.
- Suggested response: say in item 6 that the findings range adds the distinct findings of unknown rounds and unknown passes not already counted in `confirmed.findings`, or the reading the plan prefers.
- Corroborated by: adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | research.md R5; data-model.md § Review entry | covered |
| FR-002 | research.md R5; data-model.md § Review entry items 2, 3 | covered |
| FR-003 | research.md R3, R4; data-model.md § Round entry | covered; PR-019 |
| FR-004 | research.md R3, R5; data-model.md § Review entry items 3, 4 | covered |
| FR-005 | data-model.md § Review entry, § Round entry | covered |
| FR-006 | data-model.md § Ownership block | covered; PR-039 |
| FR-007 | data-model.md § Review entry item 5 | covered |
| FR-008 | research.md R1; data-model.md § `review-round` event | covered; PR-010 |
| FR-009 | research.md R2; contracts item 2 | covered |
| FR-010 | contracts § `measurement.md` items 1, 2 | covered |
| FR-011 | contracts § `measurement.md` item 3 | covered |
| FR-012 | contracts § `measurement.md` item 4; data-model.md § Ownership block example | covered |
| FR-013 | contracts § `measurement.md` item 5; research.md R5 | covered; PR-022 |
| FR-014 | data-model.md § Existing figures | covered |
| FR-015 | contracts § `measurement.md` item 6; research.md R8 | covered |
| FR-016 | contracts § Cost estimate | covered |
| FR-017 | research.md R6; data-model.md § Cost estimate | covered |
| FR-018 | data-model.md § Cost estimate; research.md R6; contracts § Cost estimate | covered |
| FR-019 | data-model.md § Cost estimate; contracts § Cost estimate item 2 | PR-020 |
| FR-020 | research.md R7; data-model.md § Summary top level | covered |
| FR-021 | plan.md § Evidence for the future baseline report item 1; data-model.md § Records, § Round entry | covered |
| SC-001 | test-plan.md C13 | covered |
| SC-002 | data-model.md; contracts | covered |
| SC-003 | test-plan.md C8 | covered; PR-038 |
| SC-004 | research.md R1 - R3; test-plan.md C30 | covered |
| SC-005 | data-model.md § Cost estimate | covered |
| Maintainer, 2026-12-21: flag every evidence gap | research.md § Evidence gaps | PR-021 |

## Assumptions challenged

- Each rule has one statement (`plan.md` § Where the review rules are stated, and `data-model.md`'s opening line). `research.md` R5 and R6 still restate the rounds detachment and the cost estimate's rule in full rather than pointing at `data-model.md`. They agree with it today, so this isn't a finding, but it's the same split the delivery reassessment named as the cause of the churn, and a later edit to one would bring it back.
- `measurement.md` prints no security line today. Verified: `_render.py` has no reference to security.
- An incomplete review group run writes no run state, so it gets no entry. Verified in `docs/reference.md`.
- A re-record keeps `recorded_at`, so the event's time identifies a round across saves (R3). Verified in an earlier review, and `_rounds.py` is unchanged.
- The `rounds` list holds no round the leave-out rule removed. Now explicit in `data-model.md` § Round entry ("each plan and testing round file the leave-out rule kept").

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `data-model.md` now states every counting rule in one file, with `plan.md` pointing to it, which removes the precedence rule that let the files drift.
- The `shared-plan-results` reason covers a testing pass's `dispositions` as well as a plan pass's, so no figure in a shared folder rests on time alone.
- Each `Repeats` family that reached three fixes has a reassessment with its `- Round:` line, five answers, and a choice, and each names the assumption the earlier fixes shared.
- Nothing in the rules reads or waits on #1341 or #1342, and no field counts or names an escaped production defect.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
