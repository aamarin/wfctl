# Testing review: A branch's measurement counts only the reviews it can prove are its own

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | c853285c27b1dcc20fe0da66b2c1bc2289bbad19 | test plan |
| design.md | f9801261eed441abd389c4e517a91ad2bc8461db | design |
| spec.md | ddce62684025145182d8cc8a94b2323969006caf | requirements |
| plan.md | 47b2b94afbbe0b17fa1d118aab26f8af915bb614 | plan |
| research.md | cae7c213c1fe6c93e3854d2b525a9bd62cc3fd94 | plan decisions |
| data-model.md | a49eeebba7a23d2faabfe991cf5a7fdcaac47a0a | data model |
| quickstart.md | 15bf9dcc38ec5351ec81fe75557e6891378c27f7 | quickstart |
| contracts/cli-and-report.md | e01592b9e197f8694e8bc2db2e78e80ac136ec2f | contract |
| agreed-scope.md | 7ac37aa7781d53c3c1e5ed5b3287496d01ebceab | agreed scope (issue #1038 text) |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/measurement-evidence-kept-with-specs.md | 8a348633aeb9eca73ea520cfd3fbca0ee3d377b5 | architecture record |

Every identity in the plan's `Inputs` table matches the file on disk. `testing-policy` is the only accepted record in `wfctl arch context` whose name starts with `testing-policy`. The measurement record's last `accepted` line was approved at the permission prompt on 2026-12-21. plan.md no longer states counting rules. Its "Where the review rules are stated" section says data-model.md states each rule once (PR-031). So this review reads the rules from PR-015 - PR-018, PR-027, PR-029, and PR-030 in data-model.md, and the report's wording in contracts/cli-and-report.md.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of b02f5a98d7d03ecd20d48382f551483a6e890322
- Context: fresh
- Rubric: every part (cross-references checks 1 - 5 over every row; requirement and risk coverage over FR-001 - FR-021, the acceptance scenarios, SC-001 - SC-005, the agreed scope's Deliverables, every rule data-model.md states, and contracts/cli-and-report.md; invariants; expected outcomes and their sources; scenario selection; test levels; reuse; failure families P1 - P11; completion criteria)

## Findings

### TR-001 · MAJOR · fixed

- About: O1, O2, O8 (expected outcomes and their sources)
- Evidence: the earlier plan cited sources that didn't state the rule for leaving out reviews recorded before a child's first record.
- Why it matters: tests written from O1 and O2 would pin an outcome no input stated.
- Response: fixed in an earlier round. `docs/reference.md`, "Measuring a delivery", states the rule, spec.md FR-013 keeps the "Left out" line, and O8 is withdrawn. TR-016 covers the narrower gap.

### TR-002 · MAJOR · fixed

- About: O5, O6, C5 (a reviewer agent shared by several passes)
- Evidence: the earlier O5 and C5 covered the shared agent's tokens only.
- Why it matters: a change that counted the shared agent's calls on every pass, or dropped the reason from the report, passed C5.
- Response: fixed in an earlier round. test-plan.md § Obligations O5 credits the agent's tokens and calls once, and § Cases C5 asserts the calls once and the rendered line.

### TR-003 · MAJOR · fixed

- About: O4, C3, C4
- Evidence: the earlier C3 didn't date its round before the branch's first record.
- Why it matters: a change that dropped early rounds in an own folder passed C3 and C4.
- Response: fixed in an earlier round. test-plan.md § Cases C3 dates both the scan section and the plan round before the first event.

### TR-004 · MINOR · fixed

- About: O3, O9, E1
- Evidence: the earlier plan marked O3 and O9 `planned` on a source that E1 said didn't exist.
- Why it matters: a reader skipping E1 would read O3 and O9 as settled.
- Response: fixed in an earlier round. O3 and O9 are withdrawn and cite the `E1 answered:` line.

### TR-005 · MINOR · fixed

- About: C6, O8
- Evidence: the earlier walkthrough read stored records outside this repository and named no check that it wrote nothing there.
- Why it matters: the walkthrough couldn't be repeated or checked.
- Response: fixed in an earlier round. O8 is withdrawn, and C13 shows the behavior on synthetic records. TR-017 covers what's left of C6.

### TR-006 · MINOR · fixed

- About: O7, C7
- Evidence: the earlier O7 didn't list C7.
- Why it matters: one-way reference.
- Response: fixed in an earlier round. O7's `Cases` lists every case marked `yes`.

### TR-007 · MINOR · fixed

- About: the plan against `exceptions/spec.md`
- Evidence: the earlier plan was on the no-spec route with a "No behavior change" reason.
- Why it matters: the reason and the plan disagreed.
- Response: fixed in an earlier round. The plan is on the spec route, and the spec folder holds no `exceptions/spec.md`.

### TR-008 · MAJOR · fixed

- About: O15, C13, FR-004 (shared commits never confirm)
- Evidence: the earlier C13 gave the sibling's rounds no commit evidence.
- Why it matters: an implementation that confirmed a round from a fix commit on the branch passed C13.
- Response: fixed in an earlier round. test-plan.md § Cases C13's second parameter gives sibling round 4 a fix commit on branch A's history and asserts it still reads `unknown`.

### TR-009 · MAJOR · fixed

- About: O22, C10, C12, C18 (reason codes on unknown marks)
- Evidence: the earlier cases asserted `unknown` without a reason.
- Why it matters: a summary with no reason, or one generic reason, passed every case.
- Response: fixed in an earlier round. test-plan.md § Cases C10 and C12 assert each reason code.

### TR-010 · MAJOR · fixed

- About: O20, C18 (the ownership block)
- Evidence: the earlier C18 didn't assert the unknown counts or the rounds range.
- Why it matters: a block missing `unknown.rounds` or `range.rounds` passed C18.
- Response: fixed in an earlier round. test-plan.md § Cases C18 asserts unknown counts of 3 reviews and 2 rounds and the rounds range 2 - 4.

### TR-011 · MAJOR · fixed

- About: O29, C25 (rework evidence under ownership marks)
- Evidence: the earlier C25 gave the unknown round no fix commits.
- Why it matters: a summary that counted an unknown round's fix commits overstated the branch's rework and passed C25.
- Response: fixed in an earlier round. test-plan.md § Cases C25 gives the unknown round a fixed finding with two fix commits and asserts `findings.effort` lists none of them.

### TR-012 · MAJOR · fixed

- About: O13, O17, C11, C15 (writer and reader of the round event agree)
- Evidence: the earlier plan had no case that saved a round through the CLI and then confirmed it.
- Why it matters: a writer and reader that disagreed on `recorded_at`, or a reader that counted a re-record as a second creating event, passed every case.
- Response: fixed in an earlier round. test-plan.md § Obligations O34 and § Cases C30 save a round through the CLI twice and confirm it, and P4 names C30.

### TR-013 · MAJOR · fixed

- About: O14, C12 (a round with no `recorded_at`)
- Evidence: the earlier C12 had no parameter for a missing `recorded_at`.
- Why it matters: a reader that fell back to `ts`, or compared two missing values as equal, confirmed a round nothing tied to the branch.
- Response: fixed in an earlier round. test-plan.md § Cases C12 has both missing-`recorded_at` parameters, each `round-event-mismatch`.

### TR-014 · MAJOR · fixed

- About: O23, C19 (the report)
- Evidence: the earlier C19 rendered no own-folder report and didn't assert an unknown row's token cell.
- Why it matters: a report that printed unknown-ownership lines for every branch, or 0 tokens on an unknown row, passed C19.
- Response: fixed in an earlier round. test-plan.md § Cases C19 renders the C8 own-folder summary and asserts an unknown row's token cell reads unavailable.

### TR-015 · MINOR · open

- About: O17, C15 (the event carries no other field)
- Evidence: data-model.md says of the `review-round` event "No other field is written, so the event never carries a summary, a path, or typed text". test-plan.md § Cases C15 asserts the fields the event holds and not that it holds no others. O33 and C29 cover the reader dropping extra fields, not the writer.
- Why it matters: the reader's filter keeps extra fields out of the records, so nothing published changes, but the branch's event log could gain a path or a summary unnoticed.
- Response: have C15 assert the event's keys equal the set data-model.md lists.

### TR-016 · MINOR · open

- About: O1, O2, `Inputs`
- Evidence: test-plan.md § Obligations O1 and O2 cite `docs/reference.md`, "Measuring a delivery", which isn't in the `Inputs` table. This branch also rewrites that paragraph (plan.md, Structure Decision), since its sentence keeping a review nothing ties to the branch "counted and the measurement is marked uncertain" is the behavior O20 replaces.
- Why it matters: a later reader can't tell whether O1 and O2 still match the source once the paragraph changes.
- Response: cite spec.md FR-013 and design.md in O1 and O2, or add `docs/reference.md` to `Inputs` with its identity.

### TR-017 · MINOR · open

- About: C6, O8, Completion criteria
- Evidence: test-plan.md § Cases C6 still lists a walkthrough showing O8, while O8 is withdrawn with `Cases` "—", so the reference is one-way. Below the planned part, the `## Implementation` evidence row for C6 holds a private project's details, which the plan's third completion criterion forbids in any public file in the spec folder.
- Why it matters: the plan can't meet its own completion criterion while that row stays, and the spec folder is pushed to a public store.
- Response: remove C6 from `Cases`, or mark it withdrawn with O8's reason. The implementing agent replaces the C6 evidence row with a line saying the walkthrough was withdrawn, before the spec folder is stored.

### TR-018 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria names the failing-first cases, four cases that pass before and after, and the privacy check. It doesn't name the `wfctl verify` commands the testing policy's Rules require, the run of `uv run wfctl measure` on this branch that spec.md's Validation Strategy lists, or the `docs/reference.md` update that § Failure families P11 relies on.
- Why it matters: a reader checking the criteria can't tell those three are part of done, and P11's `no` rests on an update nothing checks.
- Response: add the three as criteria.

### TR-019 · MINOR · open

- About: C2, C7
- Evidence: test-plan.md § Cases C2 changes `test_an_epic_childs_review_nothing_ties_to_it_is_kept_and_marked_uncertain`, and C7 changes `test_an_epic_child_with_nothing_to_date_its_start_keeps_every_review_as_uncertain`. Both names state the behavior O20 and O21 replace.
- Why it matters: after the change, each name says the opposite of what its test asserts.
- Response: say in C2 and C7 that each test is renamed for its new outcome.

### TR-020 · MAJOR · fixed

- About: O20, C18, C19 (what the ownership block counts)
- Evidence: the earlier C18 held plan and testing passes only, with no review group run or unfinished pass.
- Why it matters: an implementation that left runs out of `reviews`, or counted a run's finding table as a round, passed C18 and C19.
- Response: fixed. test-plan.md § Cases C18's third parameter adds `code` runs and asserts `reviews` 5 confirmed and 4 unknown, the range 5 - 9, the runs' finding tables not counted as rounds, their findings in `confirmed.findings`, and the compact line "reviews 5 confirmed, 4 unknown (code 3, plan 6)". TR-025 and TR-029 cover the narrower gaps the parameter leaves.

### TR-021 · MAJOR · fixed

- About: O29, C25 (`findings.security` counts only confirmed records)
- Evidence: the earlier O29 and C25 covered `findings.groups` and `findings.effort` only.
- Why it matters: a summary that counted an unknown round's security findings in `findings.security` passed every case.
- Response: fixed. test-plan.md § Obligations O29 now says an unknown round's security findings stay out of `findings.security`, and § Cases C25 gives the unknown round a confirmed security finding and asserts `findings.security` counts none of it. TR-026 covers the narrower gap.

### TR-022 · MAJOR · fixed

- About: O12, C10 (what a plan pass with unknown results leaves out)
- Evidence: the earlier C10 didn't say `method` and `inputs` are left out or that the reviewer is kept.
- Why it matters: a summary that attached a sibling's method and inputs to the branch's pass passed C10.
- Response: fixed. test-plan.md § Cases C10 asserts each unknown field holds `{"availability": "unavailable", "reason": "shared-plan-results"}` (PR-030), `method` and `inputs` are absent, and the pass keeps its reviewer and tokens. TR-029 covers O12's missing source.

### TR-023 · MAJOR · fixed

- About: O22, C18 (where a round's ownership mark sits in a shared folder)
- Evidence: the earlier O22 and C18 put the round's mark on a pass's dispositions, which PR-016 detaches in a shared folder.
- Why it matters: a summary with no per-round mark passed C18, and FR-005 went unshown.
- Response: fixed. plan.md, "Each round has its own entry", adds the `rounds` list. test-plan.md § Obligations O22 cites it, and § Cases C18 asserts `ownership` on every `rounds` entry with each unknown round's counts kept in its entry. C11 and C12 assert the confirmed and unknown marks with their reasons.

### TR-024 · MINOR · fixed

- About: O22, C10, C12 (cross-references)
- Evidence: the earlier O22 `Cases` listed C18 only.
- Why it matters: one-way reference.
- Response: fixed. test-plan.md § Obligations O22's `Cases` lists C10, C12, and C18.

### TR-025 · BLOCKER · fixed

- About: C18 third parameter, O20 (an incomplete run and an unfinished pass)
- Evidence: the earlier C18 counted "a third `code` run that never completed" as a confirmed review, and no source said an incomplete run has an entry in `reviews`.
- Why it matters: a test written from C18 pinned an outcome nobody stated.
- Response: fixed with no decision needed. test-plan.md § Cases C18's third parameter now adds 2 `code` runs, an unfinished plan pass whose `plan-review.md` write is in the branch's logs, and a plan pass with no round and no write in the branch's logs. It asserts 5 confirmed and 4 unknown, the range 5 - 9, the second pass `unknown` with `no-own-write`, and "code 2, plan 7". data-model.md, Review entry item 6, states that an unfinished pass gets an entry and an incomplete run gets none, and O20 cites it.

### TR-026 · MAJOR · fixed

- About: O29, C25 (`findings.security` still counts confirmed rounds)
- Evidence: the earlier C25 put a security finding in the unknown round only.
- Why it matters: a summary that emptied `findings.security` in every shared folder passed C25.
- Response: fixed. test-plan.md § Cases C25 gives the confirmed round a security finding with `vulnerability` `confirmed` and asserts `findings.security` counts it as 1 raised and 1 confirmed. data-model.md, "Existing figures that count only confirmed records" item 3, now says `measurement.md` prints no security line and this change adds none, so the earlier ask to assert the line's wording no longer applies. C25 asserts the report has no security line, and O29 states it.

### TR-027 · MAJOR · fixed

- About: O11, O22, C9 (a testing pass's dispositions in a shared folder)
- Evidence: the earlier C9 asserted a testing pass's results `confirmed` and said nothing about its `dispositions`.
- Why it matters: a summary that attached a time-paired round's dispositions to a testing pass passed every case.
- Response: fixed. test-plan.md § Obligations O11 states that the testing pass's `dispositions` holds `{"availability": "unavailable", "reason": "shared-plan-results"}`, citing data-model.md, Review entry item 4. § Cases C9 asserts it, and asserts the round's entry in `rounds` carries the counts.

### TR-028 · MAJOR · fixed

- About: O23, C19 (the "Review rounds" table)
- Evidence: the earlier O23 and C19 didn't name the "Review rounds" table.
- Why it matters: a report that left unknown rounds out of that table, or listed them unmarked, passed C19.
- Response: fixed. test-plan.md § Obligations O23 says the table lists every round of a shared folder and marks each unknown one, and § Cases C19 asserts a confirmed and an unknown round there with only the unknown one marked "(unknown ownership)", as contracts/cli-and-report.md item 3 says.

### TR-029 · MINOR · fixed

- About: O12, O20 (expected outcomes and their sources)
- Evidence: the earlier O12 and O20 didn't cite the rules C10 and C18 assert.
- Why it matters: a reader of O12 or O20 couldn't find the source of those assertions.
- Response: fixed. The rules moved from plan.md into data-model.md (plan.md, "Where the review rules are stated"). test-plan.md § Obligations O12 cites data-model.md, Ownership marks and Review entry items 2 and 3, which state the unknown-field shape, `method` and `inputs` left out, and the reviewer kept. O20 cites Review entry item 6 and the Ownership block, and its outcome states the counting rules.

### TR-030 · MINOR · open

- About: O10, C8 (the ownership block in an own folder)
- Evidence: data-model.md, Ownership block item 7, says "A branch with its own folder has `shared: false`, no unknown, and ranges whose two ends are equal." test-plan.md § Cases C8 asserts "the ownership block shows no unknown", and O10 says the confirmed totals equal the counts "with no unknown". Neither names `shared` or the ranges.
- Why it matters: a summary that sets `shared` to `true` for an own folder, or leaves the ranges out there, passes C8, and a reader of the summary can't tell the folder isn't shared.
- Response: have C8 assert `shared` is `false` and each range's two ends equal its confirmed count.

## Disagreements

None.
