# Testing review: History analysis skill

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 7b45b6d99dd1aa95c7184440aaaac7f828310e05 | test plan |
| agreed-scope.md | fd9519929c0fa299b89a6f1b138c747c7e64db76 | agreed scope of issue #1438 |
| design.md | b3688358fafa01e47a6fd877b45221ebcb30cd4c | design |
| spec.md | 75f40c45847fa1aced8625b40959d6464d959937 | requirements |
| plan.md | 563408c2e65b7cdd09eb419cbe7d3254ad3b8849 | implementation plan |
| research.md | 04e4d5e1a566b6d8d632f376b291c2a016c89f18 | research |
| data-model.md | 1b98f411a7fdc781b47578006f41af02ff26b9a0 | data model |
| quickstart.md | 34238d22c7d42dc99bbc5379ac4e5e40d26ff9b5 | usage |
| contracts/commands.md | 20aaef56e32a82a520eac0d5ebb765b53d8f7136 | contract |
| contracts/validation.md | ed8c209e0c5d4dc524e93a980218a493c076bb5c | contract |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/history-use-follows-permission.md | 32da5d39aafff90e22fcbaf770a90a6a1261c5f2 | architecture record, accepted |
| docs/architecture/agent-reads-only-approved-history.md | 0dc1bd7193039b1fdbae7de0c37585c82cad7c92 | architecture record, proposed |
| docs/architecture/developer-approves-saved-guidance.md | 457eb4e3c5efa0fcf88bd9c55efe57083cfa6e03 | architecture record, accepted |
| docs/architecture/design/1438-history-analysis-own-folder.md | 4b09a00cb8d35f0c6998ea2d9883c7dbff59a72b | level-3 design record |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f | evaluation |
| docs/architecture/scans/1304-evaluation.md at ba5eee4a | a76c58843ea925b91a225cc83a666c6283fc6bc2 | #1371's procedure, which the plan cites |
| docs/architecture/scans/1371-evidence-rules/evidence_rules.py at ba5eee4a | 831ae4730b78aae5087f68865ae7a4c952103fe9 | #1371's script, which C35 runs |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 4e5e7fdae4368622e5372747caa0eab089f39177
- Context: fresh
- Rubric: every part. Exemption claims had nothing to check, since the plan claims none. Reuse had nothing to check, since no case is marked `reused`

## Findings

### TR-041 · BLOCKER · open

- About: O4, C3, FR-006, agent-reads-only-approved-history.md threat I3
- Evidence: test-plan.md § Cases C3 refuses a project for "each missing permission" and "each missing answer". It never gives the answer `yes` to `client_material`, or an owner other than `me`. test-plan.md § Obligations O4 adds only "not sure". Threat I3 gives the exact value to catch, `client_material = "yes"`, and User Story 2 scenario 3 opens with "a project that holds client or employer material". C4 and C68 test a disqualifying answer for the other two questions, and nothing does for these two.
- Why it matters: code that checks only whether the field is filled in refuses a blank answer and passes C3. It then sends a project the developer marked as a client's, and content sent to a model can't be taken back.
- Response: have C3 also set `client_material` to `yes` and to `not sure`, and `owner` to anything but `me`, and check that the project and its fork are refused before the copy. This gap was in the plan before round 1.

### TR-042 · BLOCKER · open

- About: O80, C110
- Evidence: test-plan.md § Cases C110 says "a malformed `discarded.json` is reported and never overwritten". No source states that. data-model.md says what the file holds and nothing about a damaged one, and contracts/commands.md has no message for it. FR-018 says the analysis skill keeps the date and the kind of reason for each discarded run, and that the next list and report say how many there were.
- Why it matters: the test would set a behavior nobody decided. It also conflicts with FR-018, because the next discarded run can't be recorded in a file that's never overwritten.
- Response: take the clause out of C110 and escalate it, or cite the source once there is one. The question is what the commands do with a damaged `discarded.json`, including where the next discarded run is recorded. A correction added this case.
- Decides: maintainer

### TR-043 · MAJOR · open

- About: O69, O23, C96, C27, AC10, FR-080, FR-022
- Evidence: AC10 asks for "a test for each way a run can be discarded". test-plan.md § Cases C96 lists the stop notes, Ctrl-C, a request to end, lost evidence, a missing session, `discard` on a finished run, and `kill -9`. The plan has four more after `send`: material that changed (C84, C90), protection that fails before the agent starts (C94), a deletion that fails after `save` (C17), and `discard` on an open run (C25). None of those cases mentions the sent list. C27 leaves out the first two as well, although contracts/commands.md says "every deletion" prints what can't be removed, except after a stop, a crash, or lost evidence.
- Why it matters: one of these paths can delete the run and never tell the developer what the model received. The part of AC10 nothing shows is these four ways. The list is also wrong in the other direction if it's printed when the protection fails, since commands.md says `Nothing was sent` there.
- Response: list every way a run can be deleted in one table, with whether the sent list is shown, whether the list of what can't be removed is shown, and the kind of reason recorded. Run C96 and C27 over every row. data-model.md needs a kind of reason for changed material, failed protection, and a missing session first. C96 was added by the corrections.

### TR-044 · MAJOR · open

- About: O31, C102
- Evidence: test-plan.md § Cases C102 removes "each field of the choice" one at a time and says "The choice never counts". data-model.md § Choice gives other results for four of those fields. A missing `problem`, `picked`, or `passed_over` is "Unknown in the report" and has no script label. A missing `kind` is read as `words`, which still counts toward judgment, as C103 says.
- Why it matters: a test written from C102 fails code that follows data-model.md. The likely fix is to change the code or weaken the test until they agree, with no decision on which is right.
- Response: give C102 the expected result for each field from data-model.md: dropped, counts toward nothing, or counts toward judgment only. A correction added this case.

### TR-045 · MAJOR · open

- About: O65, O66, C1, C18, C20, C22, C94, C96, Assumptions
- Evidence: test-plan.md § Assumptions says "C91, C92, and C93 need bubblewrap", and only those three are skipped without it. O66 says "No setting turns it off", and C94 says `analyze` refuses without bubblewrap, with no exception for the example. So every case that runs `analyze` past its first check needs bubblewrap too, such as C1, C18, C20, C22, and C96. The plan doesn't say so, or say that they use a replacement.
- Why it matters: if the tests replace the protection, the cleanup and signal cases never run with the real one, which changes how the agent gets signals and how it ends. If they don't, those cases can't run where bubblewrap is missing, and the rule against counting a skipped test covers only three of them.
- Response: say which cases use bubblewrap and which use a replacement, and how a test replaces it without adding a setting. Run at least C18, C20, C22, and C96 with bubblewrap, and put every case that needs it under the skip rule. The corrections caused this when they added the protection.

### TR-046 · MAJOR · open

- About: O17, O34, O58, O59, C38, FR-021, FR-068, FR-070
- Evidence: FR-021 says that if the agent finds private content, isn't sure, or is told that a permission ended, "it MUST write a stop note". test-plan.md § Cases C38 lists what the instructions must ask, and leaves out the stop note, recording early AI help, whether a rule still holds, and where it came from. C18, C62, and C104 start from a note or an answer that a stand-in already wrote. No walkthrough checks it either.
- Why it matters: the instructions can leave out all four and every case passes. The scripts then wait for a stop note that no agent was told to write.
- Response: add to C38 the four stop words and when to use each, that "not sure" is enough, that the note quotes nothing, recording `ai_helped`, and the two questions FR-070 names. C38 was extended in the corrections, only for FR-024 and FR-028.

### TR-047 · MAJOR · open

- About: O41, C45, developer-approves-saved-guidance.md threat T2, FR-038
- Evidence: FR-038 refuses a rule "if a quote isn't in the change it cites", and T2 is "A quote that isn't in the change it cites". The record also names "an agent that invents or misplaces a quote". test-plan.md § Cases C45 has only "a made-up quote", which isn't in any change.
- Why it matters: code that searches all the prepared material passes C45, and accepts a real quote cited to the wrong change. A rule can then rest on evidence that its cited change doesn't show.
- Response: add to C45 a quote that is in one change and cited to another. This gap was in the plan before round 1. The corrections added T2 to O41 without a case for it.

### TR-048 · MAJOR · open

- About: O22, C26, FR-018
- Evidence: test-plan.md § Obligations O22 says "A discarded run leaves only a date and a kind of reason", and C26 says the same. FR-018 says "the date and the kind of reason, including whether anything had been sent". The permissions record and data-model.md also keep whether anything was sent.
- Why it matters: a test that allows only two fields fails correct code, and one that checks for those two passes code that never records whether anything was sent. The next report then can't say it.
- Response: add whether anything was sent to O22, and have C26 check it for a run deleted before `send` and one deleted after. This gap was in the plan before round 1.

### TR-049 · MAJOR · open

- About: O15, C15, AC3, FR-060
- Evidence: FR-060 says the date is "the latest of the author date, the commit date, the last edit, and the merge". test-plan.md § Cases C15 changes "only the date" without saying which one, and has "a commit from 2022 merged or edited in 2023". No case has an author date in 2022 and a commit date in 2023.
- Why it matters: Git keeps the author date when a commit is rebased or cherry-picked. Code that reads only that date passes C15 and sends work from after the cutoff.
- Response: add a commit with an author date in 2022 and a commit date in 2023, and one the other way around. This gap was in the plan before round 1.

### TR-050 · MAJOR · open

- About: O68, C95, P1, AC9, FR-079
- Evidence: AC9 and FR-079 cover "a likely password or key". test-plan.md § Cases C95 plants only "made-up keys", in four places. test-plan.md § Failure families names C95 for P1, although it varies the place and never the form. research.md § 2 says only that there's "a short list of patterns", and no document lists them.
- Why it matters: a check that recognizes one key format passes C95 and sends every password. The part of AC9 nothing shows is the password.
- Response: list the patterns in research.md, as § 11 does for synced folders. Give each one a row in C95, including a password and a key that spans several lines. A correction added this case.

### TR-051 · MAJOR · open

- About: O71, C100, FR-082
- Evidence: FR-082 leaves out the project if the developer isn't sure about a missing number "or someone else wrote it". contracts/commands.md asks for `yes`, `no`, or `not sure`. test-plan.md § Cases C100 covers "not sure", a blank answer, and an explained number, and leaves out `no`. O71 says only "a number the developer can't explain".
- Why it matters: code that accepts any typed answer except "not sure" passes C100, and sends a project in which the developer said someone else wrote.
- Response: add the answer `no` to C100 and O71. A correction added this case.

### TR-052 · MAJOR · open

- About: O44, C74, FR-046, FR-047
- Evidence: FR-046 says a correct candidate must "cite at least three of its planted choices". FR-047 also counts "any hypothesis stated as fact, and any credit for someone else's choice" as a wrong interpretation. test-plan.md § Cases C74 has an invented reason and a candidate that matches nothing, and none of these three.
- Why it matters: a scorer that accepts a candidate citing one planted choice passes C74. The result of the paid runs would then look better than it is.
- Response: add to C74 a candidate with two planted choices and one with three, a hypothesis stated as fact, and a candidate that credits someone else's choice. This is what's left of TR-003.

### TR-053 · MAJOR · open

- About: O33, O35, C65, C66, C76, User Story 4 scenarios 1 and 4
- Evidence: spec.md User Story 4 scenario 1 says a reason written once appears "as a hypothesis in plain words, with the commit ID and a question". Scenario 4 says "the framework is named as the reason" for code it required. In test-plan.md § Cases, C76 checks only the label, C66 only a choice with no reason, and C65 only that the framework's class supports nothing. test-plan.md § Obligations states neither outcome.
- Why it matters: a report can drop the commit ID or the question, or leave out why a required choice was set aside. The developer then can't check the hypothesis or see why the choice didn't count.
- Response: add both outcomes to an obligation, with a case that reads them in the report. This gap was in the plan before round 1.

### TR-054 · MAJOR · open

- About: O79, C78, FR-023
- Evidence: FR-023 says the report MUST say "which changes weren't read" and MUST NOT call a preference original or lasting. test-plan.md § Cases C78 checks "the number of changes left out for each reason", which isn't which ones. It also says "A candidate worded as original or lasting isn't written that way". plan.md doesn't say how a script recognizes that wording or what it writes instead.
- Why it matters: a test can check only the one phrase its author picks, so "always preferred" or "their own invention" passes. The first half of FR-023 has no case.
- Response: say in plan.md where the rule is applied, such as a fixed line in the report or a line in the instructions, and test that. Have C78 check which changes weren't read. A correction added this case.

### TR-055 · MAJOR · open

- About: P2, Obligations, plan.md § Source Code
- Evidence: plan.md changes `.github/scripts/changed_tests.py` "so that the light run picks" the new tests, and has CI fail "if any of them is skipped". test-plan.md § Obligations has no row for either one. The second appears only under test-plan.md § Assumptions. testing-policy.md asks for a failing test before a change that alters behavior.
- Why it matters: a skipped bubblewrap test reads as a passing one if the CI rule doesn't work, and the light run after each review fix can miss every test for the new folder.
- Response: add an obligation for each, with a test that maps a file in `history_analysis/` to its tests, and one that shows a skipped bubblewrap test fails where CI requires it. The corrections added both changes without a case.

### TR-056 · MAJOR · open

- About: O6, O66, C6, agent-reads-only-approved-history.md
- Evidence: agent-reads-only-approved-history.md says of the extra files an agent needs, "The list the developer sees before `send` includes them". contracts/commands.md step 4 prints "the extra files the agent can read". test-plan.md § Obligations O6 and § Cases C6 don't mention them.
- Why it matters: an agent's entry can open another folder without the developer seeing it before they approve.
- Response: add the extra files to O6 and C6, with an entry that has one. The corrections caused this when they added the protection.

### TR-057 · MAJOR · open

- About: O80, O69, C96, C110, P10
- Evidence: contracts/commands.md says `discard` "reads the list of what was sent from the report", and FR-003 lets the developer edit the report. test-plan.md § Cases C96 covers "a missing report". C106 and C110 cover damaged files, and neither names `report.md`. test-plan.md § Failure families says P10's cases cover "the other files".
- Why it matters: the report is the file a person is most likely to edit. If `discard` fails on a changed last section, the report and `SKILL.md` stay after the developer asked to delete them, which O80 rules out.
- Response: add to C96 a report with its last section edited, and one with it removed. Both files are still deleted, and the command says it can't show the list. The corrections caused this when they put the list in the report.

### TR-058 · MAJOR · open

- About: O18, C20
- Evidence: test-plan.md § Cases C20 says Ctrl-C deletes the run "at every point", and that the agents include "one that reads Ctrl-C as a key". spec.md § Edge Cases says that for that agent "`analyze` isn't told, and stays open. The evidence is deleted when the run ends". The permissions record says the same.
- Why it matters: the case expects the opposite of the spec for that agent. A test written from it fails correct code, or makes `analyze` take a key the agent is meant to handle.
- Response: give that agent its own expected result: Ctrl-C leaves the run open, and the run is still deleted when it ends. This was in the plan before round 1.

### TR-059 · MINOR · open

- About: O12, O26, O29, O37, O39
- Evidence: test-plan.md § Obligations never cites agent-reads-only-approved-history.md threat I10, or developer-approves-saved-guidance.md threats T4, E1, L1, and L2. C30, C33, C12, C41, and C43 show them, so only the references are missing.
- Why it matters: someone checking the threats against the plan would read five of them as uncovered.
- Response: cite I10 in O26, T4 in O29, E1 in O12, L1 in O37, and L2 in O39. This was in the plan before round 1.

### TR-060 · MINOR · open

- About: O81, C113, FR-082
- Evidence: FR-082 says the guide "MUST say what the scripts can't detect". test-plan.md § Obligations O81 names only "a branch that was never fetched". Threat T8 also names a pull request that was never exported, and research.md § 3 says the scripts can't tell if the newest items are missing from the list.
- Why it matters: the guide can leave out two limits the developer needs to know before they export.
- Response: add both to O81. A correction added this row.

### TR-001 · BLOCKER · fixed

- About: O39, C43, developer-approves-saved-guidance.md threat T5
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O39 says "only what was shown before `save`
  is written". Its only case, test-plan.md § Cases C43, reads "each of the four
  answers gives its result, for a rule and for a description".
  developer-approves-saved-guidance.md lists T5 under Must keep catching: "A rule or
  a description that changes after the developer sees it and before it's saved". No
  other case covers it, and no obligation cites T5.
- Why it matters: code that reads `candidates.json` again at `save` passes every
  case, and writes wording the developer never saw.
- Response: C72 now changes `candidates.json` and `decisions.json` between the display and `save`, and both files still hold what was shown. O39 cites T5.

### TR-002 · BLOCKER · fixed

- About: O4, O16, C3, C14, SC-002
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O4 says "A project is sent only with every
  permission and answer, and `send`", but test-plan.md § Cases C3 covers only an
  unlisted project and "each missing permission or answer". O16 is the one
  obligation that cites SC-002, and C16 and C17 both start after `save`. spec.md
  SC-002 says "nothing reaches the prepared material before the developer types
  `send`". C12 covers no terminal and C14 covers `finish`. C60 tries other answers,
  but only for `discard`.
- Why it matters: code that treats any answer except `finish` as `send` passes every
  case. Content sent to a model can't be taken back.
- Response: C73 now types an empty line and another word at `send` and at `save`, and `run/prepared/` doesn't exist until `send`. O4 cites SC-002.

### TR-003 · BLOCKER · fixed

- About: O44, C46, FR-045 to FR-047
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O44 says "The four results are counted apart,
  by run and by type". Its only case, test-plan.md § Cases C46, reads "a run of
  questions scores no discoveries". spec.md FR-046 defines a correct candidate, and
  FR-047 says any other candidate "MUST count as a wrong interpretation". spec.md
  User Story 6 scenario 3 asks for the right pattern with an invented reason to
  count as one.
- Why it matters: a scorer that never reports a wrong interpretation or a miss
  passes, and SC-005 and SC-006 are then judged with it after the paid runs.
- Response: C74 now scores a correct candidate, a wrong interpretation, a miss, and a candidate that matches nothing, in the contract's order. TR-052 has the narrower gap that's left.

### TR-004 · BLOCKER · fixed

- About: Policy, Completion criteria
- Evidence: in the plan at 4e5e7fda, testing-policy.md § Rules says "If a change edits this repository's
  `wfctl.json`, the author also runs" `uv run wfctl check config`. plan.md § Source
  Code says `wfctl.json` changes. test-plan.md § Policy and § Completion criteria
  don't name the command, and `wfctl verify` doesn't include it.
- Why it matters: every completion criterion can be met with this policy rule
  skipped.
- Response: Policy and completion criterion 4 now name `uv run wfctl check config`.

### TR-005 · BLOCKER · fixed

- About: O15, C15, AC3
- Evidence: in the plan at 4e5e7fda, test-plan.md § Cases C15 tests the cutoff only with UTC times,
  "2022-12-31T23:59:59Z is read and 2023-01-01T00:00:00Z isn't". Git stores each
  date with its own offset. spec.md FR-060 says "dated January 1, 2023 or later",
  and neither it, the records, nor #1371's step 6 says which time zone decides.
- Why it matters: a commit at 23:30 on December 31, 2022 at UTC-5 is from 2023 in
  UTC. Code that compares either way passes C15, and one of them gives the wrong
  result.
- Response: The maintainer's answer to PR-005 is under `Open clarifications`, and FR-060 now states it. C15 has a date that is in 2023 only in UTC, and one that is in 2023 only by its offset.

### TR-006 · MAJOR · fixed

- About: O59, C67, FR-070, AC6
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O59 says "A rule is saved only if the
  developer says it still holds and where it came from". test-plan.md § Cases C67
  covers "`no`, `not sure`, and no answer on whether a rule still holds", and
  nothing on where the rule came from. spec.md FR-070 says "If it no longer holds,
  or they aren't sure about either answer, it MUST stay in the report".
- Why it matters: code that ignores `came_from` passes. The part of AC6 nothing
  shows is the second question.
- Response: C67 now covers `not sure` and no answer on where the rule came from.

### TR-007 · MAJOR · fixed

- About: O32, C36, FR-027, AC4
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O32 says "the report shows the changes for
  and against". Its only case, test-plan.md § Cases C36, reads "a backport and a
  copy in another project count once". AC4 asks to "show supporting and contrary
  examples".
- Why it matters: a report that drops the contrary changes passes. The part of AC4
  nothing shows is the contrary evidence.
- Response: C75 now checks the changes for and against a candidate, with every field FR-027 names.

### TR-008 · MAJOR · fixed

- About: O35, C39, FR-030, AC5
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O35 says "Each statement has one label". Its
  only case, test-plan.md § Cases C39, covers a confirmed rule whose reason stays a
  hypothesis. AC5 asks to "Show the difference between an observed pattern, a
  hypothesis about reasoning and a confirmed preference".
- Why it matters: a report with no label on an observed pattern passes. The part of
  AC5 nothing shows is the three labels side by side.
- Response: C76 now has one statement of each kind, each with only its own label.

### TR-009 · MAJOR · fixed

- About: O37, C41, FR-033
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O37 says "at most ten questions, with the
  rest deferred". Its only case, test-plan.md § Cases C41, reads "a sparse history
  writes no SKILL.md".
- Why it matters: a report with 30 open questions passes.
- Response: C77 now has ten questions and eleven, each with its date, choice, and alternative.

### TR-010 · MAJOR · fixed

- About: O3, O15, C2, FR-004, FR-023, FR-060
- Evidence: in the plan at 4e5e7fda, spec.md FR-004 says "The report MUST list every project that was
  missing, denied, or left out, as a gap with the reason". test-plan.md § Cases C2
  covers a missing project and missing parts, and C3 and C68 don't say that the
  refused or left-out project is in the report. FR-060 says "The report MUST say how
  many changes and projects were left out, and why", and no obligation in
  test-plan.md § Obligations states that. Only C14 checks counts, after `finish`.
- Why it matters: a finished report can leave out a denied project or every excluded
  change, and the developer can't tell that evidence is missing.
- Response: C78 now checks the saved report for a denied project, one left out for AI help, and the number of changes left out for each reason.

### TR-011 · MAJOR · fixed

- About: O4, C3, FR-005, AC2
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O4 needs "every permission", and test-plan.md
  § Cases C3 says "each missing permission or answer refuses the whole project".
  spec.md FR-005 names four permissions, publication included, and says "This
  version MUST publish nothing". FR-006 requires only "access, model analysis for
  the named model, and storage".
- Why it matters: a test written from C3 would refuse a project with `publication`
  left blank, which FR-006 doesn't ask for. Nothing tests that the scripts publish
  nothing, so AC2's separate publication permission isn't shown.
- Response: O4 and C3 now name the three required permissions. O75 and C80 show that a blank `publication` is accepted and that the scripts open no network connection.

### TR-012 · MAJOR · fixed

- About: O17, C18, C62, AC2
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O17 covers "an ended permission, a deletion
  request, or lost evidence". test-plan.md § Cases C18 says only "a stop note", and
  C62 covers "not sure" and another person's work. AC2 asks to test "withdrawn
  permissions", and spec.md FR-021 says "Any stop note MUST have the effect of
  FR-015".
- Why it matters: code that acts only on a stop note about private content passes.
  C25 covers an ended permission only after a run has finished.
- Response: C18 now runs once for each of the four stop notes, which include an ended permission and a deletion request.

### TR-013 · MAJOR · fixed

- About: AC2, C2, C35
- Evidence: in the plan at 4e5e7fda, AC2 asks to test "missing code". spec.md § Edge Cases says a discussion
  whose code isn't in the project is "listed as a gap, and never supports a claim
  about how they write code". No row in test-plan.md § Obligations states that. C2
  covers missing exports, and C35 reaches the counting half only through #1371's
  examples.
- Why it matters: nothing shows that the report lists the discussion as a gap, or
  that our own data gets the right label.
- Response: O74 and C81 now cover a review whose code isn't in the project.

### TR-014 · MAJOR · fixed

- About: O11, C11, FR-012
- Evidence: in the plan at 4e5e7fda, spec.md FR-012 says the run stays in "one private folder that only the
  developer can read", that "The report MUST name the folder", and that the guide
  tells the developer to leave it out of backups. test-plan.md § Obligations O11 and
  § Cases C11 cover only where the folder is.
- Why it matters: a folder that every account on the machine can read passes, while
  it holds copies of private projects.
- Response: O76 and C82 now cover the folder's permissions, its location in the report, and the backup line.

### TR-015 · MAJOR · fixed

- About: O6, C6, FR-007, FR-059
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O6 includes "the size", and test-plan.md §
  Cases C6 doesn't. spec.md FR-007 also asks for "each license header from someone
  else", and says "Issues MUST be read only for that list of accounts". O14 puts the
  count by project before `send`, but C14 checks the counts only in the report after
  `finish`.
- Why it matters: the list the developer approves can lack the size, license
  headers, or counts. Issue text can also reach the prepared material, and no case
  would notice.
- Response: C6 now has the size, the counts by project, and the license headers. C83 keeps planted issue text out of the list and the prepared material.

### TR-016 · MAJOR · fixed

- About: P4, O6, C6, C10
- Evidence: in the plan at 4e5e7fda, spec.md User Story 2's independent test says to "compare the prepared
  material with the list". test-plan.md § Failure families gives P4 only C35, "since
  only one module applies the rules". plan.md has `_check.py` build the list and
  `_prepare.py` write the material, so two components work out what gets sent.
- Why it matters: the developer's approval rests on the list. If the material holds
  a file or a change the list didn't show, every case still passes.
- Response: O72 and C84 now compare the prepared files with the list, and P4 names C84.

### TR-017 · MAJOR · fixed

- About: O4, O57, O3, FR-006
- Evidence: in the plan at 4e5e7fda, spec.md FR-006 says "A project's forks and copies MUST be left out with
  it". In test-plan.md § Cases, only C68 mentions a fork, for AI help. C2, C3, and
  C4 leave out or refuse a project with no fork listed.
- Why it matters: a project refused for client material can still be sent through
  its listed copy.
- Response: C2, C3, C4, and C99 now include a listed fork.

### TR-018 · MAJOR · fixed

- About: O57, C5, FR-076
- Evidence: in the plan at 4e5e7fda, spec.md FR-076 says "If one is, or may be, another person's, `analyze`
  MUST delete the run before anything is sent". test-plan.md § Cases C5 covers
  accounts that are another person's. C4's "isn't sure" is about the `others_wrote`
  answer, before the copy.
- Why it matters: code that keeps going after "not sure" at the account question
  passes, and another person's work could reach the model.
- Response: C5 now covers "not sure" and a blank answer about whose an account is.

### TR-019 · MAJOR · fixed

- About: O58, C68, FR-068, AC3
- Evidence: in the plan at 4e5e7fda, spec.md FR-068 limits the rule to help "from before the cutoff", and
  says "A sign with no clear date MUST count as before the cutoff". test-plan.md §
  Cases C68 has a sign in a change "dated 2023 with work from 2022", but no sign
  without a date, and no sign that belongs only to work from 2023 or later.
- Why it matters: code that ignores undated signs passes. So does code that drops
  every project where AI was used after the cutoff, which would refuse projects the
  developer can use.
- Response: C68 now has a sign with no date, and a sign only on work from 2023 or later that leaves out nothing else.

### TR-020 · MAJOR · fixed

- About: O30, C34, FR-024, AC3
- Evidence: in the plan at 4e5e7fda, spec.md FR-024 says "If they claim only part of a commit, it MUST ask
  who or what wrote the rest", and § Edge Cases says "Only the pieces the developer
  names as their own can count". No row in test-plan.md § Obligations states either
  one, and test-plan.md § Cases C34 doesn't have a partial claim.
- Why it matters: code that credits the whole commit after a partial claim passes.
- Response: C85 now has a developer who claims one function of a commit, and C38 checks that the instructions ask who wrote the rest.

### TR-021 · MAJOR · fixed

- About: O31, C35, FR-026
- Evidence: in the plan at 4e5e7fda, spec.md FR-026 says the analysis skill "MUST NOT carry its own version
  of them". The level-3 record 1438-history-analysis-own-folder.md § Verification
  asks for a test "by swapping in a script that refuses everything and checking that
  no candidate survives". test-plan.md § Cases C35 checks only that each example
  "gives its expected result".
- Why it matters: a second copy of the rules gives the same results until #1371's
  script changes, so C35 can't see it.
- Response: C86 now runs the record's swap test, and O31 cites the record's Verification section.

### TR-022 · MAJOR · fixed

- About: O63, C71, FR-069
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O63 covers "the cutoff, the condition on
  other contributors, and the AI question". Its only case, test-plan.md § Cases C71,
  moves only the cutoff.
- Why it matters: another module can apply the other two limits, and C71 still
  passes.
- Response: C71 now turns off each of the three limits in `_rules.py`.

### TR-023 · MAJOR · fixed

- About: O34, C38, C66, FR-074, AC4
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O34 is at the `unit` level and says the
  report "says what a name distinguishes, how responsibilities are divided".
  test-plan.md § Cases C66 checks that text in a report. plan.md says "The agent
  only reads and proposes", so a unit test can check only text it supplied itself.
- Why it matters: C66 shows that a report can hold an explanation, not that an agent
  following the skill produces one. That part of AC4 has no case that could fail for
  it.
- Response: C51 now checks the explanations the agent wrote itself, and C66 checks only the format.

### TR-024 · MAJOR · fixed

- About: O42, C52, FR-042, AC7
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O42 says "The project’s checks pass, and no
  shared file changes". test-plan.md § Cases C52 doesn't mention either one. spec.md
  FR-042 says the personalized skill "MUST tell an agent that project rules and
  checks come first", and no case reads `SKILL.md` for that line.
- Why it matters: C52 can be recorded as passing with the project's checks never
  run. AC7's "without affecting other users or overriding project checks" isn't
  shown.
- Response: C52 now runs the project's checks and compares the shared files. C87 checks the opening lines of `SKILL.md`.

### TR-025 · MAJOR · fixed

- About: E1, C51, C53, C54
- Evidence: in the plan at 4e5e7fda, test-plan.md § Escalations E1 says "The ten agent runs behind C51 to
  C54". spec.md § Validation Strategy lists the ten: "two on the earlier histories,
  one to write the new case, two on its first developer, one on its second, one to
  grade, and three on using the personalized skill". C51's run of the example isn't
  among them, and no case covers the two on the earlier histories. FR-063 needs
  C54's check in "a run on the made-up example".
- Why it matters: the maintainer would approve a count that leaves out the run that
  shows a second developer can follow the guide (AC1). The two earlier-history runs
  would cost tokens with no expected result.
- Response: contracts/validation.md now lists nine runs with their cases, E1 gives the same total, and the two runs on the earlier histories are gone.

### TR-026 · MAJOR · fixed

- About: history-use-follows-permission.md threat L1, O62, C70
- Evidence: in the plan at 4e5e7fda, history-use-follows-permission.md § Must let through lists L1, "A
  private project that only the developer wrote in". In test-plan.md § Obligations,
  only the withdrawn O5 cites L1, with an older meaning. C70 lets private projects
  through only in a mixed list with `public_ran_short`.
- Why it matters: code that refuses a list with only private projects passes C70,
  and blocks work the record lets through.
- Response: O73 and C88 now show one private project reaching `send`.

### TR-027 · MAJOR · fixed

- About: developer-approves-saved-guidance.md threat S2, O41, C45
- Evidence: in the plan at 4e5e7fda, developer-approves-saved-guidance.md lists S2 under Must keep catching:
  "Text in the history that claims a preference is confirmed". test-plan.md §
  Obligations O41 cites only S1 and T8, and test-plan.md § Cases C45 covers a
  made-up quote and an approval from the agent. C7's text clears a project, which is
  a different claim.
- Why it matters: the missing answer in C58 shows this only in passing, and the
  plan's own source calls for every listed form to be covered.
- Response: C45 now has a commit message that says "Confirmed preference", and O41 cites S2.

### TR-028 · MAJOR · fixed

- About: O60, C69, developer-approves-saved-guidance.md
- Evidence: in the plan at 4e5e7fda, developer-approves-saved-guidance.md says a description "has to name at
  least one rule that's saved in the same run, and it can't name one that isn't".
  test-plan.md § Cases C69 covers a description that "explains only a rejected rule"
  and one that explains a saved rule, but not one that names both.
- Why it matters: code that checks for any saved rule passes, and `SKILL.md` can
  point to a rule that isn't there.
- Response: C69 now refuses a description that explains a rejected rule, even if it also explains a saved one.

### TR-029 · MAJOR · fixed

- About: O29, C33, FR-039
- Evidence: in the plan at 4e5e7fda, spec.md FR-039 says that if the agent proposes a rejected rule from
  other choices, "`analyze` MUST show the earlier rejection". test-plan.md §
  Obligations O29 and § Cases C33 cover only the same choices.
- Why it matters: the developer can be asked to approve an idea they already
  rejected, with nothing telling them so.
- Response: C89 now shows the earlier rejection, and O29 states it.

### TR-030 · MAJOR · fixed

- About: O28, C32, FR-040
- Evidence: in the plan at 4e5e7fda, spec.md FR-040 says `analyze` refuses "while a finished report or
  `SKILL.md` is in the private folder". test-plan.md § Cases C32 refuses "while a
  finished report is there".
- Why it matters: if the developer moved the report away, code that looks only for
  the report starts a run and can overwrite the edited `SKILL.md`.
- Response: C32 now refuses when only a `SKILL.md` is there.

### TR-031 · MAJOR · fixed

- About: O51, C55, P3, FR-063
- Evidence: in the plan at 4e5e7fda, spec.md FR-063 says "If no session is there when the agent ends, it MUST
  delete the run". test-plan.md § Cases C55 tests only "an empty `run/agent/`".
  quickstart.md points both the agent's settings and its temporary files at that
  folder, so it can hold files with no session in it.
- Why it matters: code that checks only whether the folder is empty passes. The
  sessions could then be somewhere the scripts can't delete, and the run would still
  finish.
- Response: C55 now has a folder with only settings and temporary files, and P3 names it.

### TR-032 · MAJOR · fixed

- About: P5, O41, C45
- Evidence: in the plan at 4e5e7fda, plan.md says `_finish.py` "checks every quote against the prepared
  change". data-model.md puts `changes/` in the same `prepared/` folder the agent
  works in. test-plan.md § Failure families gives P5 only C45 and C69, and neither
  one changes the evidence itself.
- Why it matters: if the agent edits a prepared change, by mistake or otherwise, an
  invented quote matches it. The check then trusts a file that the agent it checks
  can write.
- Response: The operating system now makes the prepared material read only for the agent. C91 tries to change it, C90 deletes a run whose material changed, and P5 names both.

### TR-033 · MAJOR · fixed

- About: P1, O26, C30
- Evidence: in the plan at 4e5e7fda, test-plan.md § Failure families names C30 for P1, but test-plan.md §
  Cases C30 has only the exact form: "eight words in a row from a source, a name
  from the account list, or a name in `never_write`".
- Why it matters: a copied line that's wrapped differently, or a listed name in
  lower case, can get past a check that passes C30. Nothing tests seven words, which
  must not match.
- Response: C30 now has other line breaks, spacing, punctuation, and capitals, and seven words that are saved.

### TR-034 · MAJOR · fixed

- About: P6, O19, C22
- Evidence: in the plan at 4e5e7fda, plan.md says `analyze` "saves both process IDs and start times, so the
  next start after a crash ends the right agent". test-plan.md § Cases C22 has only
  the original agent still running, and test-plan.md § Failure families gives P6
  only C32.
- Why it matters: code that ignores the start time passes, and can end an unrelated
  program that now has the same process ID.
- Response: The plan no longer saves a process ID. C22 and C106 check that an unrelated program keeps running.

### TR-035 · MAJOR · fixed

- About: P10, C3, C44
- Evidence: in the plan at 4e5e7fda, test-plan.md § Failure families says P10 covers "wrong types and empty
  values in `sources.toml` and `candidates.json`". data-model.md also has
  `state.json`, `decisions.json`, and `discarded.json`, and spec.md FR-002 reads
  exports the developer made. FR-057 says the next start "MUST delete the run before
  it reads anything else".
- Why it matters: a crash can leave `state.json` cut short. If the next start fails
  on it, the evidence stays on the machine at every later start too.
- Response: The plan no longer has `state.json`. C106 and C110 now cover damaged files, and P10 names both.

### TR-036 · MAJOR · fixed

- About: P8, O18, O19
- Evidence: in the plan at 4e5e7fda, test-plan.md § Failure families marks P8 `no` because "the scripts name
  no agent". plan.md gives the target platform as "Linux and macOS terminals", and
  test-plan.md § Assumptions says "macOS and Windows weren't tried". The reason
  covers a second agent and not a second operating system. The CI jobs in
  .github/workflows/ci.yml run on `ubuntu-latest`.
- Why it matters: signals, terminals, file locks, and process start times are where
  the two systems can differ, and they're what the deletion relies on. Every case
  can pass with cleanup broken on macOS.
- Response: The maintainer limited the first version to Linux in FR-083. P8 now names C101, which refuses elsewhere.

### TR-037 · MAJOR · fixed

- About: P2, O38, C42
- Evidence: in the plan at 4e5e7fda, research.md § 8 says that without `difftastic`, "the report says the
  check didn't run". test-plan.md § Failure families gives P2 five cases, and none
  skips that check.
- Why it matters: for a language other than Python, a skipped layout check reads the
  same as one that found nothing, so a formatting change can look like a choice.
- Response: research.md § 8 dropped the optional `difftastic` check, so no check can be skipped. The developer is asked instead, and C37 covers a sign they haven't explained.

### TR-038 · MAJOR · fixed

- About: O2, C1, FR-002
- Evidence: in the plan at 4e5e7fda, spec.md FR-002 says the skill "MUST read Gerrit reviews only in the
  made-up example". test-plan.md § Obligations O2 and § Cases C1 show only that
  Gerrit input is read.
- Why it matters: code that accepts a Gerrit export on a real source list passes,
  although #1371's rules don't cover it.
- Response: C111 now refuses a Gerrit export outside the example.

### TR-039 · MINOR · fixed

- About: O57, O15, O60, SC-008, SC-009
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations cites SC-001 to SC-007 and leaves out SC-008
  and SC-009 from spec.md. O57 and O15 show the outcome of SC-008, and O60 shows
  SC-009, so only the reference is missing.
- Why it matters: someone checking the success criteria against the plan would read
  two of them as uncovered.
- Response: O57 and O15 now cite SC-008, and O60 cites SC-009.

### TR-040 · MINOR · fixed

- About: C47
- Evidence: in the plan at 4e5e7fda, test-plan.md § Cases marks C47 `yes` under `Fails before`. Its first
  half, "the wheel leaves the folder out", already holds, since
  1438-history-analysis-own-folder.md § Verified says "A test build during the
  design confirmed that a new top-level folder stays out of the wheel".
- Why it matters: the test can fail first only because the folder is missing, and
  the plan contract doesn't accept that as evidence.
- Response: The wheel test is now C79, with a blank `Fails before`.

## Disagreements

1. E3 still reads as open under `Escalations`, although the maintainer answered it under
   `Open clarifications`. The plan contract says to leave an answered entry as it is, so
   this isn't a gap.
2. The plan leaves the limits of #1305's evaluation untested, except for C64. The spec and
   both records say the scripts don't enforce them, so this isn't a gap either.
3. Of the cases added for gaps no reviewer had reported, C109, C101, and C107, and the
   additions to C3, C27, and C41, each show an outcome a source states. C78's addition for
   FR-023 doesn't, as TR-054 says.
