# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 563408c2e65b7cdd09eb419cbe7d3254ad3b8849 | technical strategy |
| spec.md | 75f40c45847fa1aced8625b40959d6464d959937 | requirements |
| design.md | b3688358fafa01e47a6fd877b45221ebcb30cd4c | design-record index |
| research.md | 04e4d5e1a566b6d8d632f376b291c2a016c89f18 | planning evidence |
| data-model.md | 1b98f411a7fdc781b47578006f41af02ff26b9a0 | planning evidence |
| quickstart.md | 34238d22c7d42dc99bbc5379ac4e5e40d26ff9b5 | planning evidence |
| contracts/commands.md | 20aaef56e32a82a520eac0d5ebb765b53d8f7136 | contract |
| contracts/validation.md | ed8c209e0c5d4dc524e93a980218a493c076bb5c | contract |
| agreed-scope.md | fd9519929c0fa299b89a6f1b138c747c7e64db76 | agreed scope |
| test-plan.md (planned part) | 7b45b6d99dd1aa95c7184440aaaac7f828310e05 | test plan |
| testing-review.md | 62be20ccb70456bb6801a3fab8ff21bd76a656bc | testing review |
| correction-strategy.md | 3ebf06155032312fb67b70c35b5bfb085026f726 | the author's account of the corrections |
| docs/architecture/agent-reads-only-approved-history.md | 0dc1bd7193039b1fdbae7de0c37585c82cad7c92 | proposed design record |
| docs/architecture/history-use-follows-permission.md | 32da5d39aafff90e22fcbaf770a90a6a1261c5f2 | accepted design record |
| docs/architecture/developer-approves-saved-guidance.md | 457eb4e3c5efa0fcf88bd9c55efe57083cfa6e03 | accepted design record |
| docs/architecture/design/1438-history-analysis-own-folder.md | 4b09a00cb8d35f0c6998ea2d9883c7dbff59a72b | level-3 design record |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f | research evaluation |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| .specify/memory/constitution.md | absent | constitution |

## Review scope

- Base: the earlier plan copy matched the earlier report's plan.md row. Every input changed since then except the two accepted records and the evaluation, and the new permissions record didn't exist yet
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification, risk and recovery, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since the feature sends private content to a model, limits what an agent can open, and deletes data
- Read at commit `ba5eee4a`, so not in the table: `docs/architecture/scans/1304-evaluation.md` for #1371's procedure, and `docs/architecture/scans/1371-evidence-rules/evidence_rules.py` for its script
- Compared by identity and not read again: `history-use-follows-permission.md` and `1438-evaluation.md`. `testing-policy.md` was compared by identity only
- Existing code inspected: `.github/workflows/ci.yml` and `.github/scripts/changed_tests.py`
- Checks run: `wfctl scope check` reports that the scope matches and that 11 of 11 agreed criteria have an obligation
- bubblewrap isn't installed here, and nothing about it was run. Claims about it were checked against its source and manual on its main branch, Linux's manual pages and source, and Flatpak's documentation
- Claims about `gh` were checked against its source, and the ones about Git against its manual. The permission check refused a small made-up Git repository and a Python parsing test, so PR-078 and PR-085 rest on reading
- Clarification markers: `spec.md` and `plan.md` have none
- Design records: 1 listed in `design.md`, `docs/architecture/design/1438-history-analysis-own-folder.md`
- A fixed finding keeps its evidence from round 1, which quotes the text as it was then. Its suggested response says what fixed it
- `Repeats` families: none has three fixed findings, so the plan needs no reassessment
- Reviewers: the lenses above, run in sequence by one agent. The testing review was done separately, and its 20 open findings are carried here

## Summary

BLOCKER: 5
MAJOR: 24
MINOR: 10

All 54 findings from round 1 are fixed. The testing review raised 20 of the open ones, and the other 19 are from this review.

The BLOCKERs are:

1. The new permissions record hasn't been accepted, and two more items in the plan have no recorded answer (PR-075 and PR-076).
2. The agent can still reach some of the developer's desktop programs, although the plan and the record say it can't (PR-077).
3. No case refuses a project the developer marked as a client's (PR-055).
4. A case sets a rule for a damaged file that nobody decided (PR-056).

The MAJOR findings from this review fall into three groups:

1. The corrections put steps in an order that loses something: the layout check and the sent list (PR-078 and PR-079).
2. The inputs from GitHub and Git leave out things the rules need, and a service counts as a bot (PR-080, PR-084, and PR-085).
3. The agent's files still can't carry some answers, or are trusted where the scripts could check (PR-081, PR-082, and PR-083). Round 1 found gaps in the same files, so check every field against the rule that reads it, instead of fixing these three alone.

PR-056, PR-075, and PR-076 wait on the maintainer.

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
- Suggested response: None left. C72 now changes `candidates.json` and `decisions.json` between the display and `save`, and both files still hold what was shown. O39 cites T5.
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
- Suggested response: None left. C73 now types an empty line and another word at `send` and at `save`, and `run/prepared/` doesn't exist until `send`. O4 cites SC-002.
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
- Suggested response: None left. C74 now scores a correct candidate, a wrong interpretation, a miss, and a candidate that matches nothing, in the contract's order. PR-066 has the narrower gap that's left.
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
- Suggested response: None left. Policy and completion criterion 4 now name `uv run wfctl check config`.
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
- Suggested response: None left. The maintainer's answer to PR-005 is under `Open clarifications`, and FR-060 now states it. C15 has a date that is in 2023 only in UTC, and one that is in 2023 only by its offset.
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
- Suggested response: None left. C67 now covers `not sure` and no answer on where the rule came from.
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
- Suggested response: None left. C75 now checks the changes for and against a candidate, with every field FR-027 names.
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
- Suggested response: None left. C76 now has one statement of each kind, each with only its own label.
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
- Suggested response: None left. C77 now has ten questions and eleven, each with its date, choice, and alternative.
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
- Suggested response: None left. C78 now checks the saved report for a denied project, one left out for AI help, and the number of changes left out for each reason.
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
- Suggested response: None left. O4 and C3 now name the three required permissions. O75 and C80 show that a blank `publication` is accepted and that the scripts open no network connection.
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
- Suggested response: None left. C18 now runs once for each of the four stop notes, which include an ended permission and a deletion request.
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
- Suggested response: None left. O74 and C81 now cover a review whose code isn't in the project.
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
- Suggested response: None left. O76 and C82 now cover the folder's permissions, its location in the report, and the backup line.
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
- Suggested response: None left. C6 now has the size, the counts by project, and the license headers. C83 keeps planted issue text out of the list and the prepared material.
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
- Suggested response: None left. O72 and C84 now compare the prepared files with the list, and P4 names C84.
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
- Suggested response: None left. C2, C3, C4, and C99 now include a listed fork.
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
- Suggested response: None left. C5 now covers "not sure" and a blank answer about whose an account is.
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
- Suggested response: None left. C68 now has a sign with no date, and a sign only on work from 2023 or later that leaves out nothing else.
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
- Suggested response: None left. C85 now has a developer who claims one function of a commit, and C38 checks that the instructions ask who wrote the rest.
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
- Suggested response: None left. C86 now runs the record's swap test, and O31 cites the record's Verification section.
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
- Suggested response: None left. C71 now turns off each of the three limits in `_rules.py`.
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
- Suggested response: None left. C51 now checks the explanations the agent wrote itself, and C66 checks only the format.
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
- Suggested response: None left. C52 now runs the project's checks and compares the shared files. C87 checks the opening lines of `SKILL.md`.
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
- Suggested response: None left. contracts/validation.md now lists nine runs with their cases, E1 gives the same total, and the two runs on the earlier histories are gone.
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
- Suggested response: None left. O73 and C88 now show one private project reaching `send`.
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
- Suggested response: None left. C45 now has a commit message that says "Confirmed preference", and O41 cites S2.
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
- Suggested response: None left. C69 now refuses a description that explains a rule the developer turned down, even if it also explains a saved one.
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
- Suggested response: None left. C89 now shows the earlier rejection, and O29 states it.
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
- Suggested response: None left. C32 now refuses when only a `SKILL.md` is there.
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
- Suggested response: None left. C55 now has a folder with only settings and temporary files, and P3 names it.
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
- Suggested response: None left. The operating system now makes the prepared material read only for the agent. C91 tries to change it, C90 deletes a run whose material changed, and P5 names both.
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
- Suggested response: None left. C30 now has other line breaks, spacing, punctuation, and capitals, and seven words that are saved.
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
- Suggested response: None left. The plan no longer saves a process ID. C22 and C106 check that an unrelated program keeps running.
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
- Suggested response: None left. The plan no longer has `state.json`. C106 and C110 now cover damaged files, and P10 names both.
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
- Suggested response: None left. The maintainer limited the first version to Linux in FR-083. P8 now names C101, which refuses elsewhere.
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
- Suggested response: None left. research.md § 8 dropped the optional `difftastic` check, so no check can be skipped. The developer is asked instead, and C37 covers a sign they haven't explained.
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
- Suggested response: None left. C111 now refuses a Gerrit export outside the example.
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
- Suggested response: None left. O57 and O15 now cite SC-008, and O60 cites SC-009.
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
- Suggested response: None left. The wheel test is now C79, with a blank `Fails before`.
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
- Suggested response: None left. FR-082, plan.md § Before `send`, and research.md § 2 and § 3 now leave out a shallow or partial clone, a copy with missing objects, and a project with a missing export. C99 and C100 test them.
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
- Suggested response: None left. data-model.md § Choice now has a field for each label, with the value a missing one gets, and plan.md § Following #1371's procedure maps them.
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
- Suggested response: None left. data-model.md now ties `pattern` to the `coding` result and `reasoning` to `judgment`, and C103 tests both.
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
- Suggested response: None left. data-model.md now has `ai_helped` in `decisions.json` and four stop words, and contracts/commands.md has a message for each.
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
- Suggested response: None left. Both commands now take `lock` before any cleanup, and the file is outside `run/`. C31 tests a second start.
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
- Suggested response: None left. data-model.md § Known agent now defines an entry with its evidence, and plan.md § Order of work, step 10 adds it in a reviewed commit.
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
- Suggested response: None left. Each agent entry now has a `first_prompt` that names the skill, and C105 tests that a stand-in receives it.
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
- Suggested response: None left. contracts/validation.md now lists nine runs in order, without the two on the earlier histories.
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
- Suggested response: None left. data-model.md § Replaced text and research.md § 11 now give an approach for both rules.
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
- Suggested response: None left. The scenario now has the report describe the reason in plain words, with the commit ID.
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
- Suggested response: None left. The check was dropped, and the names are replaced before anything is sent.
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
- Suggested response: None left. The messages for an account and for a removed string now include the list and the new sources.toml.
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
- Suggested response: None left. plan.md § Source Code now changes `.github/scripts/changed_tests.py` for the new folder. PR-069 covers its missing obligation.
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
- Suggested response: None left. design.md now lists the current state of each record.
- Corroborated by: requirements and traceability

### PR-055: TR-041, No case gives a disqualifying answer about ownership or client material

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-041`, about O4, C3, FR-006, agent-reads-only-approved-history.md threat I3
  - test-plan.md § Cases C3 refuses a project for "each missing permission" and "each missing answer". It never gives the answer `yes` to `client_material`, or an owner other than `me`. test-plan.md § Obligations O4 adds only "not sure". Threat I3 gives the exact value to catch, `client_material = "yes"`, and User Story 2 scenario 3 opens with "a project that holds client or employer material". C4 and C68 test a disqualifying answer for the other two questions, and nothing does for these two.
- Finding: TR-041 from the testing review. No case gives a disqualifying answer about ownership or client material.
- Why it matters: Code that checks only whether the field is filled in refuses a blank answer and passes C3. It then sends a project the developer marked as a client's, and content sent to a model can't be taken back.
- Suggested response: Have C3 also set `client_material` to `yes` and to `not sure`, and `owner` to anything but `me`, and check that the project and its fork are refused before the copy. This gap was in the plan before round 1.
- Corroborated by: the testing review

### PR-056: TR-042, C110 tests a rule for a damaged `discarded.json` that nobody decided

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-042`, about O80, C110
  - test-plan.md § Cases C110 says "a malformed `discarded.json` is reported and never overwritten". No source states that. data-model.md says what the file holds and nothing about a damaged one, and contracts/commands.md has no message for it. FR-018 says the analysis skill keeps the date and the kind of reason for each discarded run, and that the next list and report say how many there were.
- Finding: TR-042 from the testing review. C110 tests a rule for a damaged `discarded.json` that nobody decided.
- Why it matters: The test would set a behavior nobody decided. It also conflicts with FR-018, because the next discarded run can't be recorded in a file that's never overwritten.
- Suggested response: Take the clause out of C110 and escalate it, or cite the source once there is one. The question is what the commands do with a damaged `discarded.json`, including where the next discarded run is recorded. A correction added this case.
- Corroborated by: the testing review
- Decides: maintainer
- Waits on: the maintainer

### PR-057: TR-043, C96 and C27 miss four ways a run can be deleted after `send`

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-043`, about O69, O23, C96, C27, AC10, FR-080, FR-022
  - AC10 asks for "a test for each way a run can be discarded". test-plan.md § Cases C96 lists the stop notes, Ctrl-C, a request to end, lost evidence, a missing session, `discard` on a finished run, and `kill -9`. The plan has four more after `send`: material that changed (C84, C90), protection that fails before the agent starts (C94), a deletion that fails after `save` (C17), and `discard` on an open run (C25). None of those cases mentions the sent list. C27 leaves out the first two as well, although contracts/commands.md says "every deletion" prints what can't be removed, except after a stop, a crash, or lost evidence.
- Finding: TR-043 from the testing review. C96 and C27 miss four ways a run can be deleted after `send`.
- Why it matters: One of these paths can delete the run and never tell the developer what the model received. The part of AC10 nothing shows is these four ways. The list is also wrong in the other direction if it's printed when the protection fails, since commands.md says `Nothing was sent` there.
- Suggested response: List every way a run can be deleted in one table, with whether the sent list is shown, whether the list of what can't be removed is shown, and the kind of reason recorded. Run C96 and C27 over every row. data-model.md needs a kind of reason for changed material, failed protection, and a missing session first. C96 was added by the corrections.
- Corroborated by: the testing review

### PR-058: TR-044, C102 expects one result for fields that have several

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-044`, about O31, C102
  - test-plan.md § Cases C102 removes "each field of the choice" one at a time and says "The choice never counts". data-model.md § Choice gives other results for four of those fields. A missing `problem`, `picked`, or `passed_over` is "Unknown in the report" and has no script label. A missing `kind` is read as `words`, which still counts toward judgment, as C103 says.
- Finding: TR-044 from the testing review. C102 expects one result for fields that have several.
- Why it matters: A test written from C102 fails code that follows data-model.md. The likely fix is to change the code or weaken the test until they agree, with no decision on which is right.
- Suggested response: Give C102 the expected result for each field from data-model.md: dropped, counts toward nothing, or counts toward judgment only. A correction added this case.
- Corroborated by: the testing review

### PR-059: TR-045, The test plan doesn't say which cases need bubblewrap

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-045`, about O65, O66, C1, C18, C20, C22, C94, C96, Assumptions
  - test-plan.md § Assumptions says "C91, C92, and C93 need bubblewrap", and only those three are skipped without it. O66 says "No setting turns it off", and C94 says `analyze` refuses without bubblewrap, with no exception for the example. So every case that runs `analyze` past its first check needs bubblewrap too, such as C1, C18, C20, C22, and C96. The plan doesn't say so, or say that they use a replacement.
- Finding: TR-045 from the testing review. The test plan doesn't say which cases need bubblewrap.
- Why it matters: If the tests replace the protection, the cleanup and signal cases never run with the real one, which changes how the agent gets signals and how it ends. If they don't, those cases can't run where bubblewrap is missing, and the rule against counting a skipped test covers only three of them.
- Suggested response: Say which cases use bubblewrap and which use a replacement, and how a test replaces it without adding a setting. Run at least C18, C20, C22, and C96 with bubblewrap, and put every case that needs it under the skip rule. The corrections caused this when they added the protection.
- Corroborated by: the testing review

### PR-060: TR-046, No case checks that the instructions tell the agent to write a stop note

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-046`, about O17, O34, O58, O59, C38, FR-021, FR-068, FR-070
  - FR-021 says that if the agent finds private content, isn't sure, or is told that a permission ended, "it MUST write a stop note". test-plan.md § Cases C38 lists what the instructions must ask, and leaves out the stop note, recording early AI help, whether a rule still holds, and where it came from. C18, C62, and C104 start from a note or an answer that a stand-in already wrote. No walkthrough checks it either.
- Finding: TR-046 from the testing review. No case checks that the instructions tell the agent to write a stop note.
- Why it matters: The instructions can leave out all four and every case passes. The scripts then wait for a stop note that no agent was told to write.
- Suggested response: Add to C38 the four stop words and when to use each, that "not sure" is enough, that the note quotes nothing, recording `ai_helped`, and the two questions FR-070 names. C38 was extended in the corrections, only for FR-024 and FR-028.
- Corroborated by: the testing review

### PR-061: TR-047, C45 has no quote cited to the wrong change

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-047`, about O41, C45, developer-approves-saved-guidance.md threat T2, FR-038
  - FR-038 refuses a rule "if a quote isn't in the change it cites", and T2 is "A quote that isn't in the change it cites". The record also names "an agent that invents or misplaces a quote". test-plan.md § Cases C45 has only "a made-up quote", which isn't in any change.
- Finding: TR-047 from the testing review. C45 has no quote cited to the wrong change.
- Why it matters: Code that searches all the prepared material passes C45, and accepts a real quote cited to the wrong change. A rule can then rest on evidence that its cited change doesn't show.
- Suggested response: Add to C45 a quote that is in one change and cited to another. This gap was in the plan before round 1. The corrections added T2 to O41 without a case for it.
- Corroborated by: the testing review

### PR-062: TR-048, C26 leaves out whether anything was sent

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-048`, about O22, C26, FR-018
  - test-plan.md § Obligations O22 says "A discarded run leaves only a date and a kind of reason", and C26 says the same. FR-018 says "the date and the kind of reason, including whether anything had been sent". The permissions record and data-model.md also keep whether anything was sent.
- Finding: TR-048 from the testing review. C26 leaves out whether anything was sent.
- Why it matters: A test that allows only two fields fails correct code, and one that checks for those two passes code that never records whether anything was sent. The next report then can't say it.
- Suggested response: Add whether anything was sent to O22, and have C26 check it for a run deleted before `send` and one deleted after. This gap was in the plan before round 1.
- Corroborated by: the testing review

### PR-063: TR-049, C15 never separates the author date from the commit date

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-049`, about O15, C15, AC3, FR-060
  - FR-060 says the date is "the latest of the author date, the commit date, the last edit, and the merge". test-plan.md § Cases C15 changes "only the date" without saying which one, and has "a commit from 2022 merged or edited in 2023". No case has an author date in 2022 and a commit date in 2023.
- Finding: TR-049 from the testing review. C15 never separates the author date from the commit date.
- Why it matters: Git keeps the author date when a commit is rebased or cherry-picked. Code that reads only that date passes C15 and sends work from after the cutoff.
- Suggested response: Add a commit with an author date in 2022 and a commit date in 2023, and one the other way around. This gap was in the plan before round 1.
- Corroborated by: the testing review

### PR-064: TR-050, C95 plants only keys, and no document lists the patterns

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-050`, about O68, C95, P1, AC9, FR-079
  - AC9 and FR-079 cover "a likely password or key". test-plan.md § Cases C95 plants only "made-up keys", in four places. test-plan.md § Failure families names C95 for P1, although it varies the place and never the form. research.md § 2 says only that there's "a short list of patterns", and no document lists them.
- Finding: TR-050 from the testing review. C95 plants only keys, and no document lists the patterns.
- Why it matters: A check that recognizes one key format passes C95 and sends every password. The part of AC9 nothing shows is the password.
- Suggested response: List the patterns in research.md, as § 11 does for synced folders. Give each one a row in C95, including a password and a key that spans several lines. A correction added this case.
- Corroborated by: the testing review

### PR-065: TR-051, C100 never answers `no` about a missing number

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-051`, about O71, C100, FR-082
  - FR-082 leaves out the project if the developer isn't sure about a missing number "or someone else wrote it". contracts/commands.md asks for `yes`, `no`, or `not sure`. test-plan.md § Cases C100 covers "not sure", a blank answer, and an explained number, and leaves out `no`. O71 says only "a number the developer can't explain".
- Finding: TR-051 from the testing review. C100 never answers `no` about a missing number.
- Why it matters: Code that accepts any typed answer except "not sure" passes C100, and sends a project in which the developer said someone else wrote.
- Suggested response: Add the answer `no` to C100 and O71. A correction added this case.
- Corroborated by: the testing review

### PR-066: TR-052, C74 leaves out three ways a candidate can be wrong

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-052`, about O44, C74, FR-046, FR-047
  - FR-046 says a correct candidate must "cite at least three of its planted choices". FR-047 also counts "any hypothesis stated as fact, and any credit for someone else's choice" as a wrong interpretation. test-plan.md § Cases C74 has an invented reason and a candidate that matches nothing, and none of these three.
- Finding: TR-052 from the testing review. C74 leaves out three ways a candidate can be wrong.
- Why it matters: A scorer that accepts a candidate citing one planted choice passes C74. The result of the paid runs would then look better than it is.
- Suggested response: Add to C74 a candidate with two planted choices and one with three, a hypothesis stated as fact, and a candidate that credits someone else's choice.
- Corroborated by: the testing review
- Repeats: PR-003 (scoring cases)

### PR-067: TR-053, No case reads the hypothesis or the framework's name in the report

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-053`, about O33, O35, C65, C66, C76, User Story 4 scenarios 1 and 4
  - spec.md User Story 4 scenario 1 says a reason written once appears "as a hypothesis in plain words, with the commit ID and a question". Scenario 4 says "the framework is named as the reason" for code it required. In test-plan.md § Cases, C76 checks only the label, C66 only a choice with no reason, and C65 only that the framework's class supports nothing. test-plan.md § Obligations states neither outcome.
- Finding: TR-053 from the testing review. No case reads the hypothesis or the framework's name in the report.
- Why it matters: A report can drop the commit ID or the question, or leave out why a required choice was set aside. The developer then can't check the hypothesis or see why the choice didn't count.
- Suggested response: Add both outcomes to an obligation, with a case that reads them in the report. This gap was in the plan before round 1.
- Corroborated by: the testing review

### PR-068: TR-054, No case shows which changes weren't read, or how a claim of originality is kept out

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-054`, about O79, C78, FR-023
  - FR-023 says the report MUST say "which changes weren't read" and MUST NOT call a preference original or lasting. test-plan.md § Cases C78 checks "the number of changes left out for each reason", which isn't which ones. It also says "A candidate worded as original or lasting isn't written that way". plan.md doesn't say how a script recognizes that wording or what it writes instead.
- Finding: TR-054 from the testing review. No case shows which changes weren't read, or how a claim of originality is kept out.
- Why it matters: A test can check only the one phrase its author picks, so "always preferred" or "their own invention" passes. The first half of FR-023 has no case.
- Suggested response: Say in plan.md where the rule is applied, such as a fixed line in the report or a line in the instructions, and test that. Have C78 check which changes weren't read. A correction added this case.
- Corroborated by: the testing review

### PR-069: TR-055, Two changes to this repository's checks have no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-055`, about P2, Obligations, plan.md § Source Code
  - plan.md changes `.github/scripts/changed_tests.py` "so that the light run picks" the new tests, and has CI fail "if any of them is skipped". test-plan.md § Obligations has no row for either one. The second appears only under test-plan.md § Assumptions. testing-policy.md asks for a failing test before a change that alters behavior.
- Finding: TR-055 from the testing review. Two changes to this repository's checks have no obligation.
- Why it matters: A skipped bubblewrap test reads as a passing one if the CI rule doesn't work, and the light run after each review fix can miss every test for the new folder.
- Suggested response: Add an obligation for each, with a test that maps a file in `history_analysis/` to its tests, and one that shows a skipped bubblewrap test fails where CI requires it. The corrections added both changes without a case.
- Corroborated by: the testing review

### PR-070: TR-056, No case shows the extra files in the list

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-056`, about O6, O66, C6, agent-reads-only-approved-history.md
  - agent-reads-only-approved-history.md says of the extra files an agent needs, "The list the developer sees before `send` includes them". contracts/commands.md step 4 prints "the extra files the agent can read". test-plan.md § Obligations O6 and § Cases C6 don't mention them.
- Finding: TR-056 from the testing review. No case shows the extra files in the list.
- Why it matters: An agent's entry can open another folder without the developer seeing it before they approve.
- Suggested response: Add the extra files to O6 and C6, with an entry that has one. The corrections caused this when they added the protection.
- Corroborated by: the testing review

### PR-071: TR-057, No case has an edited report when `discard` reads the sent list

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-057`, about O80, O69, C96, C110, P10
  - contracts/commands.md says `discard` "reads the list of what was sent from the report", and FR-003 lets the developer edit the report. test-plan.md § Cases C96 covers "a missing report". C106 and C110 cover damaged files, and neither names `report.md`. test-plan.md § Failure families says P10's cases cover "the other files".
- Finding: TR-057 from the testing review. No case has an edited report when `discard` reads the sent list.
- Why it matters: The report is the file a person is most likely to edit. If `discard` fails on a changed last section, the report and `SKILL.md` stay after the developer asked to delete them, which O80 rules out.
- Suggested response: Add to C96 a report with its last section edited, and one with it removed. Both files are still deleted, and the command says it can't show the list. The corrections caused this when they put the list in the report.
- Corroborated by: the testing review

### PR-072: TR-058, C20 contradicts the spec for an agent that reads Ctrl-C as a key

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-058`, about O18, C20
  - test-plan.md § Cases C20 says Ctrl-C deletes the run "at every point", and that the agents include "one that reads Ctrl-C as a key". spec.md § Edge Cases says that for that agent "`analyze` isn't told, and stays open. The evidence is deleted when the run ends". The permissions record says the same.
- Finding: TR-058 from the testing review. C20 contradicts the spec for an agent that reads Ctrl-C as a key.
- Why it matters: The case expects the opposite of the spec for that agent. A test written from it fails correct code, or makes `analyze` take a key the agent is meant to handle.
- Suggested response: Give that agent its own expected result: Ctrl-C leaves the run open, and the run is still deleted when it ends. This was in the plan before round 1.
- Corroborated by: the testing review

### PR-073: TR-059, Five threats aren't cited by the obligations that show them

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-059`, about O12, O26, O29, O37, O39
  - test-plan.md § Obligations never cites agent-reads-only-approved-history.md threat I10, or developer-approves-saved-guidance.md threats T4, E1, L1, and L2. C30, C33, C12, C41, and C43 show them, so only the references are missing.
- Finding: TR-059 from the testing review. Five threats aren't cited by the obligations that show them.
- Why it matters: Someone checking the threats against the plan would read five of them as uncovered.
- Suggested response: Cite I10 in O26, T4 in O29, E1 in O12, L1 in O37, and L2 in O39. This was in the plan before round 1.
- Corroborated by: the testing review
- Repeats: PR-039 (missing references)

### PR-074: TR-060, O81 leaves out two limits the guide has to state

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-060`, about O81, C113, FR-082
  - FR-082 says the guide "MUST say what the scripts can't detect". test-plan.md § Obligations O81 names only "a branch that was never fetched". Threat T8 also names a pull request that was never exported, and research.md § 3 says the scripts can't tell if the newest items are missing from the list.
- Finding: TR-060 from the testing review. O81 leaves out two limits the guide has to state.
- Why it matters: The guide can leave out two limits the developer needs to know before they export.
- Suggested response: Add both to O81. A correction added this row.
- Corroborated by: the testing review

### PR-075: E5, the new permissions record is still proposed

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - plan.md § Open for the maintainer, item 1: E5 asks the maintainer to accept `agent-reads-only-approved-history.md` with its threat model, and "no code is written" until then
  - docs/architecture/agent-reads-only-approved-history.md has `status: proposed`, and its `Log` has only the proposed line
  - docs/architecture/history-use-follows-permission.md, the accepted record it replaces, accepts the risk that an agent looks elsewhere on the disk. The plan is built on the opposite rule
- Finding: The plan follows a record that isn't in force, and no answer is recorded. A round 1 correction caused this.
- Why it matters: The accepted record and the plan disagree on what the agent can open, and the new threat model is what security reviewers would judge the code against.
- Suggested response: Settle PR-077 first, since it changes a claim in the record. Then ask the maintainer to accept it.
- Corroborated by: single reviewer
- Decides: maintainer
- Waits on: the maintainer

### PR-076: E2 and E4 are reserved for the maintainer with no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: open
- Evidence:
  - plan.md § Open for the maintainer, item 2: E2, the bar in SC-005 and SC-006, is "our proposal", and it's decided with the paid runs
  - plan.md § Open for the maintainer, item 3: E4, what happens if an actual agent's sessions can't be kept in `run/agent/`. "There's nothing to decide unless the first run shows that"
  - Neither item names an answer, who gave it, or where
- Finding: The plan reserves both decisions and records no answer, not even one to decide later. The review method makes every such item a BLOCKER, although neither one stops the code before step 9. A round 1 correction added the section.
- Why it matters: The pass stays held while an item in that section has no answer. The bar also decides whether the paid runs count as a pass.
- Suggested response: Record the maintainer's answer to each, or their decision to settle it with the paid runs, with where they said it. E4 could move to § Risks instead, since nothing is waiting on it.
- Corroborated by: single reviewer
- Decides: maintainer
- Waits on: the maintainer

### PR-077: The agent can still reach the developer's desktop through abstract sockets

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - plan.md § While the agent runs: the agent gets "no sockets from the developer's session"
  - docs/architecture/agent-reads-only-approved-history.md § Accepts: "The developer's own sockets and settings aren't available to the agent." I24 accepts only a service reached over the network, `curl localhost:8080`
  - The same record keeps the network open. bubblewrap then has to share the network namespace
  - network_namespaces(7): "network namespaces isolate the UNIX domain abstract socket namespace". unix(7): "Socket permissions have no meaning for abstract sockets"
  - Flatpak uses bubblewrap, and its sandbox documentation (https://docs.flatpak.org/en/latest/sandbox-permissions.html) says network access "also grants access to all host services listening on abstract Unix sockets", which "affects e.g. the X server and the session bus"
  - test-plan.md § Cases C93 tries `systemd-run --user`, which uses a socket file, and no abstract socket
- Finding: Hiding the socket files doesn't hide abstract sockets, because those belong to the shared network. An X server that listens on one can be reached from inside the protection. A round 1 correction caused this.
- Why it matters: On a desktop whose X server accepts the developer's own programs, the agent could type into another terminal, or start a program outside that opens the original projects. FR-078 and threats I13 and E3 rule that out. It depends on the machine: this one has two abstract listeners, and neither is a desktop. We didn't run this inside bubblewrap.
- Suggested response: Have `analyze` read `/proc/net/unix` in both tests and refuse if anything listens on an abstract socket that belongs to a desktop or session service, or give the agent its own network with a proxy to its model. Correct both sentences, and add an abstract listener to C93. If the maintainer would rather accept the risk, the record has to say so.
- Corroborated by: single reviewer

### PR-078: The layout-only check needs code that's gone or changed by the time it runs

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - data-model.md § Choice: "For a Python file, the scripts also compare the parsed code before and after. If only the layout changed, the choice doesn't count"
  - plan.md § While the agent runs, step 3 deletes `copies/` before the agent starts, and choices exist only after the agent writes `choices.json`
  - data-model.md § Replaced text puts `[secret 1 removed]` and `[developer]` in the code. Python can't parse those where a name or a value was
  - plan.md never mentions the check, and no document says what happens when a file doesn't parse
- Finding: Nothing says whether the check runs before `send` on the copy, or after the agent on the replaced text. Neither one is safe as written. A round 1 correction caused this.
- Why it matters: If a file that fails to parse counts as a real change, a layout change can support a rule. If the failure stops the command, one replaced name ends the run. C112 tests only a clean file.
- Suggested response: Run the check on the copy before `send`, and save its result for each file with the list. Say that a file that can't be parsed goes to the developer's answer. Add a case with a replaced name in the file.
- Corroborated by: single reviewer

### PR-079: A crash after `save` loses the list of what was sent

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - plan.md § After the agent ends: after `save`, `_cleanup.py` deletes everything else in `run/`, which includes `sent.json`. Only then do the report and `SKILL.md` move
  - data-model.md § States, a crashed run: "If `sent.json` is there, it shows the list before it deletes anything. If `run/result/` is there, the run didn't finish, so a report that already moved is deleted too"
  - data-model.md § The list, and what was sent: `sent.json` is how a command knows that something may have been sent
  - FR-080: "After a crash, the next start MUST show it before it deletes the run"
- Finding: If the power fails between those two steps, the next start deletes the run and has no `sent.json`. It shows no list, and `discarded.json` would say that nothing was sent. The list is still in `report.md`, and nothing reads it there. The plan also doesn't say when `discarded.json` is written, or that a file is flushed to disk before the next step. A round 1 correction caused this.
- Why it matters: The developer never learns what the model received, and a later report gives a wrong count. AC10 asks for this after a crash.
- Suggested response: Keep `sent.json` until `SKILL.md` has moved, or have the next start read the list from the report. Say when `discarded.json` is written in each deletion, and flush `sent.json` before the agent starts. Add this crash to C96.
- Corroborated by: single reviewer
- Repeats: PR-045 (cleanup after a crash)

### PR-080: The GitHub export doesn't have the last-edit date the cutoff needs

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - FR-060 counts "the last edit", and #1371's first condition says a description's or comment's date is "when it was last edited"
  - research.md § 3 reads pull requests and reviews from `gh pr view --json`
  - cli/cli source, `api/queries_comments.go` and `api/queries_pr_review.go` on 2026-12-29: a comment has `createdAt` and `includesCreatedEdit`, and a review has `submittedAt` and `includesCreatedEdit`. Neither file, nor `api/query_builder.go`, has a last-edit date
  - No planning document names a field for the last edit
- Finding: The chosen export can say that a comment was edited, but not when. This was in the plan before round 1.
- Why it matters: If the scripts use the creation date, text the developer rewrote in 2023 is sent as work from 2022. If they treat the date as missing, any edited pull request is left out, and the developer isn't told why.
- Suggested response: Name the field for each kind of text. GitHub's GraphQL API has `lastEditedAt`, and `gh api graphql` can export it. Or leave out anything marked as edited, and say so in the list. Add an edited description to C15.
- Corroborated by: single reviewer
- Repeats: PR-041 (an input that hides something)

### PR-081: The agent decides whether a quote is code, and nothing checks it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - data-model.md § Choice: `kind` is `code` or `words`, and the agent writes it. plan.md § Following #1371's procedure passes it on unchanged as `Record.kind`
  - data-model.md § Candidate: "Words alone never support a `pattern`"
  - plan.md § After the agent ends checks only that the quote is in the prepared change
  - data-model.md says `changes/` has "one file for each change", and no document gives the format of that file
- Finding: A quote from a commit message that the agent labels `code` passes the quote check and counts toward `coding`. A round 1 correction caused this.
- Why it matters: A rule about how the developer codes could rest on messages alone, which #1371's procedure doesn't allow. The scripts already have what they need to tell the two apart.
- Suggested response: Define the format of a prepared change, with its message, code, and review text in marked parts. Set `kind` from the part that has the quote, and ignore what the agent wrote. Add a message labeled as code to C103.
- Corroborated by: single reviewer
- Repeats: PR-043 (code or words)

### PR-082: `decisions.json` can't say which piece an answer is about, or which answer is current

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - data-model.md § Decision: `wrote` is "For each piece of a choice", and a piece in § Choice has no ID
  - data-model.md § Decision: "If they claim only part of a commit, also who or what wrote the rest", with no listed values
  - FR-076 deletes the run if an account is another person's, and FR-068 leaves out the project for early AI help
  - contracts/commands.md step 7 lets `back` start the agent again, and nothing says which of two answers about the same thing counts
- Finding: The answer about the rest of a commit is free text, so the scripts can't act on "another person" or "an AI tool". Two implementers would also match pieces to answers in different ways. A round 1 correction caused this.
- Why it matters: The developer can say that someone else wrote half of a commit, and the run goes on. An older "yes" could also outlive a later "no".
- Suggested response: Give each piece an ID. List the values for who wrote the rest, and say what each one does. Say that the latest answer counts, or that a conflict counts as no answer. Add both to C85.
- Corroborated by: single reviewer
- Repeats: PR-042 (fields the rules need)

### PR-083: Nothing says how a turned-down rule is recognized when it comes back

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - FR-039: a rule the developer turned down stays that way on the same choices, and if it comes back from other choices, the earlier answer is shown
  - plan.md § After the agent ends restates this and gives no way to recognize the rule
  - data-model.md: the agent writes the rule IDs, the choice IDs, and `decisions.json`, and it can rewrite all three after `back`
- Finding: A rule with a new ID and new wording looks new, and the only record of the earlier answer is in a file the agent can change. This was in the plan before round 1.
- Why it matters: The developer says no, types `back`, and can be offered the same rule with no sign that they already refused it.
- Suggested response: Have `analyze` keep each refusal in memory with the changes and quotes it rested on. Match on those, and for other choices, match on the same `kinds` and show the earlier answer. Say in C89 how the rule comes back.
- Corroborated by: single reviewer

### PR-084: A service account is treated as a bot, so ordinary merges can be left out

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - data-model.md: `not_people` holds accounts that belong to "a bot, a service, or an AI tool"
  - plan.md § Following #1371's procedure: `Change.agent` comes from "`not_people`, any sign of a bot or an AI tool, and the developer's answer"
  - FR-060 leaves out only "every change a bot worked on"
  - A merge made on GitHub's website has GitHub as its committer. We state this from general knowledge and didn't check it here
- Finding: The table doesn't say that a service is different, so every merge made on GitHub's website could count as a bot's work. This was in the plan before round 1.
- Why it matters: A solo project that merges its own pull requests on GitHub would have few or no changes left, and the list would blame a bot.
- Suggested response: Say that only an account marked as a bot or an AI tool sets `Change.agent`, and what a service does. Add a merge committed by a service to C88.
- Corroborated by: single reviewer

### PR-085: The listed Git commands miss files added in a merge and people who made tags

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - research.md § 2 uses `git log --all --name-only` "for every path the history ever had", and `git log --all` for every address
  - git-log(1), Git 2.43: `--diff-merges` says "Default is off", so a merge commit lists no files
  - `git log` prints a commit's author and committer. The person who made an annotated tag is stored in the tag, and `--mirror` copies tags
  - FR-007: the list shows "every folder and file name" and every account. Threat I4 has to catch anything another person wrote
- Finding: A file added while resolving a merge isn't in the list, and neither is another person's annotated tag. We read this in Git's documentation and didn't run it. This was in the plan before round 1.
- Why it matters: The developer types `send` after a list that leaves out a file, or a project with another person in it passes as theirs alone.
- Suggested response: Use `git log --all -m --name-only`, or read each tree. List taggers with `git for-each-ref`. Add both to C6 and C5.
- Corroborated by: single reviewer
- Repeats: PR-041 (an input that hides something)

### PR-086: Nothing says how a command finds the open run, or the agent that's still running

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - plan.md § `discard`: "If a run is open, it sends that process the request to end". plan.md § While the agent runs: "No process ID is saved"
  - research.md § 5: "the program around the agent holds `run/agent.lock` open, so the next start can find it"
  - bubblewrap.c: its first process inside closes every open file except the ones given with `--sync-fd`, and the others go only to the agent's own program
  - research.md § 5 says Linux ends the process space "when `analyze` does". That's true only with `--die-with-parent`
- Finding: An open file doesn't name its holder by itself. A round 1 correction caused this.
- Why it matters: An implementer has to choose how to look it up. With the wrong bubblewrap option, an agent that closes its files can't be found.
- Suggested response: Name the lookup, such as `/proc/<pid>/fd` for the developer's own processes. Name `--die-with-parent`, `--unshare-pid`, and `--sync-fd` in research.md § 10.
- Corroborated by: single reviewer

### PR-087: Step 4 of the order of work needs rules that step 5 builds

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - plan.md § Order of work, step 4: the source list, the copy, and the check, and "None of it needs #1371"
  - plan.md § Source Code: `_rules.py` applies the cutoff and the first version's other limits, and step 5 builds it after #1371 merges
  - Step 5: until then, a stand-in "refuses everything"
- Finding: The list in step 4 needs the cutoff, and no test where a project gets through can pass with a stand-in that refuses everything. This was in the plan before round 1.
- Why it matters: Step 4 would stop halfway, or its positive tests would wait.
- Suggested response: Build the cutoff and the first version's limits in step 4, and only the part that loads #1371's script in step 5.
- Corroborated by: single reviewer

### PR-088: Installing bubblewrap may not be enough in CI, and one check can pass for the wrong reason

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - plan.md § Source Code: `ci.yml` "installs bubblewrap for the test jobs". Those jobs run on `ubuntu-latest`
  - research.md § 10: "Ubuntu 24.04 also needs a profile that allows it". This machine runs 24.04, and its `apparmor_restrict_unprivileged_userns` is 1
  - test-plan.md § Cases C93 expects a file opened through `systemd-run --user` to fail. It also fails where no user manager is running, protection or not
- Finding: The plan has the profile in the guide and not in CI. We didn't check GitHub's runners. A round 1 correction caused this.
- Why it matters: Every job could fail on the first push, and C93 could pass without showing anything.
- Suggested response: Add the profile to the CI step. Have C93 run the same command outside the protection first, and count the check only if it works there.
- Corroborated by: single reviewer

### PR-089: The terminal refusal has no message, and a Linux console has a second way to type

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - research.md § 6: both commands refuse unless `/proc/sys/dev/tty/legacy_tiocsti` is `0`. contracts/commands.md has no message for it, and quickstart.md never mentions it
  - Linux source, `drivers/tty/vt/vt.c`: in v6.6, any program on a text console can select and paste text into it with `TIOCL_SETSEL` and `TIOCL_PASTESEL`. In v6.7, both need `CAP_SYS_ADMIN`
  - plan.md § Technical Context accepts Linux 6.2 or later, and threat E3 has to catch an agent that types into the terminal
- Finding: A developer whose setting is `1` is refused with no explanation. On Linux 6.2 to 6.6, an agent on a text console, not a terminal window, can still type `save`. A round 1 correction caused this.
- Why it matters: The first one leaves the developer stuck. The second is rare, since it needs a text console.
- Suggested response: Add the message, with the command that changes the setting. Require Linux 6.7, or refuse a terminal named `/dev/tty` and a number.
- Corroborated by: single reviewer

### PR-090: `back` leaves out how the agent learns what to change

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - contracts/commands.md step 7: `back` starts "the agent again on the same material". Its messages say "Type back to have the agent reword it"
  - data-model.md § Known agent has a `first_prompt` and nothing for a second start
- Finding: Nothing says whether the agent's session continues, or how it learns which text was refused and why. This was in the plan before round 1.
- Why it matters: A fresh agent would start over and ask the developer every question again.
- Suggested response: Say which it is, and write the refusals to a file that the prompt names.
- Corroborated by: single reviewer

### PR-091: The plan never says that scripts ignore links the agent leaves

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - plan.md § After the agent ends: `_finish.py` "treats everything in `work/` as untrusted". It names a file it can't read and a field with the wrong type
  - The agent can create links in `work/` and `agent/`, and the scripts run outside the protection, where those links lead somewhere
- Finding: Nothing covers a link, a pipe that never ends a read, or a folder whose permissions block its deletion. A round 1 correction caused this.
- Why it matters: A link named `choices.json` makes the scripts read a file the agent couldn't open, and a pipe holds the command open. The deletion could also fail each time.
- Suggested response: Read only regular files without following links, and delete without following them. Restore permissions before deleting. Add these to C110.
- Corroborated by: single reviewer

### PR-092: Two cases list folder contents that don't match the data model

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - test-plan.md § Cases C84: "the prepared files are the ones in the list, and nothing more". data-model.md puts `analysis-skill/` in `prepared/` too, and the list has only project files
  - test-plan.md § Cases C16: "only the list of discarded runs, the report, and SKILL.md are left". data-model.md and quickstart.md also keep `lock`
- Finding: Both cases fail correct code. The copied skill also has no fingerprint, so a changed one isn't noticed. A round 1 correction caused this.
- Why it matters: The likely fix is to loosen the test, and then it stops catching an extra file.
- Suggested response: Name `analysis-skill/` in C84 and `lock` in C16, and give the copied skill a fingerprint.
- Corroborated by: single reviewer

### PR-093: Nothing marks a finished report as coming from the example

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - contracts/commands.md § `analyze`: "An example run is never counted as discarded"
  - data-model.md has no field in `report.md` that says it came from `--example`, and `discard` records a date and a reason for any finished report
- Finding: `discard` can't tell an example's report from a real one. This was in the plan before round 1.
- Why it matters: Trying the example first, as the guide asks, adds a discarded run to the real count.
- Suggested response: Put a fixed line in an example's report, and have `discard` read it. Add a finished example to C26.
- Corroborated by: single reviewer

## Requirement-to-plan trace

Each finding is listed beside the requirement it affects most.

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, SC-001 | § Order of work, step 7 | PR-060 |
| FR-002 | § Source Code, `_git.py` and `_exports.py` | PR-080, PR-085 |
| FR-003, FR-036, FR-037 | § After the agent ends, and `data-model.md` | PR-071 |
| FR-004 | § Before `send` | covered |
| FR-005, FR-006, FR-009 | § Before `send` | PR-055 |
| FR-007, FR-008, FR-059, FR-076 | § Before `send` | PR-070, PR-085 |
| FR-010 to FR-012 | `contracts/commands.md`, `data-model.md`, and `research.md` § 11 | covered |
| FR-013, SC-002 | § Before `send`, and § While the agent runs | PR-089 |
| FR-014, FR-054 to FR-056, SC-003 | § While the agent runs, and § After the agent ends | PR-072, PR-091, PR-092 |
| FR-015, FR-021 | § While the agent runs, and § The analysis skill | PR-060 |
| FR-016, FR-067 | § `discard` | PR-071, PR-086 |
| FR-018 | `data-model.md`, `discarded.json` | PR-056, PR-062, PR-079, PR-093 |
| FR-019, FR-040, FR-062 | § After the agent ends | PR-090 |
| FR-022 | `contracts/commands.md` | PR-057 |
| FR-023, FR-060, FR-069, SC-008 | § Before `send`, and `_rules.py` | PR-063, PR-068, PR-080, PR-084, PR-087 |
| FR-024, FR-025 | § The analysis skill | PR-082 |
| FR-026, SC-004 | § Following #1371's procedure | PR-058, PR-081 |
| FR-027, FR-030, FR-032, FR-033, FR-074 | § The analysis skill, and `data-model.md` | PR-067 |
| FR-028, FR-029, FR-075 | § The analysis skill, and `research.md` § 8 | PR-078 |
| FR-031, FR-038, SC-007 | § After the agent ends | PR-061, PR-081 |
| FR-034, FR-035, FR-039, FR-070, FR-071, SC-009 | § After the agent ends | PR-060, PR-083 |
| FR-041, FR-042, FR-064, FR-065 | § Using the result later | covered |
| FR-043 to FR-049, SC-005, SC-006 | § Validation | PR-066, PR-076 |
| FR-050, FR-051 | § Project Structure | PR-069 |
| FR-053 | § Risks | covered |
| FR-057 | § Before `send`, and § While the agent runs | PR-086 |
| FR-058, FR-082 | § Before `send`, and `research.md` § 2 and § 3 | PR-065, PR-074 |
| FR-061, FR-066, FR-072 | § After the agent ends | covered |
| FR-063 | § Before `send` | PR-076 |
| FR-068 | § Before `send`, and `data-model.md` | PR-082 |
| FR-073, and threats the test plan cites | § Before `send` | PR-073 |
| FR-077, FR-078 | § While the agent runs | PR-059, PR-075, PR-077, PR-088 |
| FR-079 | § Before `send` | PR-064 |
| FR-080 | § While the agent runs, and § `discard` | PR-057, PR-079 |
| FR-081 | § After the agent ends | covered |
| FR-083 | § Technical Context | covered |
| FR-084 | § While the agent runs, and § After the agent ends | PR-092 |

## Assumptions challenged

- Hiding the developer's socket files hides their desktop. The plan and the record state it, and it's wrong for abstract sockets (PR-077).
- bubblewrap ends the agent when `analyze` dies. The plan states it and says nobody has tried it. Its manual supports this only with `--die-with-parent` (PR-086).
- `gh` prints every date the cutoff needs. No artifact states it, and its source says otherwise (PR-080).
- An actual agent works inside the protection and keeps its sessions in `run/agent/`. The plan states it, tests it in the first paid run, and refuses real projects until then.
- #1371's script reaches `main` with the labels it has now. The plan states it and makes the work that needs it wait.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- Both commands take the lock before any cleanup, and the system releases it after a crash.
- The tests and the agent use the same protection command, no setting turns it off, and its test has to show both an open file and a blocked one.
- What the developer sees is what's saved, since the text is made once and kept in memory.
- No process ID is saved, so a cleanup can't end an unrelated program.
- An agent counts as shown only after a reviewed commit records the evidence.
- Landlock was tried and its failure is recorded, so the reason for bubblewrap can be checked.
- `_rules.py` is still the one place that uses #1371's script.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
