# Plan Review Report

Review state: completed
Review type: full

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 5b1feec2ed27ac2154119b39086584eed16c4950 | technical strategy |
| spec.md | ccf25313feb7a18adc641d8d2697370b595b8ba9 | requirements |
| design.md | a74e74dc411a76d8d1e56a1dbe404c6d6a929943 | design-record index |
| research.md | fd2fff000e023e6815988e67c062c84cb54d6400 | planning evidence |
| data-model.md | 3df2bc63ea256203fd6f49ec3f6d06c5e917e62d | planning evidence |
| quickstart.md | 8773bdd422656267cd43afa67e0c4642733e0cde | planning evidence |
| contracts/commands.md | cc8ac9b85668e07dd00128cb26860e366c5131c3 | contract |
| contracts/validation.md | 6a1a4739130fda97527b9130c13414a84e801909 | contract |
| agreed-scope.md | d7c64ffcb46770bd5ab5761e7d898d8b3444c074 | agreed scope |
| test-plan.md (planned part) | 4e5e7fdae4368622e5372747caa0eab089f39177 | test plan |
| testing-review.md | 992f28499a9fe77f364a6055360f16f5c180bf15 | testing review |
| docs/architecture/history-use-follows-permission.md | 32da5d39aafff90e22fcbaf770a90a6a1261c5f2 | accepted design record |
| docs/architecture/developer-approves-saved-guidance.md | 457eb4e3c5efa0fcf88bd9c55efe57083cfa6e03 | accepted design record |
| docs/architecture/design/1438-history-analysis-own-folder.md | 77ac0aac24efcf4993d139f7be3bff4739e8a4a5 | level-3 design record |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f | research evaluation |
| docs/architecture/scans/1438-experiment/first_history.sh | 57ae4a800ae259c1f57b150fef14507004b457ed | made-up history from the research |
| docs/architecture/scans/1438-experiment/harder_history.py | fe8215d74804f5d7d994265848a1a93a6ddf9e77 | made-up history from the research |
| .specify/memory/constitution.md | absent | constitution |

## Review scope

- Full review: no earlier report
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification, risk and recovery, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since the feature sends private content to a model, deletes data, checks permissions, and handles interrupted runs
- Read at commit `ba5eee4a`, so not in the table: `docs/architecture/scans/1304-evaluation.md` for #1371's procedure, and `docs/architecture/scans/1371-evidence-rules/evidence_rules.py` for its script
- Existing code inspected: `.github/scripts/changed_tests.py`, `.github/workflows/ci.yml`, `wfctl.json`, `pyproject.toml`, and a comment in `wfctl/cli.py`
- Checks run: `wfctl scope check` reports that the scope matches and that 7 of 7 agreed criteria have an obligation. A made-up shallow repository was cloned for PR-041
- Clarification markers: `spec.md` and `plan.md` have none
- Design records: 1 listed in `design.md`, `docs/architecture/design/1438-history-analysis-own-folder.md`
- The limits of #1305's evaluation aren't enforced by the scripts. The spec and both records decide that, so it isn't a finding
- Reviewers: the lenses above, run in sequence by one agent. The testing review was done separately, and its 40 open findings are carried here

## Summary

BLOCKER: 6
MAJOR: 42
MINOR: 6

The testing review raised 40 of these findings, including five of the BLOCKERs. The other 14 are from this review.

The new BLOCKER, PR-041, is that a shallow clone passes as a whole project and can hide another person's commits. The MAJOR findings from this review fall into three groups:

1. The files between the agent and the scripts can't carry what the rules need (PR-042, PR-043, and PR-044).
2. The steps around a run are incomplete: cleanup comes before the lock, a tested agent isn't defined, nothing loads the skill, and two paid runs can't test what they're meant to (PR-045 to PR-048).
3. Two requirements have no approach, and one scenario contradicts a requirement (PR-049 and PR-050).

PR-005 waits on the maintainer, who decides which time zone the cutoff uses.

## Findings

### PR-001: TR-001, No case changes a rule between the display and `save`, so threat T5 goes unshown

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-001`, about O39, C43, developer-approves-saved-guidance.md threat T5
  - test-plan.md § Obligations O39 says "only what was shown before `save` is written". Its only case, test-plan.md § Cases C43, reads "each of the four answers gives its result, for a rule and for a description". developer-approves-saved-guidance.md lists T5 under Must keep catching: "A rule or a description that changes after the developer sees it and before it's saved". No other case covers it, and no obligation cites T5.
- Finding: TR-001 from the testing review. No case changes a rule between the display and `save`, so threat T5 goes unshown.
- Why it matters: Code that reads `candidates.json` again at `save` passes every case, and writes wording the developer never saw.
- Suggested response: Add a case that changes `candidates.json` between the display and `save`, and checks that the files hold only what was shown. Cite T5 in O39.
- Corroborated by: the testing review

### PR-002: TR-002, No case gives another answer at the `send` prompt, or checks that nothing is prepared before it

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-002`, about O4, O16, C3, C14, SC-002
  - test-plan.md § Obligations O4 says "A project is sent only with every permission and answer, and `send`", but test-plan.md § Cases C3 covers only an unlisted project and "each missing permission or answer". O16 is the one obligation that cites SC-002, and C16 and C17 both start after `save`. spec.md SC-002 says "nothing reaches the prepared material before the developer types `send`". C12 covers no terminal and C14 covers `finish`. C60 tries other answers, but only for `discard`.
- Finding: TR-002 from the testing review. No case gives another answer at the `send` prompt, or checks that nothing is prepared before it.
- Why it matters: Code that treats any answer except `finish` as `send` passes every case. Content sent to a model can't be taken back.
- Suggested response: Add a case at the `send` prompt where an empty line and another word send nothing, and `run/prepared/` is empty until `send`. Do the same for `save`. Cite SC-002 in O4.
- Corroborated by: the testing review

### PR-003: TR-003, Scoring is tested only for questions, not for correct candidates, wrong interpretations, or misses

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-003`, about O44, C46, FR-045 to FR-047
  - test-plan.md § Obligations O44 says "The four results are counted apart, by run and by type". Its only case, test-plan.md § Cases C46, reads "a run of questions scores no discoveries". spec.md FR-046 defines a correct candidate, and FR-047 says any other candidate "MUST count as a wrong interpretation". spec.md User Story 6 scenario 3 asks for the right pattern with an invented reason to count as one.
- Finding: TR-003 from the testing review. Scoring is tested only for questions, not for correct candidates, wrong interpretations, or misses.
- Why it matters: A scorer that never reports a wrong interpretation or a miss passes, and SC-005 and SC-006 are then judged with it after the paid runs.
- Suggested response: Add cases on hand-written results for a correct candidate, a wrong interpretation, a miss, a candidate that matches no key item, and the order in contracts/validation.md § The scoring.
- Corroborated by: the testing review

### PR-004: TR-004, The change edits `wfctl.json`, and the plan leaves out the policy's `wfctl check config` run

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-004`, about Policy, Completion criteria
  - testing-policy.md § Rules says "If a change edits this repository's `wfctl.json`, the author also runs" `uv run wfctl check config`. plan.md § Source Code says `wfctl.json` changes. test-plan.md § Policy and § Completion criteria don't name the command, and `wfctl verify` doesn't include it.
- Finding: TR-004 from the testing review. The change edits `wfctl.json`, and the plan leaves out the policy's `wfctl check config` run.
- Why it matters: Every completion criterion can be met with this policy rule skipped.
- Suggested response: Add `uv run wfctl check config` to the completion criteria.
- Corroborated by: the testing review

### PR-005: TR-005, No source says which time zone decides the cutoff, and C15 uses only UTC

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-005`, about O15, C15, AC3
  - test-plan.md § Cases C15 tests the cutoff only with UTC times, "2022-12-31T23:59:59Z is read and 2023-01-01T00:00:00Z isn't". Git stores each date with its own offset. spec.md FR-060 says "dated January 1, 2023 or later", and neither it, the records, nor #1371's step 6 says which time zone decides.
- Finding: TR-005 from the testing review. No source says which time zone decides the cutoff, and C15 uses only UTC.
- Why it matters: A commit at 23:30 on December 31, 2022 at UTC-5 is from 2023 in UTC. Code that compares either way passes C15, and one of them gives the wrong result.
- Suggested response: Escalate which time zone decides, and then add a case with an offset on each side of the boundary.
- Corroborated by: the testing review
- Decides: maintainer
- Waits on: the maintainer

### PR-006: TR-006, No case covers a missing or unsure answer about where a rule came from

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-006`, about O59, C67, FR-070, AC6
  - test-plan.md § Obligations O59 says "A rule is saved only if the developer says it still holds and where it came from". test-plan.md § Cases C67 covers "`no`, `not sure`, and no answer on whether a rule still holds", and nothing on where the rule came from. spec.md FR-070 says "If it no longer holds, or they aren't sure about either answer, it MUST stay in the report".
- Finding: TR-006 from the testing review. No case covers a missing or unsure answer about where a rule came from.
- Why it matters: Code that ignores `came_from` passes. The part of AC6 nothing shows is the second question.
- Suggested response: Extend C67 with `came_from` set to `not sure` and left out.
- Corroborated by: the testing review

### PR-007: TR-007, No case checks that the report shows contrary changes

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-007`, about O32, C36, FR-027, AC4
  - test-plan.md § Obligations O32 says "the report shows the changes for and against". Its only case, test-plan.md § Cases C36, reads "a backport and a copy in another project count once". AC4 asks to "show supporting and contrary examples".
- Finding: TR-007 from the testing review. No case checks that the report shows contrary changes.
- Why it matters: A report that drops the contrary changes passes. The part of AC4 nothing shows is the contrary evidence.
- Suggested response: Add a case where a candidate has a contrary change, and check that the report lists both sides with the fields FR-027 names.
- Corroborated by: the testing review

### PR-008: TR-008, No case checks the three labels in the report

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-008`, about O35, C39, FR-030, AC5
  - test-plan.md § Obligations O35 says "Each statement has one label". Its only case, test-plan.md § Cases C39, covers a confirmed rule whose reason stays a hypothesis. AC5 asks to "Show the difference between an observed pattern, a hypothesis about reasoning and a confirmed preference".
- Finding: TR-008 from the testing review. No case checks the three labels in the report.
- Why it matters: A report with no label on an observed pattern passes. The part of AC5 nothing shows is the three labels side by side.
- Suggested response: Add a case with one statement of each kind, and check that each has its label and only that one.
- Corroborated by: the testing review

### PR-009: TR-009, No case covers the limit of ten questions

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-009`, about O37, C41, FR-033
  - test-plan.md § Obligations O37 says "at most ten questions, with the rest deferred". Its only case, test-plan.md § Cases C41, reads "a sparse history writes no SKILL.md".
- Finding: TR-009 from the testing review. No case covers the limit of ten questions.
- Why it matters: A report with 30 open questions passes.
- Suggested response: Add a case with ten questions and one with eleven, and check that each question names its date, choice, and alternative.
- Corroborated by: the testing review

### PR-010: TR-010, No case checks that a finished report lists denied projects and the changes left out

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-010`, about O3, O15, C2, FR-004, FR-023, FR-060
  - spec.md FR-004 says "The report MUST list every project that was missing, denied, or left out, as a gap with the reason". test-plan.md § Cases C2 covers a missing project and missing parts, and C3 and C68 don't say that the refused or left-out project is in the report. FR-060 says "The report MUST say how many changes and projects were left out, and why", and no obligation in test-plan.md § Obligations states that. Only C14 checks counts, after `finish`.
- Finding: TR-010 from the testing review. No case checks that a finished report lists denied projects and the changes left out.
- Why it matters: A finished report can leave out a denied project or every excluded change, and the developer can't tell that evidence is missing.
- Suggested response: Extend C2 with a denied project and a project left out for AI help, and add the left-out counts to O15 with a case after `save`.
- Corroborated by: the testing review

### PR-011: TR-011, C3 would refuse a project with no publication permission, and nothing shows that the scripts publish nothing

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-011`, about O4, C3, FR-005, AC2
  - test-plan.md § Obligations O4 needs "every permission", and test-plan.md § Cases C3 says "each missing permission or answer refuses the whole project". spec.md FR-005 names four permissions, publication included, and says "This version MUST publish nothing". FR-006 requires only "access, model analysis for the named model, and storage".
- Finding: TR-011 from the testing review. C3 would refuse a project with no publication permission, and nothing shows that the scripts publish nothing.
- Why it matters: A test written from C3 would refuse a project with `publication` left blank, which FR-006 doesn't ask for. Nothing tests that the scripts publish nothing, so AC2's separate publication permission isn't shown.
- Suggested response: Name the three required permissions in O4 and C3, let a blank `publication` through, and add a case that nothing is published or sent over the network by the scripts.
- Corroborated by: the testing review

### PR-012: TR-012, No case names an ended permission or a deletion request during a run

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-012`, about O17, C18, C62, AC2
  - test-plan.md § Obligations O17 covers "an ended permission, a deletion request, or lost evidence". test-plan.md § Cases C18 says only "a stop note", and C62 covers "not sure" and another person's work. AC2 asks to test "withdrawn permissions", and spec.md FR-021 says "Any stop note MUST have the effect of FR-015".
- Finding: TR-012 from the testing review. No case names an ended permission or a deletion request during a run.
- Why it matters: Code that acts only on a stop note about private content passes. C25 covers an ended permission only after a run has finished.
- Suggested response: Run C18 once for each kind of stop note, with an ended permission and a deletion request named.
- Corroborated by: the testing review

### PR-013: TR-013, AC2's missing code has no obligation, and nothing shows it's listed as a gap

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-013`, about AC2, C2, C35
  - AC2 asks to test "missing code". spec.md § Edge Cases says a discussion whose code isn't in the project is "listed as a gap, and never supports a claim about how they write code". No row in test-plan.md § Obligations states that. C2 covers missing exports, and C35 reaches the counting half only through #1371's examples.
- Finding: TR-013 from the testing review. AC2's missing code has no obligation, and nothing shows it's listed as a gap.
- Why it matters: Nothing shows that the report lists the discussion as a gap, or that our own data gets the right label.
- Suggested response: Add an obligation and a case for a review whose code is absent.
- Corroborated by: the testing review

### PR-014: TR-014, Nothing tests that only the developer can read the private folder

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-014`, about O11, C11, FR-012
  - spec.md FR-012 says the run stays in "one private folder that only the developer can read", that "The report MUST name the folder", and that the guide tells the developer to leave it out of backups. test-plan.md § Obligations O11 and § Cases C11 cover only where the folder is.
- Finding: TR-014 from the testing review. Nothing tests that only the developer can read the private folder.
- Why it matters: A folder that every account on the machine can read passes, while it holds copies of private projects.
- Suggested response: Add the folder's permissions, the location in the report, and the backup line in the guide to O11, with a case for each.
- Corroborated by: the testing review

### PR-015: TR-015, C6 leaves out the size, license headers, and counts, and nothing keeps issue text out

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-015`, about O6, C6, FR-007, FR-059
  - test-plan.md § Obligations O6 includes "the size", and test-plan.md § Cases C6 doesn't. spec.md FR-007 also asks for "each license header from someone else", and says "Issues MUST be read only for that list of accounts". O14 puts the count by project before `send`, but C14 checks the counts only in the report after `finish`.
- Finding: TR-015 from the testing review. C6 leaves out the size, license headers, and counts, and nothing keeps issue text out.
- Why it matters: The list the developer approves can lack the size, license headers, or counts. Issue text can also reach the prepared material, and no case would notice.
- Suggested response: Add the size, license headers, and counts by project to C6, and add a case where planted issue text reaches neither the list nor the prepared material.
- Corroborated by: the testing review

### PR-016: TR-016, No case compares what's prepared with the list the developer saw at `send`

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-016`, about P4, O6, C6, C10
  - spec.md User Story 2's independent test says to "compare the prepared material with the list". test-plan.md § Failure families gives P4 only C35, "since only one module applies the rules". plan.md has `_check.py` build the list and `_prepare.py` write the material, so two components work out what gets sent.
- Finding: TR-016 from the testing review. No case compares what's prepared with the list the developer saw at `send`.
- Why it matters: The developer's approval rests on the list. If the material holds a file or a change the list didn't show, every case still passes.
- Suggested response: Add a case that compares the prepared material with the list from the `send` prompt item by item, and name it in P4.
- Corroborated by: the testing review

### PR-017: TR-017, Forks and copies are tested only for AI help, not for the other reasons a project is refused

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-017`, about O4, O57, O3, FR-006
  - spec.md FR-006 says "A project's forks and copies MUST be left out with it". In test-plan.md § Cases, only C68 mentions a fork, for AI help. C2, C3, and C4 leave out or refuse a project with no fork listed.
- Finding: TR-017 from the testing review. Forks and copies are tested only for AI help, not for the other reasons a project is refused.
- Why it matters: A project refused for client material can still be sent through its listed copy.
- Suggested response: Add a listed fork to C2, C3, and C4.
- Corroborated by: the testing review

### PR-018: TR-018, No case answers "not sure" when asked whose an account is

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-018`, about O57, C5, FR-076
  - spec.md FR-076 says "If one is, or may be, another person's, `analyze` MUST delete the run before anything is sent". test-plan.md § Cases C5 covers accounts that are another person's. C4's "isn't sure" is about the `others_wrote` answer, before the copy.
- Finding: TR-018 from the testing review. No case answers "not sure" when asked whose an account is.
- Why it matters: Code that keeps going after "not sure" at the account question passes, and another person's work could reach the model.
- Suggested response: Add "not sure" and a blank answer at the account question to C5.
- Corroborated by: the testing review

### PR-019: TR-019, C68 has no undated AI sign, and no sign from after the cutoff that keeps the project

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-019`, about O58, C68, FR-068, AC3
  - spec.md FR-068 limits the rule to help "from before the cutoff", and says "A sign with no clear date MUST count as before the cutoff". test-plan.md § Cases C68 has a sign in a change "dated 2023 with work from 2022", but no sign without a date, and no sign that belongs only to work from 2023 or later.
- Finding: TR-019 from the testing review. C68 has no undated AI sign, and no sign from after the cutoff that keeps the project.
- Why it matters: Code that ignores undated signs passes. So does code that drops every project where AI was used after the cutoff, which would refuse projects the developer can use.
- Suggested response: Add an undated sign that leaves out the project, and a sign on work only from 2023 or later that doesn't.
- Corroborated by: the testing review

### PR-020: TR-020, No case covers a developer who claims only part of a commit

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-020`, about O30, C34, FR-024, AC3
  - spec.md FR-024 says "If they claim only part of a commit, it MUST ask who or what wrote the rest", and § Edge Cases says "Only the pieces the developer names as their own can count". No row in test-plan.md § Obligations states either one, and test-plan.md § Cases C34 doesn't have a partial claim.
- Finding: TR-020 from the testing review. No case covers a developer who claims only part of a commit.
- Why it matters: Code that credits the whole commit after a partial claim passes.
- Suggested response: Add a case where the developer claims one function of a commit, and a choice shown only in the rest doesn't count.
- Corroborated by: the testing review

### PR-021: TR-021, The record's swap test, which shows that no other module applies the rules, isn't in the plan

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-021`, about O31, C35, FR-026
  - spec.md FR-026 says the analysis skill "MUST NOT carry its own version of them". The level-3 record 1438-history-analysis-own-folder.md § Verification asks for a test "by swapping in a script that refuses everything and checking that no candidate survives". test-plan.md § Cases C35 checks only that each example "gives its expected result".
- Finding: TR-021 from the testing review. The record's swap test, which shows that no other module applies the rules, isn't in the plan.
- Why it matters: A second copy of the rules gives the same results until #1371's script changes, so C35 can't see it.
- Suggested response: Add the swap test the record describes.
- Corroborated by: the testing review

### PR-022: TR-022, C71 covers one of the three limits O63 names

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-022`, about O63, C71, FR-069
  - test-plan.md § Obligations O63 covers "the cutoff, the condition on other contributors, and the AI question". Its only case, test-plan.md § Cases C71, moves only the cutoff.
- Finding: TR-022 from the testing review. C71 covers one of the three limits O63 names.
- Why it matters: Another module can apply the other two limits, and C71 still passes.
- Suggested response: Turn off each of the three limits in `_rules.py` in the test, and check that nothing else still applies it.
- Corroborated by: the testing review

### PR-023: TR-023, The explanations AC4 asks for come from the agent, and only a unit test covers them

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-023`, about O34, C38, C66, FR-074, AC4
  - test-plan.md § Obligations O34 is at the `unit` level and says the report "says what a name distinguishes, how responsibilities are divided". test-plan.md § Cases C66 checks that text in a report. plan.md says "The agent only reads and proposes", so a unit test can check only text it supplied itself.
- Finding: TR-023 from the testing review. The explanations AC4 asks for come from the agent, and only a unit test covers them.
- Why it matters: C66 shows that a report can hold an explanation, not that an agent following the skill produces one. That part of AC4 has no case that could fail for it.
- Suggested response: Keep C66 for the format, and have a walkthrough such as C51 check that the agent's report explains a name, a division of work, and a passed-over simpler version.
- Corroborated by: the testing review

### PR-024: TR-024, C52 doesn't check the project's checks or shared files, and nothing tests the line that puts project rules first

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-024`, about O42, C52, FR-042, AC7
  - test-plan.md § Obligations O42 says "The project’s checks pass, and no shared file changes". test-plan.md § Cases C52 doesn't mention either one. spec.md FR-042 says the personalized skill "MUST tell an agent that project rules and checks come first", and no case reads `SKILL.md` for that line.
- Finding: TR-024 from the testing review. C52 doesn't check the project's checks or shared files, and nothing tests the line that puts project rules first.
- Why it matters: C52 can be recorded as passing with the project's checks never run. AC7's "without affecting other users or overriding project checks" isn't shown.
- Suggested response: Have C52 run the project's checks and compare the shared files before and after, and add a test for the opening line in `SKILL.md`.
- Corroborated by: the testing review

### PR-025: TR-025, The ten runs in E1 leave out C51's run, and two of them have no case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-025`, about E1, C51, C53, C54
  - test-plan.md § Escalations E1 says "The ten agent runs behind C51 to C54". spec.md § Validation Strategy lists the ten: "two on the earlier histories, one to write the new case, two on its first developer, one on its second, one to grade, and three on using the personalized skill". C51's run of the example isn't among them, and no case covers the two on the earlier histories. FR-063 needs C54's check in "a run on the made-up example".
- Finding: TR-025 from the testing review. The ten runs in E1 leave out C51's run, and two of them have no case.
- Why it matters: The maintainer would approve a count that leaves out the run that shows a second developer can follow the guide (AC1). The two earlier-history runs would cost tokens with no expected result.
- Suggested response: List each run beside its case, correct the total in E1, and add a case for the earlier histories or drop those runs.
- Corroborated by: the testing review

### PR-026: TR-026, Threat L1, a private solo project that must be let through, has no obligation of its own

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-026`, about history-use-follows-permission.md threat L1, O62, C70
  - history-use-follows-permission.md § Must let through lists L1, "A private project that only the developer wrote in". In test-plan.md § Obligations, only the withdrawn O5 cites L1, with an older meaning. C70 lets private projects through only in a mixed list with `public_ran_short`.
- Finding: TR-026 from the testing review. Threat L1, a private solo project that must be let through, has no obligation of its own.
- Why it matters: Code that refuses a list with only private projects passes C70, and blocks work the record lets through.
- Suggested response: Add a case where a list with one private project that meets every condition reaches `send`.
- Corroborated by: the testing review

### PR-027: TR-027, Threat S2, a commit message that claims a confirmed preference, has no case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-027`, about developer-approves-saved-guidance.md threat S2, O41, C45
  - developer-approves-saved-guidance.md lists S2 under Must keep catching: "Text in the history that claims a preference is confirmed". test-plan.md § Obligations O41 cites only S1 and T8, and test-plan.md § Cases C45 covers a made-up quote and an approval from the agent. C7's text clears a project, which is a different claim.
- Finding: TR-027 from the testing review. Threat S2, a commit message that claims a confirmed preference, has no case.
- Why it matters: The missing answer in C58 shows this only in passing, and the plan's own source calls for every listed form to be covered.
- Suggested response: Add a commit message that claims a confirmed preference to C45, and cite S2 in O41.
- Corroborated by: the testing review

### PR-028: TR-028, C69 doesn't cover a description that names both a saved rule and one the developer turned down

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-028`, about O60, C69, developer-approves-saved-guidance.md
  - developer-approves-saved-guidance.md says a description "has to name at least one rule that's saved in the same run, and it can't name one that isn't". test-plan.md § Cases C69 covers a description that explains only a rule the developer turned down and one that explains a saved rule, but not one that names both.
- Finding: TR-028 from the testing review. C69 doesn't cover a description that names both a saved rule and one the developer turned down.
- Why it matters: Code that checks for any saved rule passes, and `SKILL.md` can point to a rule that isn't there.
- Suggested response: Add a description that names a saved rule and one the developer turned down.
- Corroborated by: the testing review

### PR-029: TR-029, No case shows the earlier rejection when a rule comes back from other choices

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-029`, about O29, C33, FR-039
  - spec.md FR-039 says that if the agent proposes a rule the developer turned down from other choices, "`analyze` MUST show the earlier rejection". test-plan.md § Obligations O29 and § Cases C33 cover only the same choices.
- Finding: TR-029 from the testing review. No case shows the earlier rejection when a rule comes back from other choices.
- Why it matters: The developer can be asked to approve an idea they already turned down, with nothing telling them so.
- Suggested response: Add the second half of FR-039 to O29, with a case.
- Corroborated by: the testing review

### PR-030: TR-030, No case has a finished `SKILL.md` without its report

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-030`, about O28, C32, FR-040
  - spec.md FR-040 says `analyze` refuses "while a finished report or `SKILL.md` is in the private folder". test-plan.md § Cases C32 refuses "while a finished report is there".
- Finding: TR-030 from the testing review. No case has a finished `SKILL.md` without its report.
- Why it matters: If the developer moved the report away, code that looks only for the report starts a run and can overwrite the edited `SKILL.md`.
- Suggested response: Add a case with only `SKILL.md` there.
- Corroborated by: the testing review

### PR-031: TR-031, C55 treats an empty folder as the sign of a missing session, so other files would hide one

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-031`, about O51, C55, P3, FR-063
  - spec.md FR-063 says "If no session is there when the agent ends, it MUST delete the run". test-plan.md § Cases C55 tests only "an empty `run/agent/`". quickstart.md points both the agent's settings and its temporary files at that folder, so it can hold files with no session in it.
- Finding: TR-031 from the testing review. C55 treats an empty folder as the sign of a missing session, so other files would hide one.
- Why it matters: Code that checks only whether the folder is empty passes. The sessions could then be somewhere the scripts can't delete, and the run would still finish.
- Suggested response: Add a case where `run/agent/` holds a settings file and no session, and name it in P3.
- Corroborated by: the testing review

### PR-032: TR-032, The quote check reads files the agent can edit, and no case covers that

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-032`, about P5, O41, C45
  - plan.md says `_finish.py` "checks every quote against the prepared change". data-model.md puts `changes/` in the same `prepared/` folder the agent works in. test-plan.md § Failure families gives P5 only C45 and C69, and neither one changes the evidence itself.
- Finding: TR-032 from the testing review. The quote check reads files the agent can edit, and no case covers that.
- Why it matters: If the agent edits a prepared change, by mistake or otherwise, an invented quote matches it. The check then trusts a file that the agent it checks can write.
- Suggested response: Add a case that edits a prepared change before the quote check and expects the quote to be refused, or say in P5 why the record puts this out of scope.
- Corroborated by: the testing review

### PR-033: TR-033, C30 has no alternate forms or near miss, although P1 rests on it

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-033`, about P1, O26, C30
  - test-plan.md § Failure families names C30 for P1, but test-plan.md § Cases C30 has only the exact form: "eight words in a row from a source, a name from the account list, or a name in `never_write`".
- Finding: TR-033 from the testing review. C30 has no alternate forms or near miss, although P1 rests on it.
- Why it matters: A copied line that's wrapped differently, or a listed name in lower case, can get past a check that passes C30. Nothing tests seven words, which must not match.
- Suggested response: Add wrapped text, a change of case, and a seven-word near miss to C30.
- Corroborated by: the testing review

### PR-034: TR-034, No case covers a saved process ID that now belongs to another program

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-034`, about P6, O19, C22
  - plan.md says `analyze` "saves both process IDs and start times, so the next start after a crash ends the right agent". test-plan.md § Cases C22 has only the original agent still running, and test-plan.md § Failure families gives P6 only C32.
- Finding: TR-034 from the testing review. No case covers a saved process ID that now belongs to another program.
- Why it matters: Code that ignores the start time passes, and can end an unrelated program that now has the same process ID.
- Suggested response: Add a case where the saved process ID belongs to another process, which must keep running while the run is deleted.
- Corroborated by: the testing review

### PR-035: TR-035, No case covers a damaged `state.json` after a crash, or malformed decisions and exports

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-035`, about P10, C3, C44
  - test-plan.md § Failure families says P10 covers "wrong types and empty values in `sources.toml` and `candidates.json`". data-model.md also has `state.json`, `decisions.json`, and `discarded.json`, and spec.md FR-002 reads exports the developer made. FR-057 says the next start "MUST delete the run before it reads anything else".
- Finding: TR-035 from the testing review. No case covers a damaged `state.json` after a crash, or malformed decisions and exports.
- Why it matters: A crash can leave `state.json` cut short. If the next start fails on it, the evidence stays on the machine at every later start too.
- Suggested response: Add a cut-off `state.json` to C22, and malformed `decisions.json`, `discarded.json`, and export files to P10's cases.
- Corroborated by: the testing review

### PR-036: TR-036, P8's reason ignores macOS, which the plan targets and nobody has tried

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-036`, about P8, O18, O19
  - test-plan.md § Failure families marks P8 `no` because "the scripts name no agent". plan.md gives the target platform as "Linux and macOS terminals", and test-plan.md § Assumptions says "macOS and Windows weren't tried". The reason covers a second agent and not a second operating system. The CI jobs in .github/workflows/ci.yml run on `ubuntu-latest`.
- Finding: TR-036 from the testing review. P8's reason ignores macOS, which the plan targets and nobody has tried.
- Why it matters: Signals, terminals, file locks, and process start times are where the two systems can differ, and they're what the deletion relies on. Every case can pass with cleanup broken on macOS.
- Suggested response: Give P8 a row for macOS that runs C18 and C20 to C24 there, or have plan.md drop macOS as a target.
- Corroborated by: the testing review

### PR-037: TR-037, No case checks that the report says when the layout check didn't run

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-037`, about P2, O38, C42
  - research.md § 8 says that without `difftastic`, "the report says the check didn't run". test-plan.md § Failure families gives P2 five cases, and none skips that check.
- Finding: TR-037 from the testing review. No case checks that the report says when the layout check didn't run.
- Why it matters: For a language other than Python, a skipped layout check reads the same as one that found nothing, so a formatting change can look like a choice.
- Suggested response: Add a case with `difftastic` missing, and check that the report says so.
- Corroborated by: the testing review

### PR-038: TR-038, No case refuses a Gerrit export outside the example

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-038`, about O2, C1, FR-002
  - spec.md FR-002 says the skill "MUST read Gerrit reviews only in the made-up example". test-plan.md § Obligations O2 and § Cases C1 show only that Gerrit input is read.
- Finding: TR-038 from the testing review. No case refuses a Gerrit export outside the example.
- Why it matters: Code that accepts a Gerrit export on a real source list passes, although #1371's rules don't cover it.
- Suggested response: Add a case where a Gerrit export outside `--example` is refused.
- Corroborated by: the testing review

### PR-039: TR-039, SC-008 and SC-009 aren't cited by the obligations that show them

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-039`, about O57, O15, O60, SC-008, SC-009
  - test-plan.md § Obligations cites SC-001 to SC-007 and leaves out SC-008 and SC-009 from spec.md. O57 and O15 show the outcome of SC-008, and O60 shows SC-009, so only the reference is missing.
- Finding: TR-039 from the testing review. SC-008 and SC-009 aren't cited by the obligations that show them.
- Why it matters: Someone checking the success criteria against the plan would read two of them as uncovered.
- Suggested response: Add SC-008 to O57 and O15, and SC-009 to O60.
- Corroborated by: the testing review

### PR-040: TR-040, The wheel half of C47 can't fail before the code, but it's marked `yes`

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-040`, about C47
  - test-plan.md § Cases marks C47 `yes` under `Fails before`. Its first half, "the wheel leaves the folder out", already holds, since 1438-history-analysis-own-folder.md § Verified says "A test build during the design confirmed that a new top-level folder stays out of the wheel".
- Finding: TR-040 from the testing review. The wheel half of C47 can't fail before the code, but it's marked `yes`.
- Why it matters: The test can fail first only because the folder is missing, and the plan contract doesn't accept that as evidence.
- Suggested response: Split C47, and leave `Fails before` blank for the wheel half.
- Corroborated by: the testing review

### PR-041: Nothing detects missing commits, so a shallow clone passes as a whole project

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `history-use-follows-permission.md § Decision`, condition 5: "Every part of it could be copied, including its pull requests." Condition 2 covers another person's work "at any date"
  - `spec.md § FR-006`: a project is sent only if "every part of it was copied"
  - `plan.md § Before send`: the only incomplete parts it names are an export "missing a pull request" and a missing issue list. It never says how the scripts learn that a pull request is missing
  - `contracts/commands.md § analyze`: "Pull request 12 isn't in its export", with no source for the number 12
  - `docs/architecture/scans/1304-evaluation.md` at `ba5eee4a`, finding 4: a script there reported "a shallow clone whose earlier commits were missing" as a gap
  - A check on a made-up repository: with a first commit by one person and a second by another, `git clone --mirror` of a depth-1 clone exited 0, and `git log --all` listed only the second author
- Finding: If the developer lists a shallow clone, the mirror copy succeeds and hides the earlier commits along with their authors. The same applies to a branch that was never fetched, since the copy holds only what the local clone has. For pull requests, the plan requires a complete export but gives no way to tell that one is incomplete.
- Why it matters: The account check is what catches another person's work the developer forgot (threat I4). If the commits or pull requests that show it are absent, the project is sent to the model, and that can't be undone. It also breaks an accepted condition, so it's material under the test this pipeline names.
- Suggested response: Refuse a shallow or partial clone, and add a test for it. Say how a missing pull request is found, such as by comparing the export with a full list of numbers that the guide has the developer export. State what the scripts can't detect, such as an unfetched branch, and have the guide tell the developer to fetch everything first.
- Corroborated by: adversarial implementation, security and reliability

### PR-042: The agent's files have no fields for several labels #1371's script requires

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md § Following #1371's procedure`: `Choice.alternative`, `Choice.constraint`, and `Choice.independent` come from "The agent's notes and the developer's answers"
  - `data-model.md § Candidate, written by the agent`: `supports` and `against` are "Choices, each with a change ID and a quote". No field holds independence, or whether a piece is code or words
  - `data-model.md`: `alternative` is a field only on a question. A limit is `{choice, kind, source, date}`, with no list of kinds and no file named for it
  - `evidence_rules.py` at `ba5eee4a`: "Every label is required", and a choice counts only when `alternative` is `yes`, `constraint` is `none`, and `independent` is `yes`
- Finding: The plan maps each label to a source, but the files that would carry `alternative`, `independent`, `Record.kind`, `Record.disputed`, and `shaping_conflict` have no field that clearly holds them. A limit might carry a sign that contradicts an answer, but nothing says so. The script also takes several pieces for one choice, while a candidate holds one quote for each choice. The notes the plan points to are free text that no script can read reliably.
- Why it matters: An implementer has to invent the format between the agent and `_rules.py`. If a missing value becomes `unknown`, nothing ever counts. If it gets a default, a choice counts without the check #1371 requires.
- Suggested response: Add a choice record to `data-model.md` with its pieces and one field for each label, and say which value a missing field becomes. Point the plan's label table at those fields.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-043: The plan doesn't say which of the script's two results a candidate needs

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `docs/architecture/scans/1304-evaluation.md` at `ba5eee4a`, step 7: words count toward judgment and not toward coding, and "A message that describes the code can't stand in for it"
  - `evidence_rules.py` at `ba5eee4a`: `evaluate` returns separate `judgment` and `coding` results
  - `plan.md § After the agent ends`: `_finish.py` "asks `_rules.py` which choices count, and drops anything with fewer than three"
  - `data-model.md § Candidate, written by the agent`: `type` is `pattern`, `reasoning`, or `description`, with no link to either result
- Finding: The plan treats counting as one yes or no, but the procedure gives two. Nothing says that a `pattern` candidate needs three coding results, or that a `reasoning` candidate needs three judgment results.
- Why it matters: If the code uses the judgment result for both, three commit messages could support a rule about how the developer writes code. That breaks step 7, which this plan says it follows, and all of #1371's single-choice examples would still pass.
- Suggested response: State which result each candidate type uses, and add a case where three choices shown only in words don't support a `pattern` candidate.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-044: The agent has no way to report early AI help, and the stop note has no format

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md § FR-068`: "A sign found during the run MUST leave out the project, and the run MUST go on"
  - `data-model.md § Decision, in decisions.json`: `about` is "A choice, a candidate, or a question", so an answer can't be about a project
  - `plan.md § The analysis skill`: the agent writes `stopped.md` for private content or an ended permission, and nothing is said about AI help
  - `plan.md § Following #1371's procedure`: the reason for a discarded run comes from "The stop note's kind"
  - `data-model.md`: `stopped.md` is named only as "the stop note", with no kinds or format
  - `contracts/commands.md § analyze`: the one stop-note message says "The agent reported content that is or may be private"
- Finding: Two reports from the agent to the scripts are undefined. Nothing records that AI helped with a project, although `Source.ai_help` has to change to `helped`. The stop note has kinds that no artifact lists, and its only message is wrong for an ended permission or a deletion request.
- Why it matters: If the agent puts early AI help in the stop note, the whole run is deleted, which contradicts FR-068. If it puts the help in its notes, the project still counts. The kind of reason kept for a discarded run would also be a guess.
- Suggested response: Add a project-level entry to `decisions.json` for early AI help. List the stop note's kinds, say what an unreadable note does, and give each kind its message.
- Corroborated by: adversarial implementation, verification

### PR-045: Both commands clean up a leftover run before they check whether it is still open

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md § Before send`: "`analyze` first calls `_cleanup.py` to finish any deletion a crash left behind. It takes a file lock, so only one run is open at a time"
  - `plan.md § discard`: "It deletes any leftover `run/`. If a run is open, it sends that process the request to end, and waits for the lock"
  - `data-model.md § States`: a crashed run is one where "`run/` is still there and no process holds the lock"
  - `spec.md § Edge Cases`: with two runs at once, "The second one refuses to start"
- Finding: The plan puts cleanup before the lock in both commands. An open run also has a `run/` folder and a saved process ID, so only the lock tells it apart from a crashed one.
- Why it matters: If the code follows the plan's order, a second `analyze` ends the first run's agent and deletes its evidence instead of refusing. The developer loses the whole sitting.
- Suggested response: Have each command take the lock before any cleanup, and clean up only while holding it. Name where the lock file is, since it has to be outside `run/`. Have C31 check that the first run is still intact.
- Corroborated by: adversarial implementation, security and reliability

### PR-046: The plan doesn't say what identifies a tested agent or who adds one to the list

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md § FR-063`: "The made-up example itself is the only exception"
  - `plan.md § Before send`: `analyze` refuses an agent that "isn't on a short list of tested ones, except with `--example`", and the list starts empty
  - `data-model.md`: `agent` is "The command that starts the agent"
  - `quickstart.md § Run the example`: that command includes `CLAUDE_CONFIG_DIR` and `CLAUDE_CODE_TMPDIR`, which are what put the sessions in `run/agent/`
  - `plan.md § Order of work`, step 8: "Then the ten runs", with no step that fills the list
- Finding: The list could match a program name, a version, or the full command, and each one behaves differently. Matching `claude` alone also accepts a command without the two settings. In addition, the independent case isn't the built-in example, so `analyze` refuses it until someone adds the agent.
- Why it matters: The list is the control that keeps real history away from an untested agent. The check for a missing session catches the wrong command only after the content has been sent. The paid runs also stop after the first one, because the plan has no step for the code change they need.
- Suggested response: Say what an entry holds, and have it cover the session settings. Add a step after the first run that records the evidence, adds the entry through a reviewed commit, and then continues.
- Corroborated by: dependency and feasibility, security and reliability

### PR-047: Nothing makes the agent load the analysis skill

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `docs/architecture/design/1438-history-analysis-own-folder.md § Assumed`: "An agent started in the prepared folder loads the copied skill and none of this repository's instructions"
  - `data-model.md`: the skill is copied to `prepared/analysis-skill/`
  - `wfctl/cli.py`, in the comment on its Claude install: `.claude/skills/<name>` is "Claude's native discovery path"
  - `quickstart.md § Run the example`: the command ends in `claude` with no prompt, and step 3 says only "Ask it to analyze the changes"
  - `plan.md § Risks`: doesn't list the assumption
- Finding: The design record assumes that the agent loads the copied skill, but the folder isn't the one Claude Code searches, and neither the command nor the guide points the agent to it. The plan carries the assumption without naming it.
- Why it matters: An agent without the skill is the bare request from the research, which saved four unconfirmed preferences. It would also not know to write a stop note. The first chance to notice is a paid run.
- Suggested response: Say how the skill reaches the agent, such as a first prompt that `analyze` passes with the skill's path. Test that the stand-in agent receives it, and add the assumption to the risks.
- Corroborated by: dependency and feasibility

### PR-048: The two runs on the earlier histories can't test what they're meant to

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md § Validation Strategy`: the ten runs include "two on the earlier histories"
  - `design.md § Key Assumptions to Validate`: "The new reasoning step doesn't make the pattern results worse. Run it on the two earlier histories."
  - `docs/architecture/scans/1438-experiment/first_history.sh`: `ledger` has a commit and a coauthor line from Tomas Lind and a client's confidential file
  - `docs/architecture/scans/1438-experiment/harder_history.py`: `billing` is "a team project with a written guide", with commits by Olu Bankole. `almanac` is the only solo project, and one of its nine commits is from 2023
  - `plan.md § Order of work`, step 8: the runs go "in the order `contracts/validation.md` gives", and that contract gives no order for the runs
- Finding: FR-006 refuses `ledger` and `billing`, and `atlas` has no permission. That leaves two commits in the first history and eight in the harder one. For example, only one of the four named-error changes in the harder history is left, so that pattern can't reach three choices.
- Why it matters: The maintainer would pay for two runs whose results can't be compared with the research, and the assumption they were meant to check stays unchecked. The order also matters, because the first run has to show where the sessions go.
- Suggested response: Drop the two runs, or replace them with a made-up history that fits the first version's limits. Then list the runs in order in `contracts/validation.md`. TR-025 covers the count and the missing cases, so settle both together.
- Corroborated by: requirements and traceability, dependency and feasibility

### PR-049: Two rules on what is sent and stored have no approach in the plan

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md § FR-011`: the prepared material "MUST replace people's names and email addresses with roles, and MUST leave out where each project is"
  - `spec.md § FR-012`: `analyze` refuses a private folder inside "a synced folder it recognizes"
  - `plan.md § While the agent runs`: `_prepare.py` writes the material and starts the agent, with nothing about replacing names
  - `research.md`, `data-model.md`, and `contracts/commands.md`: none of them mentions replacing names, or lists the synced folders
- Finding: No planning artifact says how names are found, which text they're replaced in, or what role each one gets. The accounts list has addresses and logins, but a commit message can use a first name. The plan also doesn't say which synced folders the scripts recognize.
- Why it matters: An implementer has to choose between replacing only the author lines and replacing names everywhere. The first can send names to the model. The second can change code that a quote is later checked against. The synced folders matter because the record lists that threat (I6) under what the scripts must catch.
- Suggested response: Say which fields and text are changed, where the names come from, and that quotes are checked against the changed text. List the synced folders the first version recognizes.
- Corroborated by: requirements and traceability, security and reliability

### PR-050: One scenario has the report quote the developer's old text, which FR-061 forbids

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md § User Story 4`, scenario 1: a reason the developer wrote once "appears as a hypothesis quoting them, with a question"
  - `spec.md § FR-061`: the two files "MUST hold no code, message, or comment copied from a source"
  - `history-use-follows-permission.md § What's temporary, and what stays`: "Neither one holds copied code, messages, or comments"
  - `design.md § Reasoning and mental models`: "A hypothesis in plain words, with the commit ID, and a question"
  - `plan.md § After the agent ends`: refuses text with "eight words in a row from the prepared material"
- Finding: The scenario asks for a quote from the history, and the requirement, the record, and the design don't allow one. The plan follows the requirement without mentioning the scenario. This is a MAJOR rather than a BLOCKER because the accepted record settles which side is right.
- Why it matters: A test written from the scenario puts copied text in a file that's kept after the run. The eight-word check wouldn't stop a shorter quote.
- Suggested response: Reword the scenario to match the design: plain words, the commit ID, and a question.
- Corroborated by: requirements and traceability

### PR-051: The account-name check can match only the developer's own names and tools

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md § After the agent ends`: refuses text with "a name from the account list"
  - `plan.md § Before send`: if an account "is or may be another person's, it deletes the run"
  - `spec.md § FR-061`: the files must not name "another person, a client, or an employer"
- Finding: By the time the agent ends, every other person's account has already ended the run. The list then holds only the developer's accounts and those in `not_people`.
- Why it matters: The check can't catch another person's name, but it can block harmless text, such as a login that is also a common word. Someone reading the plan would think it protects more than it does.
- Suggested response: Drop the account-list half and rely on `never_write` and the reminder, or say which names it's for.
- Corroborated by: scope and simplicity

### PR-052: The message for another person's account leaves out the required list

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md § FR-022`: after any deletion except the ones it names, the command must give the reminder and the list of what it can't remove. Another person's account isn't one of the exceptions
  - `contracts/commands.md § analyze`: that row ends with "Start again without ledger.", with no list after it, while the stop-note row adds one
  - `spec.md § FR-019`: the source list is deleted with its run
- Finding: The contract gives no list for this deletion or for the one where no session is found. The message also tells the developer to start again without saying that they need a new `sources.toml`.
- Why it matters: The contract and the requirement would give different output, and the tests for each would disagree.
- Suggested response: Add the list to both rows, or add an exception to FR-022 for a run that sent nothing. Tell the developer that they need to write a new source list.
- Corroborated by: requirements and traceability

### PR-053: The light verify run selects no tests for the new folder

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md § Source Code`: changes `verify_light` only to list the new folder
  - `.github/scripts/changed_tests.py`: maps `wfctl/`, `.github/scripts/`, `live_scenarios/`, and `tests/`, and "Any other file selects no tests"
- Finding: A change to `history_analysis/_finish.py` alone selects nothing, so the light run passes without running `tests/test_history_analysis_finish.py`.
- Why it matters: A review fix can break the module with a passing light run. The full run before the PR still catches it, so the failure is only delayed.
- Suggested response: Add `changed_tests.py` and its test to the files that change, with a mapping for the new folder.
- Corroborated by: verification

### PR-054: The design still lists both records as open questions

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md § Open Questions`: "The maintainer still has to accept both architecture records. The plan review waits for that."
  - `design.md § Boundaries and Ownership`: "The maintainer accepted both on 2026-12-29"
  - Both records have `status: accepted`
- Finding: The design gives two answers on whether the records are accepted. The plan has the current one.
- Why it matters: An agent that reads only the open questions would stop and wait for a decision that was already made.
- Suggested response: Delete the first open question.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

Each finding is listed beside the requirement it affects most.

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, SC-001 | § Order of work, step 6 | PR-025, PR-047 |
| FR-002 | § Project Structure, `_git.py` and `_exports.py` | PR-038 |
| FR-003, FR-036, FR-037 | § After the agent ends, and `data-model.md` | covered |
| FR-004 | § Before `send` | PR-010, PR-041 |
| FR-005, FR-006, FR-009 | § Before `send` | PR-011, PR-017, PR-041 |
| FR-007, FR-008, FR-059, FR-076 | § Before `send` | PR-015, PR-016, PR-018 |
| FR-010 | `contracts/commands.md`, step 4 | named only as "file type" |
| FR-011 | none | PR-049 |
| FR-012 | `contracts/commands.md`, step 2, and `data-model.md` | PR-014, PR-049 |
| FR-013, SC-002 | § Project Structure, `_terminal.py` | PR-002 |
| FR-014, FR-054, FR-055, FR-056, SC-003 | § While the agent runs, and § After the agent ends | covered |
| FR-015, FR-021 | § While the agent runs, and § The analysis skill | PR-012, PR-044 |
| FR-016, FR-067 | § `discard` | PR-045 |
| FR-018 | `data-model.md`, `discarded.json` | PR-044 |
| FR-019, FR-040, FR-062 | § Before `send` | PR-030, PR-045 |
| FR-022 | `contracts/commands.md` | PR-052 |
| FR-023, FR-060, FR-069, SC-008 | § Before `send`, and `_rules.py` | PR-005, PR-010, PR-022 |
| FR-024, FR-025 | § The analysis skill | PR-020, PR-042 |
| FR-026, SC-004 | § Following #1371's procedure | PR-021, PR-042, PR-043 |
| FR-027, FR-030, FR-032, FR-033, FR-074 | § The analysis skill, and `data-model.md` | PR-007, PR-008, PR-009, PR-023, PR-050 |
| FR-028, FR-029, FR-075 | § The analysis skill, and § Order of work, step 6 | PR-037, PR-042 |
| FR-031, FR-038, SC-007 | § After the agent ends | PR-032, PR-043 |
| FR-034, FR-035, FR-039, FR-070, FR-071, SC-009 | § After the agent ends | PR-001, PR-006, PR-028, PR-029 |
| FR-041, FR-042, FR-064, FR-065 | § Using the result later | PR-024 |
| FR-043 to FR-049, SC-005, SC-006 | § Validation | PR-003, PR-048 |
| FR-050, FR-051 | § Project Structure, and the summary | covered |
| FR-053 | § Risks | covered |
| FR-057 | § Before `send`, and § While the agent runs | PR-034, PR-035, PR-045 |
| FR-058 | § Before `send` | PR-041 |
| FR-061, FR-066, FR-072 | § After the agent ends | PR-033, PR-050, PR-051 |
| FR-063 | § Before `send` | PR-031, PR-046 |
| FR-068 | § Before `send` | PR-019, PR-044 |
| FR-073 | § Before `send` | PR-026 |

## Assumptions challenged

- An agent started in the prepared folder loads the analysis skill. The design record states it, and the plan doesn't (PR-047).
- A local clone holds the project's full history. No artifact states it (PR-041).
- A real agent's sessions stay in `run/agent/` and can be deleted. The plan states it, tests it in the first paid run, and refuses real projects until then.
- #1371's script reaches `main` at the path and with the labels it has now. The plan states it and makes the work that needs it wait.
- Eight words in a row is a useful limit for copied text. The plan calls it a starting point and checks it against the example.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- One command stays open for the whole run, so something is always there to delete the evidence. The plan explains why separate commands would fail.
- The result moves to its final place only after the deletion succeeds, and a crash before that deletes the run.
- Cleanup is built before anything that makes evidence, and the work that needs #1371 is kept apart from the work that doesn't.
- `_rules.py` is the one place that uses #1371's script, and its stand-in refuses everything until the script merges.
- There are no new dependencies, and nothing is built for the deferred capabilities.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
