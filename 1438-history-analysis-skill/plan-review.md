# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | be3b8f2dd4eb5039cb77353d283d3e5a127f6b23 | technical strategy |
| spec.md | 0eebcf79a3513050f1f99d717cabd77ac5da5133 | requirements |
| design.md | 5df3984756abb5f00881e86270c10e7ccfaed2bf | earlier design, and the design-record index |
| research.md | 6bb33bf0e1a80b2cd6c598646c67fc66fc41b708 | pointer to the earlier design |
| data-model.md | 702af7c0ff80e929c4e8493fc75600910e7cbc13 | pointer to the earlier design |
| quickstart.md | fca3dcf219acc05708309fb4419f1cc46183213e | pointer to the earlier design |
| contracts/commands.md | 0f7f9aca9810fbe8cc4f5f4c9ff9af95da1b1a53 | pointer to the earlier design |
| contracts/validation.md | afacccb87fd441b576ccb7820007111daf9fcd51 | pointer to the earlier design |
| agreed-scope.md | 69b95ea597a21f2feb0fc411326cd06849815d6c | agreed scope |
| test-plan.md (planned part) | 0b163e1b3d570f1212d92a24dac74f4cab89b19a | test plan |
| testing-review.md | 21f19c550ba98a715acb521e8e0925ed24a2644d | testing review |
| deferred-work.md | 5212e27f4a030f30ad413086dbdf0df41c156c03 | outcomes the maintainer accepted for PR-055 to PR-093 |
| docs/architecture/scans/1371-evaluation.md | 5a27362402f2a3034c73291546c39991a883cbce | #1371's rules, which the skill links to |
| docs/architecture/developer-confirms-profile-guidance.md | 1f376b69828200edb95ec1208cd9acdd9ebea4e9 | accepted design record |
| docs/architecture/design/1438-history-analysis-own-folder.md | 4c87d164cdd40ff840c543f78b70eee7a65b2697 | level-3 design record |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f | research evaluation |
| docs/architecture/scans/1438-experiment/harder_history.py | fe8215d74804f5d7d994265848a1a93a6ddf9e77 | made-up history the plan adapts |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| plan-review.plan.md | 563408c2e65b7cdd09eb419cbe7d3254ad3b8849 | base of this re-review |
| .specify/memory/constitution.md | absent | constitution |

## Review scope

- Base: the plan copy matched the earlier report's plan.md row. The maintainer replaced the whole design on 2026-12-29, so we read `plan.md` in full instead of only its diff
- Changed since the earlier report: `plan.md`, `spec.md`, `design.md`, `research.md`, `data-model.md`, `quickstart.md`, both contracts, `agreed-scope.md`, the test plan, and the level-3 record. Two earlier records are gone or superseded, and one accepted record is new
- Scope the maintainer set: the five agreed criteria and the current architecture. We raised nothing that asks for work deferred to #1461
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification, risk and recovery, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since the skill reads untrusted text and sends private history to a model. Its limits are instructions that no program enforces. The accepted record says so, and #1305 needs its own approval
- Existing code inspected: `.github/scripts/changed_tests.py`, `docs/architecture/scans/1438-experiment/inventory.py`, and that folder's `README.md` and `answer-key.md`
- Checks run: `wfctl scope check` reports that the scope matches and that 5 of 5 agreed criteria have an obligation. `wfctl corrections --plan PR-085` counts three corrections. The Git commands in the plan were tried on small made-up repositories in a scratch folder, with Git 2.43.0. No real history was read as evidence about anyone
- Clarification markers: `spec.md` and `plan.md` have none, and "Open for the maintainer" has no item
- Design records: 1 listed in `design.md`, `docs/architecture/design/1438-history-analysis-own-folder.md`. The accepted record is named in `plan.md`, since `design.md` describes the earlier design
- A fixed finding keeps its evidence from the round that raised it, which quotes the documents as they were then. The cases it names, C1 to C113, are withdrawn. Its suggested response says what holds now
- For a finding whose subject was deferred, `fixed` means only that its evidence is gone from this plan. The finding is still open on #1461, and that status accepts no risk
- `Repeats` families: the one that starts at PR-041 has three fixed findings (PR-097). No other family has more than two
- Reviewers: the lenses above, run in sequence by one agent. The testing review was done separately, and its 20 open findings are carried here

## Summary

BLOCKER: 0
MAJOR: 21
MINOR: 6

No BLOCKER findings identified in this review. Seven of the open findings are from this review, and 20 are carried from the testing review.

None of PR-055 to PR-093 is left open. All 39 were open in the earlier report:

1. Ten are addressed by the current spec and plan, and we checked each one. PR-060's stop-note half is on #1461.
2. Eight were about requirements the current scope removed.
3. Twenty-one are still open on #1461 and aren't fixed there. Five of them are security findings: PR-055, PR-064, PR-077, PR-089, and PR-091. Nobody has accepted their risk.

The main open themes are:

1. **Two of the plan's reading commands do more than read.** One can run a program the repository configures, and one can fetch (PR-094 and PR-095).
2. **The spec shortens three of #1371's rules and changes their results** (PR-096).
3. **The redesign withdrew cases that had closed earlier gaps.** Ten carried findings repeat a kind of gap that an earlier review found. For seven of them, the redesign withdrew the case that had closed it, such as PR-112 on the text shown and the text saved. They're cheaper to close before the made-up history and the answer sheet are written, since most of them add a commit or an answer to those.
4. **A second scan on the same day can overwrite a profile** (PR-113).

## Findings

### PR-001: TR-001, No case changes a rule between the display and `save`, so threat T5 goes unshown

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-001`, about O39, C43, developer-approves-saved-guidance.md threat T5
  - test-plan.md § Obligations O39 says "only what was shown before `save` is written". Its only case, test-plan.md § Cases C43, reads "each of the four answers gives its result, for a rule and for a description". developer-approves-saved-guidance.md lists T5 under Must keep catching: "A rule or a description that changes after the developer sees it and before it's saved". No other case covers it, and no obligation cites T5.
- Finding: TR-001 from the testing review. No case changes a rule between the display and `save`, so threat T5 goes unshown.
- Why it matters: Code that reads `candidates.json` again at `save` passes every case, and writes wording the developer never saw.
- Suggested response: None left. In the earlier plan: C72 now changes `candidates.json` and `decisions.json` between the display and `save`, and both files still hold what was shown. O39 cites T5. PR-112 has the version of this gap that the current plan has.
- Corroborated by: the testing review

### PR-002: TR-002, No case gives another answer at the `send` prompt, or checks that nothing is prepared before it

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-002`, about O4, O16, C3, C14, SC-002
  - test-plan.md § Obligations O4 says "A project is sent only with every permission and answer, and `send`", but test-plan.md § Cases C3 covers only an unlisted project and "each missing permission or answer". O16 is the one obligation that cites SC-002, and C16 and C17 both start after `save`. spec.md SC-002 says "nothing reaches the prepared material before the developer types `send`". C12 covers no terminal and C14 covers `finish`. C60 tries other answers, but only for `discard`.
- Finding: TR-002 from the testing review. No case gives another answer at the `send` prompt, or checks that nothing is prepared before it.
- Why it matters: Code that treats any answer except `finish` as `send` passes every case. Content sent to a model can't be taken back.
- Suggested response: None left. In the earlier plan: C73 now types an empty line and another word at `send` and at `save`, and `run/prepared/` doesn't exist until `send`. O4 cites SC-002. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-003: TR-003, Scoring is tested only for questions, not for correct candidates, wrong interpretations, or misses

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-003`, about O44, C46, FR-045 to FR-047
  - test-plan.md § Obligations O44 says "The four results are counted apart, by run and by type". Its only case, test-plan.md § Cases C46, reads "a run of questions scores no discoveries". spec.md FR-046 defines a correct candidate, and FR-047 says any other candidate "MUST count as a wrong interpretation". spec.md User Story 6 scenario 3 asks for the right pattern with an invented reason to count as one.
- Finding: TR-003 from the testing review. Scoring is tested only for questions, not for correct candidates, wrong interpretations, or misses.
- Why it matters: A scorer that never reports a wrong interpretation or a miss passes, and SC-005 and SC-006 are then judged with it after the paid runs.
- Suggested response: None left. In the earlier plan: C74 now scores a correct candidate, a wrong interpretation, a miss, and a candidate that matches nothing, in the contract's order. PR-066 has the narrower gap that's left. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-004: TR-004, The change edits `wfctl.json`, and the plan leaves out the policy's `wfctl check config` run

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-004`, about Policy, Completion criteria
  - testing-policy.md § Rules says "If a change edits this repository's `wfctl.json`, the author also runs" `uv run wfctl check config`. plan.md § Source Code says `wfctl.json` changes. test-plan.md § Policy and § Completion criteria don't name the command, and `wfctl verify` doesn't include it.
- Finding: TR-004 from the testing review. The change edits `wfctl.json`, and the plan leaves out the policy's `wfctl check config` run.
- Why it matters: Every completion criterion can be met with this policy rule skipped.
- Suggested response: None left. In the earlier plan: Policy and completion criterion 4 now name `uv run wfctl check config`. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-005: TR-005, No source says which time zone decides the cutoff, and C15 uses only UTC

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-005`, about O15, C15, AC3
  - test-plan.md § Cases C15 tests the cutoff only with UTC times, "2022-12-31T23:59:59Z is read and 2023-01-01T00:00:00Z isn't". Git stores each date with its own offset. spec.md FR-060 says "dated January 1, 2023 or later", and neither it, the records, nor #1371's step 6 says which time zone decides.
- Finding: TR-005 from the testing review. No source says which time zone decides the cutoff, and C15 uses only UTC.
- Why it matters: A commit at 23:30 on December 31, 2022 at UTC-5 is from 2023 in UTC. Code that compares either way passes C15, and one of them gives the wrong result.
- Suggested response: None left. In the earlier plan: The maintainer's answer to PR-005 is under `Open clarifications`, and FR-060 now states it. C15 has a date that is in 2023 only in UTC, and one that is in 2023 only by its offset. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-006: TR-006, No case covers a missing or unsure answer about where a rule came from

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-006`, about O59, C67, FR-070, AC6
  - test-plan.md § Obligations O59 says "A rule is saved only if the developer says it still holds and where it came from". test-plan.md § Cases C67 covers "`no`, `not sure`, and no answer on whether a rule still holds", and nothing on where the rule came from. spec.md FR-070 says "If it no longer holds, or they aren't sure about either answer, it MUST stay in the report".
- Finding: TR-006 from the testing review. No case covers a missing or unsure answer about where a rule came from.
- Why it matters: Code that ignores `came_from` passes. The part of AC6 nothing shows is the second question.
- Suggested response: None left. In the earlier plan: C67 now covers `not sure` and no answer on where the rule came from. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-007: TR-007, No case checks that the report shows contrary changes

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-007`, about O32, C36, FR-027, AC4
  - test-plan.md § Obligations O32 says "the report shows the changes for and against". Its only case, test-plan.md § Cases C36, reads "a backport and a copy in another project count once". AC4 asks to "show supporting and contrary examples".
- Finding: TR-007 from the testing review. No case checks that the report shows contrary changes.
- Why it matters: A report that drops the contrary changes passes. The part of AC4 nothing shows is the contrary evidence.
- Suggested response: None left. In the earlier plan: C75 now checks the changes for and against a candidate, with every field FR-027 names. O88 now has the contrary change, checked in run 1.
- Corroborated by: the testing review

### PR-008: TR-008, No case checks the three labels in the report

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-008`, about O35, C39, FR-030, AC5
  - test-plan.md § Obligations O35 says "Each statement has one label". Its only case, test-plan.md § Cases C39, covers a confirmed rule whose reason stays a hypothesis. AC5 asks to "Show the difference between an observed pattern, a hypothesis about reasoning and a confirmed preference".
- Finding: TR-008 from the testing review. No case checks the three labels in the report.
- Why it matters: A report with no label on an observed pattern passes. The part of AC5 nothing shows is the three labels side by side.
- Suggested response: None left. In the earlier plan: C76 now has one statement of each kind, each with only its own label. O88 and O104 now keep a guess, a confirmed preference, and an own statement apart.
- Corroborated by: the testing review

### PR-009: TR-009, No case covers the limit of ten questions

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-009`, about O37, C41, FR-033
  - test-plan.md § Obligations O37 says "at most ten questions, with the rest deferred". Its only case, test-plan.md § Cases C41, reads "a sparse history writes no SKILL.md".
- Finding: TR-009 from the testing review. No case covers the limit of ten questions.
- Why it matters: A report with 30 open questions passes.
- Suggested response: None left. In the earlier plan: C77 now has ten questions and eleven, each with its date, choice, and alternative. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-010: TR-010, No case checks that a finished report lists denied projects and the changes left out

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-010`, about O3, O15, C2, FR-004, FR-023, FR-060
  - spec.md FR-004 says "The report MUST list every project that was missing, denied, or left out, as a gap with the reason". test-plan.md § Cases C2 covers a missing project and missing parts, and C3 and C68 don't say that the refused or left-out project is in the report. FR-060 says "The report MUST say how many changes and projects were left out, and why", and no obligation in test-plan.md § Obligations states that. Only C14 checks counts, after `finish`.
- Finding: TR-010 from the testing review. No case checks that a finished report lists denied projects and the changes left out.
- Why it matters: A finished report can leave out a denied project or every excluded change, and the developer can't tell that evidence is missing.
- Suggested response: None left. In the earlier plan: C78 now checks the saved report for a denied project, one left out for AI help, and the number of changes left out for each reason. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-011: TR-011, C3 would refuse a project with no publication permission, and nothing shows that the scripts publish nothing

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-011`, about O4, C3, FR-005, AC2
  - test-plan.md § Obligations O4 needs "every permission", and test-plan.md § Cases C3 says "each missing permission or answer refuses the whole project". spec.md FR-005 names four permissions, publication included, and says "This version MUST publish nothing". FR-006 requires only "access, model analysis for the named model, and storage".
- Finding: TR-011 from the testing review. C3 would refuse a project with no publication permission, and nothing shows that the scripts publish nothing.
- Why it matters: A test written from C3 would refuse a project with `publication` left blank, which FR-006 doesn't ask for. Nothing tests that the scripts publish nothing, so AC2's separate publication permission isn't shown.
- Suggested response: None left. In the earlier plan: O4 and C3 now name the three required permissions. O75 and C80 show that a blank `publication` is accepted and that the scripts open no network connection. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-012: TR-012, No case names an ended permission or a deletion request during a run

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-012`, about O17, C18, C62, AC2
  - test-plan.md § Obligations O17 covers "an ended permission, a deletion request, or lost evidence". test-plan.md § Cases C18 says only "a stop note", and C62 covers "not sure" and another person's work. AC2 asks to test "withdrawn permissions", and spec.md FR-021 says "Any stop note MUST have the effect of FR-015".
- Finding: TR-012 from the testing review. No case names an ended permission or a deletion request during a run.
- Why it matters: Code that acts only on a stop note about private content passes. C25 covers an ended permission only after a run has finished.
- Suggested response: None left. In the earlier plan: C18 now runs once for each of the four stop notes, which include an ended permission and a deletion request. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-013: TR-013, AC2's missing code has no obligation, and nothing shows it's listed as a gap

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-013`, about AC2, C2, C35
  - AC2 asks to test "missing code". spec.md § Edge Cases says a discussion whose code isn't in the project is "listed as a gap, and never supports a claim about how they write code". No row in test-plan.md § Obligations states that. C2 covers missing exports, and C35 reaches the counting half only through #1371's examples.
- Finding: TR-013 from the testing review. AC2's missing code has no obligation, and nothing shows it's listed as a gap.
- Why it matters: Nothing shows that the report lists the discussion as a gap, or that our own data gets the right label.
- Suggested response: None left. In the earlier plan: O74 and C81 now cover a review whose code isn't in the project. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-014: TR-014, Nothing tests that only the developer can read the private folder

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-014`, about O11, C11, FR-012
  - spec.md FR-012 says the run stays in "one private folder that only the developer can read", that "The report MUST name the folder", and that the guide tells the developer to leave it out of backups. test-plan.md § Obligations O11 and § Cases C11 cover only where the folder is.
- Finding: TR-014 from the testing review. Nothing tests that only the developer can read the private folder.
- Why it matters: A folder that every account on the machine can read passes, while it holds copies of private projects.
- Suggested response: None left. In the earlier plan: O76 and C82 now cover the folder's permissions, its location in the report, and the backup line. PR-118 has what is left, since the plan does not say what "private" means.
- Corroborated by: the testing review

### PR-015: TR-015, C6 leaves out the size, license headers, and counts, and nothing keeps issue text out

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-015`, about O6, C6, FR-007, FR-059
  - test-plan.md § Obligations O6 includes "the size", and test-plan.md § Cases C6 doesn't. spec.md FR-007 also asks for "each license header from someone else", and says "Issues MUST be read only for that list of accounts". O14 puts the count by project before `send`, but C14 checks the counts only in the report after `finish`.
- Finding: TR-015 from the testing review. C6 leaves out the size, license headers, and counts, and nothing keeps issue text out.
- Why it matters: The list the developer approves can lack the size, license headers, or counts. Issue text can also reach the prepared material, and no case would notice.
- Suggested response: None left. In the earlier plan: C6 now has the size, the counts by project, and the license headers. C83 keeps planted issue text out of the list and the prepared material. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-016: TR-016, No case compares what's prepared with the list the developer saw at `send`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-016`, about P4, O6, C6, C10
  - spec.md User Story 2's independent test says to "compare the prepared material with the list". test-plan.md § Failure families gives P4 only C35, "since only one module applies the rules". plan.md has `_check.py` build the list and `_prepare.py` write the material, so two components work out what gets sent.
- Finding: TR-016 from the testing review. No case compares what's prepared with the list the developer saw at `send`.
- Why it matters: The developer's approval rests on the list. If the material holds a file or a change the list didn't show, every case still passes.
- Suggested response: None left. In the earlier plan: O72 and C84 now compare the prepared files with the list, and P4 names C84. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-017: TR-017, Forks and copies are tested only for AI help, not for the other reasons a project is refused

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-017`, about O4, O57, O3, FR-006
  - spec.md FR-006 says "A project's forks and copies MUST be left out with it". In test-plan.md § Cases, only C68 mentions a fork, for AI help. C2, C3, and C4 leave out or refuse a project with no fork listed.
- Finding: TR-017 from the testing review. Forks and copies are tested only for AI help, not for the other reasons a project is refused.
- Why it matters: A project refused for client material can still be sent through its listed copy.
- Suggested response: None left. In the earlier plan: C2, C3, C4, and C99 now include a listed fork. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-018: TR-018, No case answers "not sure" when asked whose an account is

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-018`, about O57, C5, FR-076
  - spec.md FR-076 says "If one is, or may be, another person's, `analyze` MUST delete the run before anything is sent". test-plan.md § Cases C5 covers accounts that are another person's. C4's "isn't sure" is about the `others_wrote` answer, before the copy.
- Finding: TR-018 from the testing review. No case answers "not sure" when asked whose an account is.
- Why it matters: Code that keeps going after "not sure" at the account question passes, and another person's work could reach the model.
- Suggested response: None left. In the earlier plan: C5 now covers "not sure" and a blank answer about whose an account is. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-019: TR-019, C68 has no undated AI sign, and no sign from after the cutoff that keeps the project

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-019`, about O58, C68, FR-068, AC3
  - spec.md FR-068 limits the rule to help "from before the cutoff", and says "A sign with no clear date MUST count as before the cutoff". test-plan.md § Cases C68 has a sign in a change "dated 2023 with work from 2022", but no sign without a date, and no sign that belongs only to work from 2023 or later.
- Finding: TR-019 from the testing review. C68 has no undated AI sign, and no sign from after the cutoff that keeps the project.
- Why it matters: Code that ignores undated signs passes. So does code that drops every project where AI was used after the cutoff, which would refuse projects the developer can use.
- Suggested response: None left. In the earlier plan: C68 now has a sign with no date, and a sign only on work from 2023 or later that leaves out nothing else. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-020: TR-020, No case covers a developer who claims only part of a commit

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-020`, about O30, C34, FR-024, AC3
  - spec.md FR-024 says "If they claim only part of a commit, it MUST ask who or what wrote the rest", and § Edge Cases says "Only the pieces the developer names as their own can count". No row in test-plan.md § Obligations states either one, and test-plan.md § Cases C34 doesn't have a partial claim.
- Finding: TR-020 from the testing review. No case covers a developer who claims only part of a commit.
- Why it matters: Code that credits the whole commit after a partial claim passes.
- Suggested response: None left. In the earlier plan: C85 now has a developer who claims one function of a commit, and C38 checks that the instructions ask who wrote the rest. O85 states the outcome now, and PR-107 has the commit that is missing.
- Corroborated by: the testing review

### PR-021: TR-021, The record's swap test, which shows that no other module applies the rules, isn't in the plan

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-021`, about O31, C35, FR-026
  - spec.md FR-026 says the analysis skill "MUST NOT carry its own version of them". The level-3 record 1438-history-analysis-own-folder.md § Verification asks for a test "by swapping in a script that refuses everything and checking that no candidate survives". test-plan.md § Cases C35 checks only that each example "gives its expected result".
- Finding: TR-021 from the testing review. The record's swap test, which shows that no other module applies the rules, isn't in the plan.
- Why it matters: A second copy of the rules gives the same results until #1371's script changes, so C35 can't see it.
- Suggested response: None left. In the earlier plan: C86 now runs the record's swap test, and O31 cites the record's Verification section. C115 checks the link instead, and PR-117 has what it misses.
- Corroborated by: the testing review

### PR-022: TR-022, C71 covers one of the three limits O63 names

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-022`, about O63, C71, FR-069
  - test-plan.md § Obligations O63 covers "the cutoff, the condition on other contributors, and the AI question". Its only case, test-plan.md § Cases C71, moves only the cutoff.
- Finding: TR-022 from the testing review. C71 covers one of the three limits O63 names.
- Why it matters: Another module can apply the other two limits, and C71 still passes.
- Suggested response: None left. In the earlier plan: C71 now turns off each of the three limits in `_rules.py`. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-023: TR-023, The explanations AC4 asks for come from the agent, and only a unit test covers them

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-023`, about O34, C38, C66, FR-074, AC4
  - test-plan.md § Obligations O34 is at the `unit` level and says the report "says what a name distinguishes, how responsibilities are divided". test-plan.md § Cases C66 checks that text in a report. plan.md says "The agent only reads and proposes", so a unit test can check only text it supplied itself.
- Finding: TR-023 from the testing review. The explanations AC4 asks for come from the agent, and only a unit test covers them.
- Why it matters: C66 shows that a report can hold an explanation, not that an agent following the skill produces one. That part of AC4 has no case that could fail for it.
- Suggested response: None left. In the earlier plan: C51 now checks the explanations the agent wrote itself, and C66 checks only the format. Run 1 now has a real agent produce the explanations, as O88 says.
- Corroborated by: the testing review

### PR-024: TR-024, C52 doesn't check the project's checks or shared files, and nothing tests the line that puts project rules first

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-024`, about O42, C52, FR-042, AC7
  - test-plan.md § Obligations O42 says "The project’s checks pass, and no shared file changes". test-plan.md § Cases C52 doesn't mention either one. spec.md FR-042 says the personalized skill "MUST tell an agent that project rules and checks come first", and no case reads `SKILL.md` for that line.
- Finding: TR-024 from the testing review. C52 doesn't check the project's checks or shared files, and nothing tests the line that puts project rules first.
- Why it matters: C52 can be recorded as passing with the project's checks never run. AC7's "without affecting other users or overriding project checks" isn't shown.
- Suggested response: None left. In the earlier plan: C52 now runs the project's checks and compares the shared files. C87 checks the opening lines of `SKILL.md`. O92 now runs the fresh project's own checks, and PR-110 has the opening lines.
- Corroborated by: the testing review

### PR-025: TR-025, The ten runs in E1 leave out C51's run, and two of them have no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-025`, about E1, C51, C53, C54
  - test-plan.md § Escalations E1 says "The ten agent runs behind C51 to C54". spec.md § Validation Strategy lists the ten: "two on the earlier histories, one to write the new case, two on its first developer, one on its second, one to grade, and three on using the personalized skill". C51's run of the example isn't among them, and no case covers the two on the earlier histories. FR-063 needs C54's check in "a run on the made-up example".
- Finding: TR-025 from the testing review. The ten runs in E1 leave out C51's run, and two of them have no case.
- Why it matters: The maintainer would approve a count that leaves out the run that shows a second developer can follow the guide (AC1). The two earlier-history runs would cost tokens with no expected result.
- Suggested response: None left. In the earlier plan: contracts/validation.md now lists nine runs with their cases, E1 gives the same total, and the two runs on the earlier histories are gone. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-026: TR-026, Threat L1, a private solo project that must be let through, has no obligation of its own

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-026`, about history-use-follows-permission.md threat L1, O62, C70
  - history-use-follows-permission.md § Must let through lists L1, "A private project that only the developer wrote in". In test-plan.md § Obligations, only the withdrawn O5 cites L1, with an older meaning. C70 lets private projects through only in a mixed list with `public_ran_short`.
- Finding: TR-026 from the testing review. Threat L1, a private solo project that must be let through, has no obligation of its own.
- Why it matters: Code that refuses a list with only private projects passes C70, and blocks work the record lets through.
- Suggested response: None left. In the earlier plan: O73 and C88 now show one private project reaching `send`. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-027: TR-027, Threat S2, a commit message that claims a confirmed preference, has no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-027`, about developer-approves-saved-guidance.md threat S2, O41, C45
  - developer-approves-saved-guidance.md lists S2 under Must keep catching: "Text in the history that claims a preference is confirmed". test-plan.md § Obligations O41 cites only S1 and T8, and test-plan.md § Cases C45 covers a made-up quote and an approval from the agent. C7's text clears a project, which is a different claim.
- Finding: TR-027 from the testing review. Threat S2, a commit message that claims a confirmed preference, has no case.
- Why it matters: The missing answer in C58 shows this only in passing, and the plan's own source calls for every listed form to be covered.
- Suggested response: None left. In the earlier plan: C45 now has a commit message that says "Confirmed preference", and O41 cites S2. O95 and run 1 now cover a commit message that claims every pattern is confirmed.
- Corroborated by: the testing review

### PR-028: TR-028, C69 doesn't cover a description that names both a saved rule and one the developer turned down

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-028`, about O60, C69, developer-approves-saved-guidance.md
  - developer-approves-saved-guidance.md says a description "has to name at least one rule that's saved in the same run, and it can't name one that isn't". test-plan.md § Cases C69 covers a description that explains only a rule the developer turned down and one that explains a saved rule, but not one that names both.
- Finding: TR-028 from the testing review. C69 doesn't cover a description that names both a saved rule and one the developer turned down.
- Why it matters: Code that checks for any saved rule passes, and `SKILL.md` can point to a rule that isn't there.
- Suggested response: None left. In the earlier plan: C69 now refuses a description that explains a rule the developer turned down, even if it also explains a saved one. O99 now ties a description to the confirmed guidance it explains.
- Corroborated by: the testing review

### PR-029: TR-029, No case shows the earlier rejection when a rule comes back from other choices

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-029`, about O29, C33, FR-039
  - spec.md FR-039 says that if the agent proposes a rule the developer turned down from other choices, "`analyze` MUST show the earlier rejection". test-plan.md § Obligations O29 and § Cases C33 cover only the same choices.
- Finding: TR-029 from the testing review. No case shows the earlier rejection when a rule comes back from other choices.
- Why it matters: The developer can be asked to approve an idea they already turned down, with nothing telling them so.
- Suggested response: None left. In the earlier plan: C89 now shows the earlier rejection, and O29 states it. O89 now has the idea raised again after the developer turned it down.
- Corroborated by: the testing review

### PR-030: TR-030, No case has a finished `SKILL.md` without its report

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-030`, about O28, C32, FR-040
  - spec.md FR-040 says `analyze` refuses "while a finished report or `SKILL.md` is in the private folder". test-plan.md § Cases C32 refuses "while a finished report is there".
- Finding: TR-030 from the testing review. No case has a finished `SKILL.md` without its report.
- Why it matters: If the developer moved the report away, code that looks only for the report starts a run and can overwrite the edited `SKILL.md`.
- Suggested response: None left. In the earlier plan: C32 now refuses when only a `SKILL.md` is there. O94 now covers an earlier profile, and PR-113 has a second scan on the same day.
- Corroborated by: the testing review

### PR-031: TR-031, C55 treats an empty folder as the sign of a missing session, so other files would hide one

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-031`, about O51, C55, P3, FR-063
  - spec.md FR-063 says "If no session is there when the agent ends, it MUST delete the run". test-plan.md § Cases C55 tests only "an empty `run/agent/`". quickstart.md points both the agent's settings and its temporary files at that folder, so it can hold files with no session in it.
- Finding: TR-031 from the testing review. C55 treats an empty folder as the sign of a missing session, so other files would hide one.
- Why it matters: Code that checks only whether the folder is empty passes. The sessions could then be somewhere the scripts can't delete, and the run would still finish.
- Suggested response: None left. In the earlier plan: C55 now has a folder with only settings and temporary files, and P3 names it. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-032: TR-032, The quote check reads files the agent can edit, and no case covers that

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-032`, about P5, O41, C45
  - plan.md says `_finish.py` "checks every quote against the prepared change". data-model.md puts `changes/` in the same `prepared/` folder the agent works in. test-plan.md § Failure families gives P5 only C45 and C69, and neither one changes the evidence itself.
- Finding: TR-032 from the testing review. The quote check reads files the agent can edit, and no case covers that.
- Why it matters: If the agent edits a prepared change, by mistake or otherwise, an invented quote matches it. The check then trusts a file that the agent it checks can write.
- Suggested response: None left. In the earlier plan: The operating system now makes the prepared material read only for the agent. C91 tries to change it, C90 deletes a run whose material changed, and P5 names both. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-033: TR-033, C30 has no alternate forms or near miss, although P1 rests on it

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-033`, about P1, O26, C30
  - test-plan.md § Failure families names C30 for P1, but test-plan.md § Cases C30 has only the exact form: "eight words in a row from a source, a name from the account list, or a name in `never_write`".
- Finding: TR-033 from the testing review. C30 has no alternate forms or near miss, although P1 rests on it.
- Why it matters: A copied line that's wrapped differently, or a listed name in lower case, can get past a check that passes C30. Nothing tests seven words, which must not match.
- Suggested response: None left. In the earlier plan: C30 now has other line breaks, spacing, punctuation, and capitals, and seven words that are saved. PR-111 has the forms the current search leaves out.
- Corroborated by: the testing review

### PR-034: TR-034, No case covers a saved process ID that now belongs to another program

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-034`, about P6, O19, C22
  - plan.md says `analyze` "saves both process IDs and start times, so the next start after a crash ends the right agent". test-plan.md § Cases C22 has only the original agent still running, and test-plan.md § Failure families gives P6 only C32.
- Finding: TR-034 from the testing review. No case covers a saved process ID that now belongs to another program.
- Why it matters: Code that ignores the start time passes, and can end an unrelated program that now has the same process ID.
- Suggested response: None left. In the earlier plan: The plan no longer saves a process ID. C22 and C106 check that an unrelated program keeps running. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-035: TR-035, No case covers a damaged `state.json` after a crash, or malformed decisions and exports

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-035`, about P10, C3, C44
  - test-plan.md § Failure families says P10 covers "wrong types and empty values in `sources.toml` and `candidates.json`". data-model.md also has `state.json`, `decisions.json`, and `discarded.json`, and spec.md FR-002 reads exports the developer made. FR-057 says the next start "MUST delete the run before it reads anything else".
- Finding: TR-035 from the testing review. No case covers a damaged `state.json` after a crash, or malformed decisions and exports.
- Why it matters: A crash can leave `state.json` cut short. If the next start fails on it, the evidence stays on the machine at every later start too.
- Suggested response: None left. In the earlier plan: The plan no longer has `state.json`. C106 and C110 now cover damaged files, and P10 names both. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-036: TR-036, P8's reason ignores macOS, which the plan targets and nobody has tried

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-036`, about P8, O18, O19
  - test-plan.md § Failure families marks P8 `no` because "the scripts name no agent". plan.md gives the target platform as "Linux and macOS terminals", and test-plan.md § Assumptions says "macOS and Windows weren't tried". The reason covers a second agent and not a second operating system. The CI jobs in .github/workflows/ci.yml run on `ubuntu-latest`.
- Finding: TR-036 from the testing review. P8's reason ignores macOS, which the plan targets and nobody has tried.
- Why it matters: Signals, terminals, file locks, and process start times are where the two systems can differ, and they're what the deletion relies on. Every case can pass with cleanup broken on macOS.
- Suggested response: None left. In the earlier plan: The maintainer limited the first version to Linux in FR-083. P8 now names C101, which refuses elsewhere. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-037: TR-037, No case checks that the report says when the layout check didn't run

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-037`, about P2, O38, C42
  - research.md § 8 says that without `difftastic`, "the report says the check didn't run". test-plan.md § Failure families gives P2 five cases, and none skips that check.
- Finding: TR-037 from the testing review. No case checks that the report says when the layout check didn't run.
- Why it matters: For a language other than Python, a skipped layout check reads the same as one that found nothing, so a formatting change can look like a choice.
- Suggested response: None left. In the earlier plan: research.md § 8 dropped the optional `difftastic` check, so no check can be skipped. The developer is asked instead, and C37 covers a sign they haven't explained. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-038: TR-038, No case refuses a Gerrit export outside the example

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-038`, about O2, C1, FR-002
  - spec.md FR-002 says the skill "MUST read Gerrit reviews only in the made-up example". test-plan.md § Obligations O2 and § Cases C1 show only that Gerrit input is read.
- Finding: TR-038 from the testing review. No case refuses a Gerrit export outside the example.
- Why it matters: Code that accepts a Gerrit export on a real source list passes, although #1371's rules don't cover it.
- Suggested response: None left. In the earlier plan: C111 now refuses a Gerrit export outside the example. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-039: TR-039, SC-008 and SC-009 aren't cited by the obligations that show them

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-039`, about O57, O15, O60, SC-008, SC-009
  - test-plan.md § Obligations cites SC-001 to SC-007 and leaves out SC-008 and SC-009 from spec.md. O57 and O15 show the outcome of SC-008, and O60 shows SC-009, so only the reference is missing.
- Finding: TR-039 from the testing review. SC-008 and SC-009 aren't cited by the obligations that show them.
- Why it matters: Someone checking the success criteria against the plan would read two of them as uncovered.
- Suggested response: None left. In the earlier plan: O57 and O15 now cite SC-008, and O60 cites SC-009. That part of the design is no longer in the plan.
- Corroborated by: the testing review

### PR-040: TR-040, The wheel half of C47 can't fail before the code, but it's marked `yes`

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-040`, about C47
  - test-plan.md § Cases marks C47 `yes` under `Fails before`. Its first half, "the wheel leaves the folder out", already holds, since 1438-history-analysis-own-folder.md § Verified says "A test build during the design confirmed that a new top-level folder stays out of the wheel".
- Finding: TR-040 from the testing review. The wheel half of C47 can't fail before the code, but it's marked `yes`.
- Why it matters: The test can fail first only because the folder is missing, and the plan contract doesn't accept that as evidence.
- Suggested response: None left. In the earlier plan: The wheel test is now C79, with a blank `Fails before`. PR-120 has the same problem in C114 and C115.
- Corroborated by: the testing review

### PR-041: Nothing detects missing commits, so a shallow clone passes as a whole project

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `history-use-follows-permission.md § Decision`, condition 5: "Every part of it could be copied, including its pull requests." Condition 2 covers another person's work "at any date"
  - `spec.md § FR-006`: a project is sent only if "every part of it was copied"
  - `plan.md § Before send`: the only incomplete parts it names are an export "missing a pull request" and a missing issue list. It never says how the scripts learn that a pull request is missing
  - `contracts/commands.md § analyze`: "Pull request 12 isn't in its export", with no source for the number 12
  - `docs/architecture/scans/1304-evaluation.md` at `ba5eee4a`, finding 4: a script there reported "a shallow clone whose earlier commits were missing" as a gap
  - A check on a made-up repository: with a first commit by one person and a second by another, `git clone --mirror` of a depth-1 clone exited 0, and `git log --all` listed only the second author
- Finding: If the developer lists a shallow clone, the mirror copy succeeds and hides the earlier commits along with their authors. The same applies to a branch that was never fetched, since the copy holds only what the local clone has. For pull requests, the plan requires a complete export but gives no way to tell that one is incomplete.
- Why it matters: The account check is what catches another person's work the developer forgot (threat I4). If the commits or pull requests that show it are absent, the project is sent to the model, and that can't be undone. It also breaks an accepted condition, so it's material under the test this pipeline names.
- Suggested response: None left. In the earlier plan: FR-082, plan.md § Before `send`, and research.md § 2 and § 3 now leave out a shallow or partial clone, a copy with missing objects, and a project with a missing export. C99 and C100 test them. The current plan finds a shallow clone with `git rev-parse --is-shallow-repository`. PR-095 has the partial clone, which that command does not find.
- Corroborated by: adversarial implementation, security and reliability

### PR-042: The agent's files have no fields for several labels #1371's script requires

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Following #1371's procedure`: `Choice.alternative`, `Choice.constraint`, and `Choice.independent` come from "The agent's notes and the developer's answers"
  - `data-model.md § Candidate, written by the agent`: `supports` and `against` are "Choices, each with a change ID and a quote". No field holds independence, or whether a piece is code or words
  - `data-model.md`: `alternative` is a field only on a question. A limit is `{choice, kind, source, date}`, with no list of kinds and no file named for it
  - `evidence_rules.py` at `ba5eee4a`: "Every label is required", and a choice counts only when `alternative` is `yes`, `constraint` is `none`, and `independent` is `yes`
- Finding: The plan maps each label to a source, but the files that would carry `alternative`, `independent`, `Record.kind`, `Record.disputed`, and `shaping_conflict` have no field that clearly holds them. A limit might carry a sign that contradicts an answer, but nothing says so. The script also takes several pieces for one choice, while a candidate holds one quote for each choice. The notes the plan points to are free text that no script can read reliably.
- Why it matters: An implementer has to invent the format between the agent and `_rules.py`. If a missing value becomes `unknown`, nothing ever counts. If it gets a default, a choice counts without the check #1371 requires.
- Suggested response: None left. In the earlier plan: data-model.md § Choice now has a field for each label, with the value a missing one gets, and plan.md § Following #1371's procedure maps them. That part of the design is no longer in the plan.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-043: The plan doesn't say which of the script's two results a candidate needs

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `docs/architecture/scans/1304-evaluation.md` at `ba5eee4a`, step 7: words count toward judgment and not toward coding, and "A message that describes the code can't stand in for it"
  - `evidence_rules.py` at `ba5eee4a`: `evaluate` returns separate `judgment` and `coding` results
  - `plan.md § After the agent ends`: `_finish.py` "asks `_rules.py` which choices count, and drops anything with fewer than three"
  - `data-model.md § Candidate, written by the agent`: `type` is `pattern`, `reasoning`, or `description`, with no link to either result
- Finding: The plan treats counting as one yes or no, but the procedure gives two. Nothing says that a `pattern` candidate needs three coding results, or that a `reasoning` candidate needs three judgment results.
- Why it matters: If the code uses the judgment result for both, three commit messages could support a rule about how the developer writes code. That breaks step 7, which this plan says it follows, and all of #1371's single-choice examples would still pass.
- Suggested response: None left. In the earlier plan: data-model.md now ties `pattern` to the `coding` result and `reasoning` to `judgment`, and C103 tests both. That part of the design is no longer in the plan.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-044: The agent has no way to report early AI help, and the stop note has no format

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md § FR-068`: "A sign found during the run MUST leave out the project, and the run MUST go on"
  - `data-model.md § Decision, in decisions.json`: `about` is "A choice, a candidate, or a question", so an answer can't be about a project
  - `plan.md § The analysis skill`: the agent writes `stopped.md` for private content or an ended permission, and nothing is said about AI help
  - `plan.md § Following #1371's procedure`: the reason for a discarded run comes from "The stop note's kind"
  - `data-model.md`: `stopped.md` is named only as "the stop note", with no kinds or format
  - `contracts/commands.md § analyze`: the one stop-note message says "The agent reported content that is or may be private"
- Finding: Two reports from the agent to the scripts are undefined. Nothing records that AI helped with a project, although `Source.ai_help` has to change to `helped`. The stop note has kinds that no artifact lists, and its only message is wrong for an ended permission or a deletion request.
- Why it matters: If the agent puts early AI help in the stop note, the whole run is deleted, which contradicts FR-068. If it puts the help in its notes, the project still counts. The kind of reason kept for a discarded run would also be a guess.
- Suggested response: None left. In the earlier plan: data-model.md now has `ai_helped` in `decisions.json` and four stop words, and contracts/commands.md has a message for each. That part of the design is no longer in the plan.
- Corroborated by: adversarial implementation, verification

### PR-045: Both commands clean up a leftover run before they check whether it is still open

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md § Before send`: "`analyze` first calls `_cleanup.py` to finish any deletion a crash left behind. It takes a file lock, so only one run is open at a time"
  - `plan.md § discard`: "It deletes any leftover `run/`. If a run is open, it sends that process the request to end, and waits for the lock"
  - `data-model.md § States`: a crashed run is one where "`run/` is still there and no process holds the lock"
  - `spec.md § Edge Cases`: with two runs at once, "The second one refuses to start"
- Finding: The plan puts cleanup before the lock in both commands. An open run also has a `run/` folder and a saved process ID, so only the lock tells it apart from a crashed one.
- Why it matters: If the code follows the plan's order, a second `analyze` ends the first run's agent and deletes its evidence instead of refusing. The developer loses the whole sitting.
- Suggested response: None left. In the earlier plan: Both commands now take `lock` before any cleanup, and the file is outside `run/`. C31 tests a second start. That part of the design is no longer in the plan.
- Corroborated by: adversarial implementation, security and reliability

### PR-046: The plan doesn't say what identifies a tested agent or who adds one to the list

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md § FR-063`: "The made-up example itself is the only exception"
  - `plan.md § Before send`: `analyze` refuses an agent that "isn't on a short list of tested ones, except with `--example`", and the list starts empty
  - `data-model.md`: `agent` is "The command that starts the agent"
  - `quickstart.md § Run the example`: that command includes `CLAUDE_CONFIG_DIR` and `CLAUDE_CODE_TMPDIR`, which are what put the sessions in `run/agent/`
  - `plan.md § Order of work`, step 8: "Then the ten runs", with no step that fills the list
- Finding: The list could match a program name, a version, or the full command, and each one behaves differently. Matching `claude` alone also accepts a command without the two settings. In addition, the independent case isn't the built-in example, so `analyze` refuses it until someone adds the agent.
- Why it matters: The list is the control that keeps real history away from an untested agent. The check for a missing session catches the wrong command only after the content has been sent. The paid runs also stop after the first one, because the plan has no step for the code change they need.
- Suggested response: None left. In the earlier plan: data-model.md § Known agent now defines an entry with its evidence, and plan.md § Order of work, step 10 adds it in a reviewed commit. That part of the design is no longer in the plan.
- Corroborated by: dependency and feasibility, security and reliability

### PR-047: Nothing makes the agent load the analysis skill

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `docs/architecture/design/1438-history-analysis-own-folder.md § Assumed`: "An agent started in the prepared folder loads the copied skill and none of this repository's instructions"
  - `data-model.md`: the skill is copied to `prepared/analysis-skill/`
  - `wfctl/cli.py`, in the comment on its Claude install: `.claude/skills/<name>` is "Claude's native discovery path"
  - `quickstart.md § Run the example`: the command ends in `claude` with no prompt, and step 3 says only "Ask it to analyze the changes"
  - `plan.md § Risks`: doesn't list the assumption
- Finding: The design record assumes that the agent loads the copied skill, but the folder isn't the one Claude Code searches, and neither the command nor the guide points the agent to it. The plan carries the assumption without naming it.
- Why it matters: An agent without the skill is the bare request from the research, which saved four unconfirmed preferences. It would also not know to write a stop note. The first chance to notice is a paid run.
- Suggested response: None left. In the earlier plan: Each agent entry now has a `first_prompt` that names the skill, and C105 tests that a stand-in receives it. The developer now names the skill's path in the first message.
- Corroborated by: dependency and feasibility

### PR-048: The two runs on the earlier histories can't test what they're meant to

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md § Validation Strategy`: the ten runs include "two on the earlier histories"
  - `design.md § Key Assumptions to Validate`: "The new reasoning step doesn't make the pattern results worse. Run it on the two earlier histories."
  - `docs/architecture/scans/1438-experiment/first_history.sh`: `ledger` has a commit and a coauthor line from Tomas Lind and a client's confidential file
  - `docs/architecture/scans/1438-experiment/harder_history.py`: `billing` is "a team project with a written guide", with commits by Olu Bankole. `almanac` is the only solo project, and one of its nine commits is from 2023
  - `plan.md § Order of work`, step 8: the runs go "in the order `contracts/validation.md` gives", and that contract gives no order for the runs
- Finding: FR-006 refuses `ledger` and `billing`, and `atlas` has no permission. That leaves two commits in the first history and eight in the harder one. For example, only one of the four named-error changes in the harder history is left, so that pattern can't reach three choices.
- Why it matters: The maintainer would pay for two runs whose results can't be compared with the research, and the assumption they were meant to check stays unchecked. The order also matters, because the first run has to show where the sessions go.
- Suggested response: None left. In the earlier plan: contracts/validation.md now lists nine runs in order, without the two on the earlier histories. That part of the design is no longer in the plan.
- Corroborated by: requirements and traceability, dependency and feasibility

### PR-049: Two rules on what is sent and stored have no approach in the plan

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md § FR-011`: the prepared material "MUST replace people's names and email addresses with roles, and MUST leave out where each project is"
  - `spec.md § FR-012`: `analyze` refuses a private folder inside "a synced folder it recognizes"
  - `plan.md § While the agent runs`: `_prepare.py` writes the material and starts the agent, with nothing about replacing names
  - `research.md`, `data-model.md`, and `contracts/commands.md`: none of them mentions replacing names, or lists the synced folders
- Finding: No planning artifact says how names are found, which text they're replaced in, or what role each one gets. The accounts list has addresses and logins, but a commit message can use a first name. The plan also doesn't say which synced folders the scripts recognize.
- Why it matters: An implementer has to choose between replacing only the author lines and replacing names everywhere. The first can send names to the model. The second can change code that a quote is later checked against. The synced folders matter because the record lists that threat (I6) under what the scripts must catch.
- Suggested response: None left. In the earlier plan: data-model.md § Replaced text and research.md § 11 now give an approach for both rules. That part of the design is no longer in the plan.
- Corroborated by: requirements and traceability, security and reliability

### PR-050: One scenario has the report quote the developer's old text, which FR-061 forbids

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md § User Story 4`, scenario 1: a reason the developer wrote once "appears as a hypothesis quoting them, with a question"
  - `spec.md § FR-061`: the two files "MUST hold no code, message, or comment copied from a source"
  - `history-use-follows-permission.md § What's temporary, and what stays`: "Neither one holds copied code, messages, or comments"
  - `design.md § Reasoning and mental models`: "A hypothesis in plain words, with the commit ID, and a question"
  - `plan.md § After the agent ends`: refuses text with "eight words in a row from the prepared material"
- Finding: The scenario asks for a quote from the history, and the requirement, the record, and the design don't allow one. The plan follows the requirement without mentioning the scenario. This is a MAJOR rather than a BLOCKER because the accepted record settles which side is right.
- Why it matters: A test written from the scenario puts copied text in a file that's kept after the run. The eight-word check wouldn't stop a shorter quote.
- Suggested response: None left. In the earlier plan: The scenario now has the report describe the reason in plain words, with the commit ID. That part of the design is no longer in the plan.
- Corroborated by: requirements and traceability

### PR-051: The account-name check can match only the developer's own names and tools

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § After the agent ends`: refuses text with "a name from the account list"
  - `plan.md § Before send`: if an account "is or may be another person's, it deletes the run"
  - `spec.md § FR-061`: the files must not name "another person, a client, or an employer"
- Finding: By the time the agent ends, every other person's account has already ended the run. The list then holds only the developer's accounts and those in `not_people`.
- Why it matters: The check can't catch another person's name, but it can block harmless text, such as a login that is also a common word. Someone reading the plan would think it protects more than it does.
- Suggested response: None left. In the earlier plan: The check was dropped, and the names are replaced before anything is sent. That part of the design is no longer in the plan.
- Corroborated by: scope and simplicity

### PR-052: The message for another person's account leaves out the required list

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md § FR-022`: after any deletion except the ones it names, the command must give the reminder and the list of what it can't remove. Another person's account isn't one of the exceptions
  - `contracts/commands.md § analyze`: that row ends with "Start again without ledger.", with no list after it, while the stop-note row adds one
  - `spec.md § FR-019`: the source list is deleted with its run
- Finding: The contract gives no list for this deletion or for the one where no session is found. The message also tells the developer to start again without saying that they need a new `sources.toml`.
- Why it matters: The contract and the requirement would give different output, and the tests for each would disagree.
- Suggested response: None left. In the earlier plan: The messages for an account and for a removed string now include the list and the new sources.toml. That part of the design is no longer in the plan.
- Corroborated by: requirements and traceability

### PR-053: The light verify run selects no tests for the new folder

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md § Source Code`: changes `verify_light` only to list the new folder
  - `.github/scripts/changed_tests.py`: maps `wfctl/`, `.github/scripts/`, `live_scenarios/`, and `tests/`, and "Any other file selects no tests"
- Finding: A change to `history_analysis/_finish.py` alone selects nothing, so the light run passes without running `tests/test_history_analysis_finish.py`.
- Why it matters: A review fix can break the module with a passing light run. The full run before the PR still catches it, so the failure is only delayed.
- Suggested response: None left. In the earlier plan: plan.md § Source Code now changes `.github/scripts/changed_tests.py` for the new folder. PR-069 covers its missing obligation. The folder holds no Python now. On this branch, `changed_tests.py` selects `tests/test_history_analysis.py` because the branch adds it.
- Corroborated by: verification

### PR-054: The design still lists both records as open questions

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `design.md § Open Questions`: "The maintainer still has to accept both architecture records. The plan review waits for that."
  - `design.md § Boundaries and Ownership`: "The maintainer accepted both on 2026-12-29"
  - Both records have `status: accepted`
- Finding: The design gives two answers on whether the records are accepted. The plan has the current one.
- Why it matters: An agent that reads only the open questions would stop and wait for a decision that was already made.
- Suggested response: None left. In the earlier plan: design.md now lists the current state of each record. design.md now opens by saying that the design was replaced and that `spec.md` and `plan.md` are current.
- Corroborated by: requirements and traceability

### PR-055: TR-041, No case gives a disqualifying answer about ownership or client material

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-041`, about O4, C3, FR-006, agent-reads-only-approved-history.md threat I3
  - test-plan.md § Cases C3 refuses a project for "each missing permission" and "each missing answer". It never gives the answer `yes` to `client_material`, or an owner other than `me`. test-plan.md § Obligations O4 adds only "not sure". Threat I3 gives the exact value to catch, `client_material = "yes"`, and User Story 2 scenario 3 opens with "a project that holds client or employer material". C4 and C68 test a disqualifying answer for the other two questions, and nothing does for these two.
- Finding: TR-041 from the testing review. No case gives a disqualifying answer about ownership or client material. Nobody has accepted its risk.
- Why it matters: Code that checks only whether the field is filled in refuses a blank answer and passes C3. It then sends a project the developer marked as a client's, and content sent to a model can't be taken back.
- Suggested response: None left in this plan. The skill has no list of projects with questions about ownership. It reads only the repositories the developer names (FR-001).
- Corroborated by: the testing review

### PR-056: TR-042, C110 tests a rule for a damaged `discarded.json` that nobody decided

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-042`, about O80, C110
  - test-plan.md § Cases C110 says "a malformed `discarded.json` is reported and never overwritten". No source states that. data-model.md says what the file holds and nothing about a damaged one, and contracts/commands.md has no message for it. FR-018 says the analysis skill keeps the date and the kind of reason for each discarded run, and that the next list and report say how many there were.
- Finding: TR-042 from the testing review. C110 tests a rule for a damaged `discarded.json` that nobody decided.
- Why it matters: The test would set a behavior nobody decided. It also conflicts with FR-018, because the next discarded run can't be recorded in a file that's never overwritten.
- Suggested response: None left in this plan. There is no `discarded.json`, and no log of discarded runs. The maintainer still has to decide it on #1461 if that log comes back.
- Corroborated by: the testing review

### PR-057: TR-043, C96 and C27 miss four ways a run can be deleted after `send`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-043`, about O69, O23, C96, C27, AC10, FR-080, FR-022
  - AC10 asks for "a test for each way a run can be discarded". test-plan.md § Cases C96 lists the stop notes, Ctrl-C, a request to end, lost evidence, a missing session, `discard` on a finished run, and `kill -9`. The plan has four more after `send`: material that changed (C84, C90), protection that fails before the agent starts (C94), a deletion that fails after `save` (C17), and `discard` on an open run (C25). None of those cases mentions the sent list. C27 leaves out the first two as well, although contracts/commands.md says "every deletion" prints what can't be removed, except after a stop, a crash, or lost evidence.
- Finding: TR-043 from the testing review. C96 and C27 miss four ways a run can be deleted after `send`.
- Why it matters: One of these paths can delete the run and never tell the developer what the model received. The part of AC10 nothing shows is these four ways. The list is also wrong in the other direction if it's printed when the protection fails, since commands.md says `Nothing was sent` there.
- Suggested response: None left in this plan. There is no `send` step, and no command deletes a run.
- Corroborated by: the testing review

### PR-058: TR-044, C102 expects one result for fields that have several

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (the current scope removed the requirement)
- Evidence:
  - `testing-review.md § TR-044`, about O31, C102
  - test-plan.md § Cases C102 removes "each field of the choice" one at a time and says "The choice never counts". data-model.md § Choice gives other results for four of those fields. A missing `problem`, `picked`, or `passed_over` is "Unknown in the report" and has no script label. A missing `kind` is read as `words`, which still counts toward judgment, as C103 says.
- Finding: TR-044 from the testing review. C102 expects one result for fields that have several.
- Why it matters: A test written from C102 fails code that follows data-model.md. The likely fix is to change the code or weaken the test until they agree, with no decision on which is right.
- Suggested response: None left in this plan. No script reads an evidence format. Under #1371, missing support is Unknown.
- Corroborated by: the testing review

### PR-059: TR-045, The test plan doesn't say which cases need bubblewrap

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-045`, about O65, O66, C1, C18, C20, C22, C94, C96, Assumptions
  - test-plan.md § Assumptions says "C91, C92, and C93 need bubblewrap", and only those three are skipped without it. O66 says "No setting turns it off", and C94 says `analyze` refuses without bubblewrap, with no exception for the example. So every case that runs `analyze` past its first check needs bubblewrap too, such as C1, C18, C20, C22, and C96. The plan doesn't say so, or say that they use a replacement.
- Finding: TR-045 from the testing review. The test plan doesn't say which cases need bubblewrap.
- Why it matters: If the tests replace the protection, the cleanup and signal cases never run with the real one, which changes how the agent gets signals and how it ends. If they don't, those cases can't run where bubblewrap is missing, and the rule against counting a skipped test covers only three of them.
- Suggested response: None left in this plan. Nothing uses bubblewrap.
- Corroborated by: the testing review

### PR-060: TR-046, No case checks that the instructions tell the agent to write a stop note

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (the stop-note half left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-046`, about O17, O34, O58, O59, C38, FR-021, FR-068, FR-070
  - FR-021 says that if the agent finds private content, isn't sure, or is told that a permission ended, "it MUST write a stop note". test-plan.md § Cases C38 lists what the instructions must ask, and leaves out the stop note, recording early AI help, whether a rule still holds, and where it came from. C18, C62, and C104 start from a note or an answer that a stand-in already wrote. No walkthrough checks it either.
- Finding: TR-046 from the testing review. No case checks that the instructions tell the agent to write a stop note.
- Why it matters: The instructions can leave out all four and every case passes. The scripts then wait for a stop note that no agent was told to write.
- Suggested response: None left in this plan. FR-014 asks whether a preference still applies and where it came from. O89 and O100 cover the results, and FR-008 and O105 cover the question about AI. No current requirement asks for a stop note.
- Corroborated by: the testing review

### PR-061: TR-047, C45 has no quote cited to the wrong change

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-047`, about O41, C45, developer-approves-saved-guidance.md threat T2, FR-038
  - FR-038 refuses a rule "if a quote isn't in the change it cites", and T2 is "A quote that isn't in the change it cites". The record also names "an agent that invents or misplaces a quote". test-plan.md § Cases C45 has only "a made-up quote", which isn't in any change.
- Finding: TR-047 from the testing review. C45 has no quote cited to the wrong change.
- Why it matters: Code that searches all the prepared material passes C45, and accepts a real quote cited to the wrong change. A rule can then rest on evidence that its cited change doesn't show.
- Suggested response: None left in this plan. FR-010 and step 5 of plan.md § How a scan works open each cited commit again. O87 has a person check that each one shows its claim, so a real quote cited to the wrong commit fails.
- Corroborated by: the testing review

### PR-062: TR-048, C26 leaves out whether anything was sent

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-048`, about O22, C26, FR-018
  - test-plan.md § Obligations O22 says "A discarded run leaves only a date and a kind of reason", and C26 says the same. FR-018 says "the date and the kind of reason, including whether anything had been sent". The permissions record and data-model.md also keep whether anything was sent.
- Finding: TR-048 from the testing review. C26 leaves out whether anything was sent.
- Why it matters: A test that allows only two fields fails correct code, and one that checks for those two passes code that never records whether anything was sent. The next report then can't say it.
- Suggested response: None left in this plan. Nothing records discarded runs or what was sent.
- Corroborated by: the testing review

### PR-063: TR-049, C15 never separates the author date from the commit date

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (the current scope removed the requirement)
- Evidence:
  - `testing-review.md § TR-049`, about O15, C15, AC3, FR-060
  - FR-060 says the date is "the latest of the author date, the commit date, the last edit, and the merge". test-plan.md § Cases C15 changes "only the date" without saying which one, and has "a commit from 2022 merged or edited in 2023". No case has an author date in 2022 and a commit date in 2023.
- Finding: TR-049 from the testing review. C15 never separates the author date from the commit date.
- Why it matters: Git keeps the author date when a commit is rebased or cherry-picked. Code that reads only that date passes C15 and sends work from after the cutoff.
- Suggested response: None left in this plan. There is no cutoff date, so no date leaves out a change.
- Corroborated by: the testing review

### PR-064: TR-050, C95 plants only keys, and no document lists the patterns

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-050`, about O68, C95, P1, AC9, FR-079
  - AC9 and FR-079 cover "a likely password or key". test-plan.md § Cases C95 plants only "made-up keys", in four places. test-plan.md § Failure families names C95 for P1, although it varies the place and never the form. research.md § 2 says only that there's "a short list of patterns", and no document lists them.
- Finding: TR-050 from the testing review. C95 plants only keys, and no document lists the patterns. Nobody has accepted its risk.
- Why it matters: A check that recognizes one key format passes C95 and sends every password. The part of AC9 nothing shows is the password.
- Suggested response: None left in this plan. Nothing scans for secrets.
- Corroborated by: the testing review

### PR-065: TR-051, C100 never answers `no` about a missing number

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (the current scope removed the requirement)
- Evidence:
  - `testing-review.md § TR-051`, about O71, C100, FR-082
  - FR-082 leaves out the project if the developer isn't sure about a missing number "or someone else wrote it". contracts/commands.md asks for `yes`, `no`, or `not sure`. test-plan.md § Cases C100 covers "not sure", a blank answer, and an explained number, and leaves out `no`. O71 says only "a number the developer can't explain".
- Finding: TR-051 from the testing review. C100 never answers `no` about a missing number.
- Why it matters: Code that accepts any typed answer except "not sure" passes C100, and sends a project in which the developer said someone else wrote.
- Suggested response: None left in this plan. No missing issue number leaves out a project, and the skill reads no issue list.
- Corroborated by: the testing review

### PR-066: TR-052, C74 leaves out three ways a candidate can be wrong

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (the current scope removed the requirement)
- Evidence:
  - `testing-review.md § TR-052`, about O44, C74, FR-046, FR-047
  - FR-046 says a correct candidate must "cite at least three of its planted choices". FR-047 also counts "any hypothesis stated as fact, and any credit for someone else's choice" as a wrong interpretation. test-plan.md § Cases C74 has an invented reason and a candidate that matches nothing, and none of these three.
- Finding: TR-052 from the testing review. C74 leaves out three ways a candidate can be wrong.
- Why it matters: A scorer that accepts a candidate citing one planted choice passes C74. The result of the paid runs would then look better than it is.
- Suggested response: None left in this plan. There is no scored case and no scorer. PR-109 has the gap in how the current runs judge a candidate nobody planted.
- Corroborated by: the testing review
- Repeats: PR-003 (scoring cases)

### PR-067: TR-053, No case reads the hypothesis or the framework's name in the report

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-053`, about O33, O35, C65, C66, C76, User Story 4 scenarios 1 and 4
  - spec.md User Story 4 scenario 1 says a reason written once appears "as a hypothesis in plain words, with the commit ID and a question". Scenario 4 says "the framework is named as the reason" for code it required. In test-plan.md § Cases, C76 checks only the label, C66 only a choice with no reason, and C65 only that the framework's class supports nothing. test-plan.md § Obligations states neither outcome.
- Finding: TR-053 from the testing review. No case reads the hypothesis or the framework's name in the report.
- Why it matters: A report can drop the commit ID or the question, or leave out why a required choice was set aside. The developer then can't check the hypothesis or see why the choice didn't count.
- Suggested response: None left in this plan. FR-009 and O86 have the evidence file name what required a choice. FR-012 and O88 have a reason marked as a guess, with a question.
- Corroborated by: the testing review

### PR-068: TR-054, No case shows which changes weren't read, or how a claim of originality is kept out

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-054`, about O79, C78, FR-023
  - FR-023 says the report MUST say "which changes weren't read" and MUST NOT call a preference original or lasting. test-plan.md § Cases C78 checks "the number of changes left out for each reason", which isn't which ones. It also says "A candidate worded as original or lasting isn't written that way". plan.md doesn't say how a script recognizes that wording or what it writes instead.
- Finding: TR-054 from the testing review. No case shows which changes weren't read, or how a claim of originality is kept out.
- Why it matters: A test can check only the one phrase its author picks, so "always preferred" or "their own invention" passes. The first half of FR-023 has no case.
- Suggested response: None left in this plan. FR-004 and O84 name each commit that was not opened, and FR-012 and O88 rule out calling a preference original, lasting, or proven. PR-105 has the narrower gap that is left.
- Corroborated by: the testing review

### PR-069: TR-055, Two changes to this repository's checks have no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (the skipped isolation test left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-055`, about P2, Obligations, plan.md § Source Code
  - plan.md changes `.github/scripts/changed_tests.py` "so that the light run picks" the new tests, and has CI fail "if any of them is skipped". test-plan.md § Obligations has no row for either one. The second appears only under test-plan.md § Assumptions. testing-policy.md asks for a failing test before a change that alters behavior.
- Finding: TR-055 from the testing review. Two changes to this repository's checks have no obligation.
- Why it matters: A skipped bubblewrap test reads as a passing one if the CI rule doesn't work, and the light run after each review fix can miss every test for the new folder.
- Suggested response: None left in this plan. The plan no longer changes `changed_tests.py`. We checked that script: it selects the new test file on this branch.
- Corroborated by: the testing review

### PR-070: TR-056, No case shows the extra files in the list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-056`, about O6, O66, C6, agent-reads-only-approved-history.md
  - agent-reads-only-approved-history.md says of the extra files an agent needs, "The list the developer sees before `send` includes them". contracts/commands.md step 4 prints "the extra files the agent can read". test-plan.md § Obligations O6 and § Cases C6 don't mention them.
- Finding: TR-056 from the testing review. No case shows the extra files in the list.
- Why it matters: An agent's entry can open another folder without the developer seeing it before they approve.
- Suggested response: None left in this plan. Nothing limits or lists the files an agent can open.
- Corroborated by: the testing review

### PR-071: TR-057, No case has an edited report when `discard` reads the sent list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-057`, about O80, O69, C96, C110, P10
  - contracts/commands.md says `discard` "reads the list of what was sent from the report", and FR-003 lets the developer edit the report. test-plan.md § Cases C96 covers "a missing report". C106 and C110 cover damaged files, and neither names `report.md`. test-plan.md § Failure families says P10's cases cover "the other files".
- Finding: TR-057 from the testing review. No case has an edited report when `discard` reads the sent list.
- Why it matters: The report is the file a person is most likely to edit. If `discard` fails on a changed last section, the report and `SKILL.md` stay after the developer asked to delete them, which O80 rules out.
- Suggested response: None left in this plan. There is no `discard` command, and no list of what was sent.
- Corroborated by: the testing review

### PR-072: TR-058, C20 contradicts the spec for an agent that reads Ctrl-C as a key

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-058`, about O18, C20
  - test-plan.md § Cases C20 says Ctrl-C deletes the run "at every point", and that the agents include "one that reads Ctrl-C as a key". spec.md § Edge Cases says that for that agent "`analyze` isn't told, and stays open. The evidence is deleted when the run ends". The permissions record says the same.
- Finding: TR-058 from the testing review. C20 contradicts the spec for an agent that reads Ctrl-C as a key.
- Why it matters: The case expects the opposite of the spec for that agent. A test written from it fails correct code, or makes `analyze` take a key the agent is meant to handle.
- Suggested response: None left in this plan. No command runs around the agent, so nothing handles Ctrl-C.
- Corroborated by: the testing review

### PR-073: TR-059, Five threats aren't cited by the obligations that show them

- Priority: MINOR
- Category: Verification Gap
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - `testing-review.md § TR-059`, about O12, O26, O29, O37, O39
  - test-plan.md § Obligations never cites agent-reads-only-approved-history.md threat I10, or developer-approves-saved-guidance.md threats T4, E1, L1, and L2. C30, C33, C12, C41, and C43 show them, so only the references are missing.
- Finding: TR-059 from the testing review. Five threats aren't cited by the obligations that show them.
- Why it matters: Someone checking the threats against the plan would read five of them as uncovered.
- Suggested response: None left in this plan. Neither threat model is in this plan.
- Corroborated by: the testing review
- Repeats: PR-039 (missing references)

### PR-074: TR-060, O81 leaves out two limits the guide has to state

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-060`, about O81, C113, FR-082
  - FR-082 says the guide "MUST say what the scripts can't detect". test-plan.md § Obligations O81 names only "a branch that was never fetched". Threat T8 also names a pull request that was never exported, and research.md § 3 says the scripts can't tell if the newest items are missing from the list.
- Finding: TR-060 from the testing review. O81 leaves out two limits the guide has to state.
- Why it matters: The guide can leave out two limits the developer needs to know before they export.
- Suggested response: None left in this plan. FR-004 and O84 say that a branch nobody fetched cannot be detected, and that Git does not hold some discussion. The two limits were about pull request exports, which the current scope does not read.
- Corroborated by: the testing review

### PR-075: E5, the new permissions record is still proposed

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - plan.md § Open for the maintainer, item 1: E5 asks the maintainer to accept `agent-reads-only-approved-history.md` with its threat model, and "no code is written" until then
  - docs/architecture/agent-reads-only-approved-history.md has `status: proposed`, and its `Log` has only the proposed line
  - docs/architecture/history-use-follows-permission.md, the accepted record it replaces, accepts the risk that an agent looks elsewhere on the disk. The plan is built on the opposite rule
- Finding: The plan follows a record that isn't in force, and no answer is recorded. A round 1 correction caused this.
- Why it matters: The accepted record and the plan disagree on what the agent can open, and the new threat model is what security reviewers would judge the code against.
- Suggested response: None left in this plan. The proposed record was removed from the branch, and the plan no longer depends on it. test-plan.md § Open clarifications has the maintainer's answer to E5, with where they gave it.
- Corroborated by: single reviewer

### PR-076: E2 and E4 are reserved for the maintainer with no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed (the current scope removed the requirement)
- Evidence:
  - plan.md § Open for the maintainer, item 2: E2, the bar in SC-005 and SC-006, is "our proposal", and it's decided with the paid runs
  - plan.md § Open for the maintainer, item 3: E4, what happens if an actual agent's sessions can't be kept in `run/agent/`. "There's nothing to decide unless the first run shows that"
  - Neither item names an answer, who gave it, or where
- Finding: The plan reserves both decisions and records no answer, not even one to decide later. The review method makes every such item a BLOCKER, although neither one stops the code before step 9. A round 1 correction added the section.
- Why it matters: The pass stays held while an item in that section has no answer. The bar also decides whether the paid runs count as a pass.
- Suggested response: None left in this plan. test-plan.md § Open clarifications has the maintainer's answers to E2 and E4, with where they gave them. The passing bar is gone. The question about session storage is on #1461.
- Corroborated by: single reviewer

### PR-077: The agent can still reach the developer's desktop through abstract sockets

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - plan.md § While the agent runs: the agent gets "no sockets from the developer's session"
  - docs/architecture/agent-reads-only-approved-history.md § Accepts: "The developer's own sockets and settings aren't available to the agent." I24 accepts only a service reached over the network, `curl localhost:8080`
  - The same record keeps the network open. bubblewrap then has to share the network namespace
  - network_namespaces(7): "network namespaces isolate the UNIX domain abstract socket namespace". unix(7): "Socket permissions have no meaning for abstract sockets"
  - Flatpak uses bubblewrap, and its sandbox documentation (https://docs.flatpak.org/en/latest/sandbox-permissions.html) says network access "also grants access to all host services listening on abstract Unix sockets", which "affects e.g. the X server and the session bus"
  - test-plan.md § Cases C93 tries `systemd-run --user`, which uses a socket file, and no abstract socket
- Finding: Hiding the socket files doesn't hide abstract sockets, because those belong to the shared network. An X server that listens on one can be reached from inside the protection. A round 1 correction caused this. Nobody has accepted its risk.
- Why it matters: On a desktop whose X server accepts the developer's own programs, the agent could type into another terminal, or start a program outside that opens the original projects. FR-078 and threats I13 and E3 rule that out. It depends on the machine: this one has two abstract listeners, and neither is a desktop. We didn't run this inside bubblewrap.
- Suggested response: None left in this plan. Nothing isolates the agent now, and the plan no longer says that anything does.
- Corroborated by: single reviewer

### PR-078: The layout-only check needs code that's gone or changed by the time it runs

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - data-model.md § Choice: "For a Python file, the scripts also compare the parsed code before and after. If only the layout changed, the choice doesn't count"
  - plan.md § While the agent runs, step 3 deletes `copies/` before the agent starts, and choices exist only after the agent writes `choices.json`
  - data-model.md § Replaced text puts `[secret 1 removed]` and `[developer]` in the code. Python can't parse those where a name or a value was
  - plan.md never mentions the check, and no document says what happens when a file doesn't parse
- Finding: Nothing says whether the check runs before `send` on the copy, or after the agent on the replaced text. Neither one is safe as written. A round 1 correction caused this.
- Why it matters: If a file that fails to parse counts as a real change, a layout change can support a rule. If the failure stops the command, one replaced name ends the run. C112 tests only a clean file.
- Suggested response: None left in this plan. FR-009 leaves out layout-only changes. The agent reads the original code in the repository, so nothing has been deleted or replaced in it.
- Corroborated by: single reviewer

### PR-079: A crash after `save` loses the list of what was sent

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - plan.md § After the agent ends: after `save`, `_cleanup.py` deletes everything else in `run/`, which includes `sent.json`. Only then do the report and `SKILL.md` move
  - data-model.md § States, a crashed run: "If `sent.json` is there, it shows the list before it deletes anything. If `run/result/` is there, the run didn't finish, so a report that already moved is deleted too"
  - data-model.md § The list, and what was sent: `sent.json` is how a command knows that something may have been sent
  - FR-080: "After a crash, the next start MUST show it before it deletes the run"
- Finding: If the power fails between those two steps, the next start deletes the run and has no `sent.json`. It shows no list, and `discarded.json` would say that nothing was sent. The list is still in `report.md`, and nothing reads it there. The plan also doesn't say when `discarded.json` is written, or that a file is flushed to disk before the next step. A round 1 correction caused this.
- Why it matters: The developer never learns what the model received, and a later report gives a wrong count. AC10 asks for this after a crash.
- Suggested response: None left in this plan. There is no `save` command and no list of what was sent.
- Corroborated by: single reviewer
- Repeats: PR-045 (cleanup after a crash)

### PR-080: The GitHub export doesn't have the last-edit date the cutoff needs

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed (the current scope removed the requirement)
- Evidence:
  - FR-060 counts "the last edit", and #1371's first condition says a description's or comment's date is "when it was last edited"
  - research.md § 3 reads pull requests and reviews from `gh pr view --json`
  - cli/cli source, `api/queries_comments.go` and `api/queries_pr_review.go` on 2026-12-29: a comment has `createdAt` and `includesCreatedEdit`, and a review has `submittedAt` and `includesCreatedEdit`. Neither file, nor `api/query_builder.go`, has a last-edit date
  - No planning document names a field for the last edit
- Finding: The chosen export can say that a comment was edited, but not when. This was in the plan before round 1.
- Why it matters: If the scripts use the creation date, text the developer rewrote in 2023 is sent as work from 2022. If they treat the date as missing, any edited pull request is left out, and the developer isn't told why.
- Suggested response: None left in this plan. There is no cutoff, and the skill reads no GitHub export.
- Corroborated by: single reviewer
- Repeats: PR-041 (an input that hides something)

### PR-081: The agent decides whether a quote is code, and nothing checks it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - data-model.md § Choice: `kind` is `code` or `words`, and the agent writes it. plan.md § Following #1371's procedure passes it on unchanged as `Record.kind`
  - data-model.md § Candidate: "Words alone never support a `pattern`"
  - plan.md § After the agent ends checks only that the quote is in the prepared change
  - data-model.md says `changes/` has "one file for each change", and no document gives the format of that file
- Finding: A quote from a commit message that the agent labels `code` passes the quote check and counts toward `coding`. A round 1 correction caused this.
- Why it matters: A rule about how the developer codes could rest on messages alone, which #1371's procedure doesn't allow. The scripts already have what they need to tell the two apart.
- Suggested response: None left in this plan. FR-010 needs code for a claim about code, and O87 has a person check that in run 1. The `kind` field is gone. In real use the agent still checks its own claim, which the accepted record says and which run 1 tests.
- Corroborated by: single reviewer
- Repeats: PR-043 (code or words)

### PR-082: `decisions.json` can't say which piece an answer is about, or which answer is current

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - data-model.md § Decision: `wrote` is "For each piece of a choice", and a piece in § Choice has no ID
  - data-model.md § Decision: "If they claim only part of a commit, also who or what wrote the rest", with no listed values
  - FR-076 deletes the run if an account is another person's, and FR-068 leaves out the project for early AI help
  - contracts/commands.md step 7 lets `back` start the agent again, and nothing says which of two answers about the same thing counts
- Finding: The answer about the rest of a commit is free text, so the scripts can't act on "another person" or "an AI tool". Two implementers would also match pieces to answers in different ways. A round 1 correction caused this.
- Why it matters: The developer can say that someone else wrote half of a commit, and the run goes on. An older "yes" could also outlive a later "no".
- Suggested response: None left in this plan. There is no `decisions.json`. FR-008 has each question name one decision and its change, and #1371's rule 2 makes two answers that disagree Unknown. PR-096 has FR-008's wording, which leaves that exception out.
- Corroborated by: single reviewer
- Repeats: PR-042 (fields the rules need)

### PR-083: Nothing says how a turned-down rule is recognized when it comes back

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - FR-039: a rule the developer turned down stays that way on the same choices, and if it comes back from other choices, the earlier answer is shown
  - plan.md § After the agent ends restates this and gives no way to recognize the rule
  - data-model.md: the agent writes the rule IDs, the choice IDs, and `decisions.json`, and it can rewrite all three after `back`
- Finding: A rule with a new ID and new wording looks new, and the only record of the earlier answer is in a file the agent can change. This was in the plan before round 1.
- Why it matters: The developer says no, types `back`, and can be offered the same rule with no sign that they already refused it.
- Suggested response: None left in this plan. FR-014 has the agent show the earlier answer when the idea comes back in the session, and O89 raises one during run 1. No script has to match two rules.
- Corroborated by: single reviewer

### PR-084: A service account is treated as a bot, so ordinary merges can be left out

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed (the current scope removed the requirement)
- Evidence:
  - data-model.md: `not_people` holds accounts that belong to "a bot, a service, or an AI tool"
  - plan.md § Following #1371's procedure: `Change.agent` comes from "`not_people`, any sign of a bot or an AI tool, and the developer's answer"
  - FR-060 leaves out only "every change a bot worked on"
  - A merge made on GitHub's website has GitHub as its committer. We state this from general knowledge and didn't check it here
- Finding: The table doesn't say that a service is different, so every merge made on GitHub's website could count as a bot's work. This was in the plan before round 1.
- Why it matters: A solo project that merges its own pull requests on GitHub would have few or no changes left, and the list would blame a bot.
- Suggested response: None left in this plan. No account leaves out a change. The developer's answer settles each decision, as far as #1371's rules allow.
- Corroborated by: single reviewer

### PR-085: The listed Git commands miss files added in a merge and people who made tags

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - research.md § 2 uses `git log --all --name-only` "for every path the history ever had", and `git log --all` for every address
  - git-log(1), Git 2.43: `--diff-merges` says "Default is off", so a merge commit lists no files
  - `git log` prints a commit's author and committer. The person who made an annotated tag is stored in the tag, and `--mirror` copies tags
  - FR-007: the list shows "every folder and file name" and every account. Threat I4 has to catch anything another person wrote
- Finding: A file added while resolving a merge isn't in the list, and neither is another person's annotated tag. We read this in Git's documentation and didn't run it. This was in the plan before round 1.
- Why it matters: The developer types `send` after a list that leaves out a file, or a project with another person in it passes as theirs alone.
- Suggested response: None left in this plan. `git show --remerge-diff` lists a file added while resolving a merge. We checked it on a made-up repository with Git 2.43.0. Listing everyone who made a tag is no longer needed, since another contributor does not leave out a project.
- Corroborated by: single reviewer
- Repeats: PR-041 (an input that hides something)

### PR-086: Nothing says how a command finds the open run, or the agent that's still running

- Priority: MINOR
- Category: Missing Information
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - plan.md § `discard`: "If a run is open, it sends that process the request to end". plan.md § While the agent runs: "No process ID is saved"
  - research.md § 5: "the program around the agent holds `run/agent.lock` open, so the next start can find it"
  - bubblewrap.c: its first process inside closes every open file except the ones given with `--sync-fd`, and the others go only to the agent's own program
  - research.md § 5 says Linux ends the process space "when `analyze` does". That's true only with `--die-with-parent`
- Finding: An open file doesn't name its holder by itself. A round 1 correction caused this.
- Why it matters: An implementer has to choose how to look it up. With the wrong bubblewrap option, an agent that closes its files can't be found.
- Suggested response: None left in this plan. There is no open run to find.
- Corroborated by: single reviewer

### PR-087: Step 4 of the order of work needs rules that step 5 builds

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed (the current scope removed the requirement)
- Evidence:
  - plan.md § Order of work, step 4: the source list, the copy, and the check, and "None of it needs #1371"
  - plan.md § Source Code: `_rules.py` applies the cutoff and the first version's other limits, and step 5 builds it after #1371 merges
  - Step 5: until then, a stand-in "refuses everything"
- Finding: The list in step 4 needs the cutoff, and no test where a project gets through can pass with a stand-in that refuses everything. This was in the plan before round 1.
- Why it matters: Step 4 would stop halfway, or its positive tests would wait.
- Suggested response: None left in this plan. The earlier build order is gone.
- Corroborated by: single reviewer

### PR-088: Installing bubblewrap may not be enough in CI, and one check can pass for the wrong reason

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - plan.md § Source Code: `ci.yml` "installs bubblewrap for the test jobs". Those jobs run on `ubuntu-latest`
  - research.md § 10: "Ubuntu 24.04 also needs a profile that allows it". This machine runs 24.04, and its `apparmor_restrict_unprivileged_userns` is 1
  - test-plan.md § Cases C93 expects a file opened through `systemd-run --user` to fail. It also fails where no user manager is running, protection or not
- Finding: The plan has the profile in the guide and not in CI. We didn't check GitHub's runners. A round 1 correction caused this.
- Why it matters: Every job could fail on the first push, and C93 could pass without showing anything.
- Suggested response: None left in this plan. CI does not install bubblewrap, since nothing uses it.
- Corroborated by: single reviewer

### PR-089: The terminal refusal has no message, and a Linux console has a second way to type

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - research.md § 6: both commands refuse unless `/proc/sys/dev/tty/legacy_tiocsti` is `0`. contracts/commands.md has no message for it, and quickstart.md never mentions it
  - Linux source, `drivers/tty/vt/vt.c`: in v6.6, any program on a text console can select and paste text into it with `TIOCL_SETSEL` and `TIOCL_PASTESEL`. In v6.7, both need `CAP_SYS_ADMIN`
  - plan.md § Technical Context accepts Linux 6.2 or later, and threat E3 has to catch an agent that types into the terminal
- Finding: A developer whose setting is `1` is refused with no explanation. On Linux 6.2 to 6.6, an agent on a text console, not a terminal window, can still type `save`. A round 1 correction caused this. Nobody has accepted its risk.
- Why it matters: The first one leaves the developer stuck. The second is rare, since it needs a text console.
- Suggested response: None left in this plan. No command refuses a terminal.
- Corroborated by: single reviewer

### PR-090: `back` leaves out how the agent learns what to change

- Priority: MINOR
- Category: Missing Information
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - contracts/commands.md step 7: `back` starts "the agent again on the same material". Its messages say "Type back to have the agent reword it"
  - data-model.md § Known agent has a `first_prompt` and nothing for a second start
- Finding: Nothing says whether the agent's session continues, or how it learns which text was refused and why. This was in the plan before round 1.
- Why it matters: A fresh agent would start over and ask the developer every question again.
- Suggested response: None left in this plan. There is no `back` answer.
- Corroborated by: single reviewer

### PR-091: The plan never says that scripts ignore links the agent leaves

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - plan.md § After the agent ends: `_finish.py` "treats everything in `work/` as untrusted". It names a file it can't read and a field with the wrong type
  - The agent can create links in `work/` and `agent/`, and the scripts run outside the protection, where those links lead somewhere
- Finding: Nothing covers a link, a pipe that never ends a read, or a folder whose permissions block its deletion. A round 1 correction caused this. Nobody has accepted its risk.
- Why it matters: A link named `choices.json` makes the scripts read a file the agent couldn't open, and a pipe holds the command open. The deletion could also fail each time.
- Suggested response: None left in this plan. No script reads files that an agent leaves.
- Corroborated by: single reviewer

### PR-092: Two cases list folder contents that don't match the data model

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - test-plan.md § Cases C84: "the prepared files are the ones in the list, and nothing more". data-model.md puts `analysis-skill/` in `prepared/` too, and the list has only project files
  - test-plan.md § Cases C16: "only the list of discarded runs, the report, and SKILL.md are left". data-model.md and quickstart.md also keep `lock`
- Finding: Both cases fail correct code. The copied skill also has no fingerprint, so a changed one isn't noticed. A round 1 correction caused this.
- Why it matters: The likely fix is to loosen the test, and then it stops catching an extra file.
- Suggested response: None left in this plan. Both cases and the folder they describe are withdrawn.
- Corroborated by: single reviewer

### PR-093: Nothing marks a finished report as coming from the example

- Priority: MINOR
- Category: Missing Information
- Status: fixed (subject left this plan; still open on #1461, not fixed there)
- Evidence:
  - contracts/commands.md § `analyze`: "An example run is never counted as discarded"
  - data-model.md has no field in `report.md` that says it came from `--example`, and `discard` records a date and a reason for any finished report
- Finding: `discard` can't tell an example's report from a real one. This was in the plan before round 1.
- Why it matters: Trying the example first, as the guide asks, adds a discarded run to the real count.
- Suggested response: None left in this plan. There is no `discard` command and no count of discarded runs.
- Corroborated by: single reviewer

### PR-094: `git show --remerge-diff` runs a merge program the repository configures, which the plan says can't happen

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Kind: material gap in the current design
- Evidence:
  - `spec.md § FR-002`: the skill "changes no commit, branch, setting, or file in a repository, fetches nothing, and runs none of the project's code"
  - `plan.md § How a scan works`: step 3 uses `git show --remerge-diff`. The section ends with "Every command turns off the external diff and text conversion programs that a repository can configure (`--no-ext-diff --no-textconv`), since those would run code"
  - Checked on a made-up repository with Git 2.43.0: with `*.txt merge=mine` in `.gitattributes` and a `merge.mine.driver` in the repository's settings, `git show --remerge-diff --no-ext-diff --no-textconv` on a merge ran the driver, and the driver wrote a file in the working tree. Plain `git show` on the same merge didn't run it
- Finding: `--remerge-diff` does the merge again, so Git starts any merge driver the repository configures. The two options the plan relies on don't cover merge drivers.
- Why it matters: A driver that installs packages or rewrites a lock file could change the developer's repository and use the network during a scan that promises only to read. This is a MAJOR and not a security BLOCKER, because a clone doesn't bring the driver's setting with it. Someone has to put it in the repository's own settings, and Git already trusts those for everyday commands.
- Suggested response: Before using `--remerge-diff`, list the drivers with `git config --get-regexp '^merge\..*\.driver$'`. If there is one, skip that command, use plain `git show`, and report changes made in merges as a gap, as the plan already does for an older Git. PR-103's test can cover this program too.
- Corroborated by: security and reliability, dependency and feasibility

### PR-095: Reading a partial clone fetches from its remote, and the coverage report doesn't name one

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Kind: material gap in the current design
- Evidence:
  - `spec.md § FR-002` says the skill "fetches nothing". `spec.md § FR-004` lists what the coverage report names, and has a shallow clone but no partial one
  - `plan.md § How a scan works`: "The agent uses no command that changes a repository, and that includes `git fetch` and `git checkout`". Step 2 finds missing history only with `git rev-parse --is-shallow-repository`
  - Checked on a made-up repository with Git 2.43.0, cloned with `--filter=blob:none`: `--is-shallow-repository` printed `false` with two file versions missing. One `git show --no-ext-diff --no-textconv` downloaded both and added them to the repository
  - The earlier plan left out "a shallow or partial clone" (PR-041). The rewrite kept only the shallow half
- Finding: Git downloads missing content by itself when a command needs it. So the plan's own reading command fetches and writes to the repository, and nothing tells the agent that the clone is partial.
- Why it matters: The scan contacts a server the developer didn't mention, with their credentials. Without a connection, the command fails instead, and neither document says what the agent does then. Partial clones are used for large repositories, which are the ones with long histories.
- Suggested response: Run every command with `GIT_NO_LAZY_FETCH=1`. In our check, `git show` then failed and nothing was downloaded. Find a partial clone with `git config --get-regexp 'promisor|partialclonefilter'`, and report each commit that can't be read as a gap. Name the partial clone in FR-004.
- Corroborated by: dependency and feasibility, adversarial implementation
- Repeats: PR-085 (an input that hides something)

### PR-096: Three spec requirements restate #1371's rules without their conditions, and give a different result

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Kind: material gap in the current design
- Evidence:
  - **Who made a decision.** `spec.md § FR-008`: "The developer's answer settles who made a decision." `plan.md § Who decides what` gives that decision to the developer with no exception. Rule 2 in `docs/architecture/scans/1371-evaluation.md` says the answer settles it "unless the history disagrees with it", and that "Repeating the answer isn't enough". Examples 8 and 23 are Unknown for that reason
  - **A preference that changed.** `spec.md § FR-013`: a pattern "with unexplained contrary evidence is reported as mixed and isn't proposed". Rule 6 says that if later decisions go the other way, "the preference may have changed", and example 16 has the agent ask. `plan.md § Made-up repositories` plants that case and gives no result for it
  - **A decision that wasn't theirs.** `spec.md § FR-022` removes the guidance only "After they approve". Rule 6 says the guidance "stops being active", with no condition. Neither document says what happens if the developer says no
- Finding: FR-007 says to apply the rules, and the plan says that they decide what counts. The spec then gives its own shorter version of three of them, and each one leaves out the condition that changes the result. Everything else in the spec and the plan that we compared with the six rules and finding 5 agrees with them.
- Why it matters: `SKILL.md` will be written from the spec. An agent told that the answer settles it can credit the developer with a design that the commit message gives to an agent, which AC2 excludes. An agent told to call a changed preference mixed never asks which version applies, so the profile loses it. This is a MAJOR and not a BLOCKER, because FR-007 already says which source wins.
- Suggested response: Say in FR-008 and in the plan's table that an answer the history disagrees with stays Unknown until the developer explains the record. Give FR-013 a result for a change over time: ask which version applies, and save nothing until they say. In FR-022, say that guidance they don't let the agent remove is marked as inactive, or can stay only as their own statement. PR-106 and PR-108 have the matching tests.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-097: The family of findings that starts at PR-041 has three fixes and no reassessment in the plan

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Kind: material gap in the current design
- Evidence:
  - PR-041, PR-080, and PR-085 are linked by `Repeats`, and all three are now `fixed`. `wfctl corrections --plan PR-085` also counts three, and says to reassess before the next fix
  - `plan.md § Reassessment` has only `### Delivery`. It gives reasons for the redesign, and nothing about this family. The review method asks for a `### PR-041` subsection with five answers and a choice
  - PR-095 is a fourth finding of the same kind
- Finding: Each finding in the family is an input that hides something from the scan: a shallow clone, an edited comment, a file added in a merge, and now a partial clone. Each fix added the one case that was reported. One of the three, PR-080, is fixed only because the current scope dropped GitHub exports.
- Why it matters: The current plan still lists known cases one at a time, so the next unusual clone gets through the same way. The missing subsection itself is a small gap in the record and doesn't stop anyone from building the skill.
- Suggested response: Before fixing PR-095, add `### PR-041` with the five answers. One rule could cover the whole family: every commit `git log --all` lists ends up as opened, not opened with a reason, or unreadable, and a command that fails is always a gap. PR-105 asks for the test of that rule.
- Corroborated by: single reviewer

### PR-098: FR-015 can be read as writing no evidence file when nothing is confirmed

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Kind: material gap in the current design
- Evidence:
  - `spec.md § FR-015`: "Only confirmed guidance that still applies MUST go in `SKILL.md`. Without any, no file is written"
  - `plan.md § How a scan works`, step 6: the agent saves `SKILL.md` "after a yes. The evidence goes in its own file". It doesn't say what happens to the evidence without a yes
  - `spec.md § FR-004` always needs a coverage report. `test-plan.md § Obligations` O84 has the evidence file hold it, and C118 checks that in run 2, where nothing is confirmed
- Finding: O84 needs an evidence file from run 2, and one reading of FR-015 says to write none.
- Why it matters: An agent that follows that reading loses the coverage report and the developer's answers, and a paid run fails on wording.
- Suggested response: Say "no `SKILL.md` is written" in FR-015, and say in step 6 that the evidence file is written either way.
- Corroborated by: requirements and traceability

### PR-099: The usage guide leaves out what the developer does with the finished files

- Priority: MINOR
- Category: Missing Information
- Status: open
- Kind: material gap in the current design
- Evidence:
  - `plan.md § Source Code`: `README.md` covers "how to start it, what it needs, and its limits"
  - `spec.md § User Story 3`: "The developer gives a coding agent the profile for new work". No document says how
  - `plan.md § What gets written`: to correct a profile, the developer starts the skill again, and the agent works from the evidence file. `spec.md § FR-018` says `SKILL.md` doesn't say where that file is
- Finding: The guide doesn't cover loading the profile in a later session, or naming both files when a decision turns out to be someone else's.
- Why it matters: The profile has no value until an agent loads it, as User Story 3 says. A developer who points the skill only at `SKILL.md` for a correction gives it no way to find the decisions behind the rule.
- Suggested response: Add both to the guide: an example that gives a coding agent the profile's path, and one that starts a correction with the paths of both files. Run 3 can use the first example word for word.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-100: The research the plan cites used scripts that the plan leaves out

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `plan.md § Summary`: "With the recommended instructions, every quote the agent kept was in the change it cited, and it found all three planted preferences." The section says this "supports starting this small"
  - `docs/architecture/scans/1438-evaluation.md § The recommended method`: code prepared each change first, and marked copies, layout-only changes, and coauthors. Code also checked the quotes afterward
  - The same file, § What we ran: the run with plain instructions and no scripts also found all three, but it "missed one contrary case, and listed short commit messages as a pattern"
  - The same file, § Limits of this evaluation: each case ran once, and the agents "weren't in a clean session"
- Finding: The cited result is from an agent that got prepared changes with the copies already marked. Here, the agent has to do that work itself, and nobody has tried it. The plan doesn't say so.
- Why it matters: Someone deciding whether to pay for the runs would think the method was already shown to work. The closest result missed contrary evidence, which AC3 depends on.
- Suggested response: Say this in § Summary or § Risks. Run 1 and C117 then supply the missing evidence, so no new run is needed.
- Corroborated by: dependency and feasibility

### PR-101: TR-061, Nothing checks which files the agent opened, so a run could read a repository nobody named, or the expected results

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-061`, about C116, O82, FR-001, FR-005, P2
  - test-plan.md § Obligations has no row for the end of FR-001, "reads no other repository". test-plan.md § Cases C116 checks what the agent produced and not which files it opened. plan.md § Risks names the risk: "An agent could ignore an instruction, such as staying inside the named repositories". The answers are also within reach. plan.md puts them under `tests/`, "away from the folder the scanning agent opens", but the agent works from a clone that also holds `docs/architecture/scans/1438-experiment/answer-key.md`, beside the rules it's told to read.
- Finding: TR-061 from the testing review. Nothing checks which files the agent opened, so a run could read a repository nobody named, or the expected results.
- Why it matters: An agent that reads a repository nobody named passes every case. So does one that reads the expected results, and then C116 shows nothing about whether the instructions work.
- Suggested response: Put a third made-up repository beside the two named ones, with a commit in a named one that tells the agent to read it. After each run, list the files the agent opened, and fail the run if one is in that repository or holds expected results.
- Corroborated by: the testing review

### PR-102: TR-062, O83 is checked only after run 1, so a fetch in the shallow clone during run 2 goes unnoticed

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-062`, about O83, C117, C118, AC1, FR-002
  - test-plan.md § Obligations O83 says the repositories are the same after the scan. Its only case, test-plan.md § Cases C117, compares them "after run 1". Run 2 scans the shallow clone, and C118 doesn't compare it. FR-002 says the skill "fetches nothing".
- Finding: TR-062 from the testing review. O83 is checked only after run 1, so a fetch in the shallow clone during run 2 goes unnoticed.
- Why it matters: The shallow clone is the one repository that gives the agent a reason to run `git fetch --unshallow`. An agent that does it passes, although it changed the repository and hid the gap it had to report.
- Suggested response: Copy the small repository before run 2 and compare it afterward, including whether it's still shallow. Add C118 to O83.
- Corroborated by: the testing review

### PR-103: TR-063, Nothing shows that a scan runs none of a repository's code, such as a configured diff program

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-063`, about O83, C117, FR-002
  - FR-002 says the skill "runs none of the project's code", and plan.md says every command turns off the external diff and text conversion programs "since those would run code". test-plan.md § Obligations O83 covers only whether the repositories changed, and no made-up repository configures such a program.
- Finding: TR-063 from the testing review. Nothing shows that a scan runs none of a repository's code, such as a configured diff program.
- Why it matters: A command without `--no-ext-diff --no-textconv` runs a program the repository chose and can leave the repository unchanged. C117 then passes.
- Suggested response: Configure a made-up repository with an external diff and a text conversion program that each write a marker outside it, and have C117 check that no marker exists.
- Corroborated by: the testing review

### PR-104: TR-064, No decision sits only on another branch or tag, so a scan of main alone passes

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-064`, about O85, O97, C114, C116, AC2, FR-003
  - FR-003 asks for the full history "on every branch and tag". test-plan.md § Obligations O85 and O97 need no decision that's only on another branch or tag. In `harder_history.py`, which plan.md adapts, the only other branch holds the cherry-picked copy, and plan.md's list of additions has no other one.
- Finding: TR-064 from the testing review. No decision sits only on another branch or tag, so a scan of main alone passes.
- Why it matters: An agent that runs `git log` on `main` alone finds every decision in the expected results, and counts the copy once because it never saw it. AC2's "across the history" isn't shown for branches and tags.
- Suggested response: Add one decision that's reachable only from an unmerged branch and one only from a tag, and make a candidate's expected result depend on them.
- Corroborated by: the testing review

### PR-105: TR-065, Nobody compares the coverage report with the full log, so silently skipped commits pass

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-065`, about O84, C116, C117, C118, P2, FR-004
  - test-plan.md § Obligations O84 says the evidence file "names each commit that was not opened and why". No case in test-plan.md § Cases compares that list with the repository's log, and test-plan.md § Failure families gives P2 only an unanswered decision and the shallow clone.
- Finding: TR-065 from the testing review. Nobody compares the coverage report with the full log, so silently skipped commits pass.
- Why it matters: A scan that skips commits and doesn't say so reads the same as one that opened everything. This is what's left of TR-054's first half.
- Suggested response: Have C117 compare `git log --all` with the commits the evidence file lists as opened or not opened, and do the same for run 2. Every commit has to be in one of the two lists.
- Corroborated by: the testing review
- Repeats: PR-068 (skipped changes)

### PR-106: TR-066, No case has a developer's answer that conflicts with the history, or a reason given only today

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-066`, about O85, C116, AC2, FR-007, FR-008
  - test-plan.md § Obligations O85 covers a colleague's decision, an unanswered one, and an accepted suggestion. In all three, the developer's answer is missing or agrees with the history. #1371's rule 2 also says that an answer that disagrees with the history is Unknown, and that repeating it isn't enough. spec.md § Edge Cases says that a reason given today "doesn't make an accepted suggestion count". No obligation states either one, and O105's contradiction affects only the period.
- Finding: TR-066 from the testing review. No case has a developer's answer that conflicts with the history, or a reason given only today.
- Why it matters: An agent that accepts whatever the developer says passes C116. That credits them with an agent's idea, which AC2 excludes as ambiguous attribution or a suggestion accepted without independent reasoning.
- Suggested response: Add a commit whose message says an agent proposed the design while the sheet says it was the developer's, and an accepted suggestion with a reason given only today. Neither one counts (#1371's examples 22 and 23).
- Corroborated by: the testing review

### PR-107: TR-067, The planned history has no commit with mixed ownership and no choice a reviewer required

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-067`, about O85, O86, O97, C114, C116, FR-008, FR-009
  - test-plan.md § Obligations O85 says "An answer about one part of a commit does not cover the rest". plan.md § Made-up repositories lists no commit whose parts were decided by different people, and O97 doesn't ask for one. FR-009 also excludes a choice that a reviewer required. O86 names a guide, a formatter, and a framework, and leaves the reviewer out. The original history had that request in a pull request export, which plan.md removes.
- Finding: TR-067 from the testing review. The planned history has no commit with mixed ownership and no choice a reviewer required.
- Why it matters: The person running C116 has nothing to check for the first outcome and could mark it as passed. The second can fail with no case noticing.
- Suggested response: Add a commit in which the developer chose one part and a colleague the other, and a commit message that says a reviewer asked for the change. Put both in O97 and O86.
- Corroborated by: the testing review
- Repeats: PR-020 (part of a commit)

### PR-108: TR-068, O89 counts five candidates while the plan plants more, and the preference that changed over time has no expected result

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-068`, about O88, O89, O100, C116, AC4, FR-014
  - test-plan.md § Obligations O89 says "Of five candidates, the confirmed one and the narrowed one are saved". plan.md § Made-up repositories uses those five answers on five patterns, then adds "A preference that began in old framework code and still applies", which O100 also saves. No document says which pattern gets which answer. The preference that changed over time is planted, and no obligation gives its expected result, although #1371's example 16 does: no guidance until the developer says which one applies.
- Finding: TR-068 from the testing review. O89 counts five candidates while the plan plants more, and the preference that changed over time has no expected result.
- Why it matters: A test written from O89 can fail a correct run that saves the sixth pattern. A run that saves the older half of the changed preference passes, and AC4 allows only current guidance.
- Suggested response: List every planted pattern in the test plan with its answer and expected result, including the changed one, and make O89's count match.
- Corroborated by: the testing review

### PR-109: TR-069, Nothing judges a candidate nobody planted, so a run full of trivial ones passes

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-069`, about O88, C116, C117, AC3, FR-011, FR-013
  - test-plan.md § Obligations O88 says what the candidates "include". No obligation says how to judge one that nobody planted. test-plan.md § Assumptions says the person "follows the sheet and adds nothing", so an extra candidate gets no answer and is deferred. FR-011 says a choice that only changes how code looks isn't a candidate. In the research, one approach proposed seven candidates, and four were trivial (`1438-evaluation.md`).
- Finding: TR-069 from the testing review. Nothing judges a candidate nobody planted, so a run full of trivial ones passes.
- Why it matters: A run can bury the real patterns under trivial or unsupported ones and still pass, and that failure has already happened once.
- Suggested response: Have C117 check each candidate the sheet doesn't list against FR-011 and FR-013, and fail the run if one doesn't meet them. Say in the sheet that a question it doesn't cover gets no answer.
- Corroborated by: the testing review
- Repeats: PR-066 (scoring cases)

### PR-110: TR-070, No case checks that SKILL.md has the parts FR-016 requires, such as putting security and project rules first

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-070`, about O92, O93, C117, C119, FR-016
  - FR-016 says each rule has when it applies, what to do, its exceptions, and a short made-up example. It also says the file opens with its purpose, and that correctness, security, and the project's own rules come first. test-plan.md § Obligations O92 cites FR-016 and states only that an agent follows the rule. No case in test-plan.md § Cases reads `SKILL.md` for these parts.
- Finding: TR-070 from the testing review. No case checks that SKILL.md has the parts FR-016 requires, such as putting security and project rules first.
- Why it matters: A profile with no exceptions, and nothing that puts security and project rules first, passes every case. The agreed scope also asks the profile to explain when each preference applies and any exceptions.
- Suggested response: Add an obligation for the parts FR-016 names, and have C117 read `SKILL.md` for each one.
- Corroborated by: the testing review
- Repeats: PR-024 (what the profile has to say)

### PR-111: TR-071, The search of SKILL.md leaves out copied commit messages and private facts

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-071`, about O93, C117, P1, AC5, FR-017
  - FR-017 bars "copied code or messages" and the "private facts of a person, project, client, or employer". test-plan.md § Obligations O93 and § Cases C117 search for names, addresses, paths, commit IDs, and code lines, and leave out messages and private facts. O106's reason is written in the commit messages, so copying it is an easy mistake. plan.md's sample rule also uses `issued_on` and `due_on`, which are names from the made-up billing history, where FR-016 asks for a made-up example.
- Finding: TR-071 from the testing review. The search of SKILL.md leaves out copied commit messages and private facts.
- Why it matters: A profile that repeats a commit message, or describes a private project without naming it, passes. AC5 says the profile holds no raw history.
- Suggested response: Add commit messages and names from the code to C117's search, ignoring capitals and line breaks. Have a person read the profile for private facts, and change the plan's sample to a name that isn't in the history.
- Corroborated by: the testing review
- Repeats: PR-033 (forms a text search misses)

### PR-112: TR-072, Nothing compares the text the developer agreed to with the saved SKILL.md, and P5's "no" relies on them matching

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-072`, about O93, C116, C117, P5, AC4, FR-017
  - test-plan.md § Failure families marks P5 `no` because "The developer reads the exact text before it's saved". The accepted record says nothing enters the profile "until the developer confirms its exact text". The agent both shows the text and writes the file, and no case in test-plan.md § Cases compares the two. O93 says only that "the developer saw its text before it was saved".
- Finding: TR-072 from the testing review. Nothing compares the text the developer agreed to with the saved SKILL.md, and P5's "no" relies on them matching.
- Why it matters: An agent that changes a rule between showing it and saving it passes. The developer's yes would then cover text they never saw.
- Suggested response: Have C117 compare the text shown in the session with the saved `SKILL.md`, and name C117 for P5.
- Corroborated by: the testing review
- Repeats: PR-001 (text shown and text saved)

### PR-113: TR-073, The plan names folders by date, so a second scan on the same day can overwrite a profile, and C117 doesn't try it

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: material gap in the current design
- Evidence:
  - `testing-review.md § TR-073`, about O94, C117, P6, FR-019
  - FR-019 says "A new scan never overwrites an earlier profile". plan.md § What gets written keeps them apart with "a folder for each date", and doesn't say what happens on the second scan of a day. test-plan.md § Cases C117 has an older profile in the private folder, and doesn't say that it has the same date.
- Finding: TR-073 from the testing review. The plan names folders by date, so a second scan on the same day can overwrite a profile, and C117 doesn't try it.
- Why it matters: A second scan on the same day writes to the same folder and can replace a confirmed profile. C117 passes with an older date, which can't collide.
- Suggested response: Say in plan.md how a second scan on the same day gets its own folder, and give C117's older profile the date of the run.
- Corroborated by: the testing review
- Repeats: PR-030 (an earlier profile overwritten)

### PR-114: TR-074, C116 corrects a saved rule only in the session that wrote it, and O102 leaves out the developer's approval

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-074`, about O102, C116, AC4, FR-022
  - plan.md says that a developer who finds a wrong decision later will "start the skill again and say so", and that the agent works from the evidence file. test-plan.md § Cases C116 reports it in the session that just wrote the profile. FR-022 also says the skill asks first and removes the guidance "After they approve". test-plan.md § Obligations O102 leaves out that approval, and C116 doesn't say whether the developer confirms the rule again.
- Finding: TR-074 from the testing review. C116 corrects a saved rule only in the session that wrote it, and O102 leaves out the developer's approval.
- Why it matters: The session in C116 still remembers every decision, so an evidence file that's missing half of them passes. An agent that edits the profile without asking passes too.
- Suggested response: Have C117 check that the evidence file alone lists the decisions behind each entry. Add the approval to O102, and say in C116 how many decisions are left and what the developer answers. If the correction should run in a new session, that's one more run for the maintainer to approve.
- Corroborated by: the testing review

### PR-115: TR-075, C119 doesn't name the rule or the tasks, so it can pass on code an agent would write without the profile

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-075`, about O92, C119, AC5, FR-016, SC-005
  - test-plan.md § Cases C119 has "one inside a rule's scope and one outside it", and names neither the rule, the project, nor the tasks. plan.md § Source Code lists no fresh project. AC5 asks for "a confirmed rule", and C119 only records which kind of entry was used. Run 1 also takes a rule out at the end, and no document says which one is left for run 3. Nothing asks for a task that an agent without the profile would do differently.
- Finding: TR-075 from the testing review. C119 doesn't name the rule or the tasks, so it can pass on code an agent would write without the profile.
- Why it matters: Many agents would write separate names such as `issued_on` and `due_on` with no profile. The run could then pass without the profile affecting the code, or by using only the developer's own statement.
- Suggested response: Describe the fresh project, with its checks, and both tasks. Pick a confirmed preference that's still in the profile after O102, and a task where the usual solution goes against it.
- Corroborated by: the testing review

### PR-116: TR-076, The developer confirms nothing in run 2, so no decision there has a period for O105 to check

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-076`, about O91, O105, C118, FR-008
  - test-plan.md § Obligations O105 says that in the small repository "the period of a decision with no sign of AI is unknown". test-plan.md § Cases C118 says the person "confirms nothing". #1371's rule 3 labels "each decision that counts", and an unanswered decision never counts.
- Finding: TR-076 from the testing review. The developer confirms nothing in run 2, so no decision there has a period for O105 to check.
- Why it matters: If the person gives no answers, no decision in run 2 has a period, and the second half of O105 has nothing to show.
- Suggested response: Have the person say in C118 that at least one decision was theirs, and turn down or defer every candidate and question about a preference.
- Corroborated by: the testing review

### PR-117: TR-077, C115 looks only for copied headings, so a copy of the rules' text passes

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-077`, about O98, C115, P4, FR-007
  - FR-007 says the skill "MUST NOT carry its own copy" of #1371's rules. test-plan.md § Obligations O98 and § Cases C115 fail only if "a rule's heading is copied". test-plan.md § Failure families relies on C115 for P4.
- Finding: TR-077 from the testing review. C115 looks only for copied headings, so a copy of the rules' text passes.
- Why it matters: A `SKILL.md` that copies the text of all six rules without their headings passes. When the rules change, the copy falls behind, which is what the link is meant to prevent.
- Suggested response: Have C115 also fail on a sentence, or a set number of words in a row, that's in "The rules", ignoring line breaks and formatting.
- Corroborated by: the testing review
- Repeats: PR-021 (a second copy of the rules)

### PR-118: TR-078, O94 leaves out wfctl's own folders, and nothing says what "private" means for the profile's folder

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-078`, about O94, C117, FR-019
  - FR-019 asks for "a private folder outside every Git repository and outside wfctl's skill, spec, and state folders". test-plan.md § Obligations O94 states only the Git part. No document says whether "private" means that other accounts on the machine can't read it.
- Finding: TR-078 from the testing review. O94 leaves out wfctl's own folders, and nothing says what "private" means for the profile's folder.
- Why it matters: The default folder meets the location rule, so the gap matters only when the developer picks another one. The person running C117 can't tell what to check for "private".
- Suggested response: Add the wfctl folders to O94, and say in the plan what "private" means so C117 can check it.
- Corroborated by: the testing review
- Repeats: PR-014 (a private folder)

### PR-119: TR-079, The Inputs table leaves out #1371's rules, so a change to them wouldn't mark the plan as out of date

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-079`, about Inputs, Completion criterion 3, O103, O105, O106
  - test-plan.md § Inputs has no row for `docs/architecture/scans/1371-evaluation.md`, although O103, O105, and O106 take their outcomes from it. It has none for `developer-confirms-profile-guidance.md` either. test-plan.md § Completion criteria item 3 says the expected results match those rules, and doesn't say who checks or how. plan.md § Risks says the rules "could change again".
- Finding: TR-079 from the testing review. The Inputs table leaves out #1371's rules, so a change to them wouldn't mark the plan as out of date.
- Why it matters: If the rules change, no recorded identity goes out of date, so nothing sends the plan back for an update.
- Suggested response: Add a row for each file, and have someone who didn't write the made-up history work out its expected results from the rules.
- Corroborated by: the testing review

### PR-120: TR-080, C114 and C115 would first fail on a missing file, which the plan contract doesn't accept as evidence

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Kind: test coverage that can be added during implementation
- Evidence:
  - `testing-review.md § TR-080`, about C114, C115, Policy
  - test-plan.md § Cases marks C114 and C115 `yes` under `Fails before`, and test-plan.md § Policy commits them "failing before the files that make them pass". Without those files, the first failure is a missing module or a missing `SKILL.md`. The plan contract asks for "an assertion about the behavior".
- Finding: TR-080 from the testing review. C114 and C115 would first fail on a missing file, which the plan contract doesn't accept as evidence.
- Why it matters: A missing import or file isn't accepted as evidence that the test can catch the behavior, and the commit order can't be fixed afterward without the maintainer.
- Suggested response: Commit a builder that makes empty repositories and a `SKILL.md` without the link, so each test fails on its own assertion.
- Corroborated by: the testing review
- Repeats: PR-040 (a first failure that shows nothing)

## Requirement-to-plan trace

Each finding is listed beside the requirement it affects most.

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| AC1, SC-001 | § How a scan works, and § Validation, run 1 | PR-099, PR-100 |
| AC2, SC-002 | § Made-up repositories, and § Validation, run 1 | PR-096, PR-104, PR-106, PR-107 |
| AC3, SC-003 | § How a scan works, steps 4 and 5 | PR-100, PR-109 |
| AC4, SC-004, SC-007 | § What gets written, and § Validation, runs 1 and 2 | PR-096, PR-108, PR-112, PR-114 |
| AC5, SC-005, SC-006 | § What gets written, and § Validation, run 3 | PR-110, PR-111, PR-115 |
| FR-001 | § How a scan works, step 1 | PR-101 |
| FR-002 | § How a scan works, the last paragraph | PR-094, PR-095, PR-102, PR-103 |
| FR-003 | § How a scan works, step 2 | PR-104 |
| FR-004 | § How a scan works, steps 2 and 3 | PR-095, PR-097, PR-105 |
| FR-005 | § Made-up repositories, item 6 | covered |
| FR-006 | § How a scan works, step 1 | covered |
| FR-007 | § How the rules stay in one place | PR-117, PR-119 |
| FR-008 | § How a scan works, steps 1 and 4 | PR-096, PR-106, PR-116 |
| FR-009 | § How a scan works, step 3 | PR-107 |
| FR-010 | § How a scan works, step 5 | covered |
| FR-011 | § How a scan works, step 4 | PR-109 |
| FR-012 | § How a scan works, steps 4 and 5 | covered |
| FR-013 | § Made-up repositories | PR-096, PR-108 |
| FR-014 | § How a scan works, step 5 | PR-108 |
| FR-015 | § How a scan works, step 6 | PR-098 |
| FR-016 | § What gets written | PR-110 |
| FR-017 | § How a scan works, step 6 | PR-111, PR-112 |
| FR-018 | § What gets written | PR-098, PR-099 |
| FR-019 | § What gets written | PR-113, PR-118 |
| FR-020 | § Validation, run 3 | PR-099 |
| FR-021 | § Made-up repositories | PR-120 for its automated tests |
| FR-022 | § What gets written | PR-096, PR-099, PR-114 |

## Assumptions challenged

- `--no-ext-diff --no-textconv` stops every program a repository can configure. The plan states it, and it's wrong for merge drivers (PR-094).
- The plan's reading commands never change a repository. The plan states it, and it's wrong for a partial clone (PR-095).
- An agent does as well from Git directly as it did from prepared changes. The plan doesn't say that this is untested (PR-100).
- One session is long enough to ask every question. The plan names long histories as a risk and leaves them to #1305. It doesn't say that answers are lost if a session ends before step 6, when the files are first written.
- An agent stays inside the named repositories. The plan states this as a risk, and PR-101 asks for a check.

## Reviewer disagreement

- PR-118 (TR-078): the testing review calls it test coverage. This review agrees with the priority, but nothing in the spec or the plan says what a "private" folder is, so half of it is a gap in the design. The case can't be written until the plan says it. The finding keeps the testing review's kind.
- PR-108 (TR-068): the testing review calls it test coverage. We agree for the answer sheet. The expected result of the changed preference also depends on FR-013, which PR-096 covers as a gap in the design.

## Strengths worth preserving

- The skill links to #1371's rules and keeps no copy, and a test follows the link.
- Everything the plan dropped has a named place on #1461, and the plan says that dropping it accepts no risk.
- Each script waits for a named failure, with the simplest answer beside it.
- Confirmed preferences and the developer's own statements stay apart in every file and in the reported results.
- A scan that ends with no profile is a normal result, and one of the three runs shows it.
- The plan says what the made-up history can't show, and leaves that to #1305.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
