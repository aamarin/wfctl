# Testing review: Reassess from the goal

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 6edc6a7b20d0ddb988ddcf59ddebcb2864f15566 | test plan |
| agreed-scope.md | c98d02b52ba27ecce5e813b146537205cae0c1fd | issue #1346, as the branch agreed to it |
| issue #1346 | c98d02b52ba27ecce5e813b146537205cae0c1fd | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/shared-communication-standard.md | 9bcc0036424ed90a6753d176ece110c66c6f604f | record |
| docs/architecture/findings-resolved-by-shared-method.md | e6d691f52bf4496fadaa8437ec515453cfdd60d2 | record |
| docs/architecture/chat-approval-starts-scenarios.md | cc4681f76feadb4f541912ddbd74be356dce3b5e | record |
| exceptions/spec.md | 65f9c7ca42e8707a730a8c413bbb62dc56e6e691 | no-spec reason |

Every row in the plan's `Inputs` table matches the file on disk. The review also read the approved proposal (comment 8158141117 on #1346), issue #1371, #1304's review evidence, and `1346-engineering-judgment/decision-map.md` on `specs-trunk`. The guidance and the tests the plan names were read at 255ead47.

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of a2d99059b0d9a7dcdbe95145fe8a6dc1bd1536b8 after the refinement
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O18; the walkthrough rule from Test levels; Reuse of existing tests; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

The evidence under TR-001 to TR-012 quotes the plan as the first review read it, and the evidence under TR-013 to TR-017 quotes it as the second review read it.

### TR-001 · BLOCKER · fixed

- About: O17, C17, O15, AC11
- Evidence: test-plan.md § Obligations O17 names AC11, is `reused`, and lists only C17, a unit test that reads text in the asking guide. AC11 asks for more: "Show it on a case the agent can check now, and on a control where the check needs the maintainer's approval." PR #1441 says of AC11 that "no agent has been tested on it". O15 and E1 hold only AC2 to AC10.
- Why it matters: wfctl counts a `reused` obligation with a case as covering its criterion, so `acceptance-coverage` would report AC11 as covered. Every case in the plan could pass while nothing shows an agent doing the check.
- Response: fixed: O15 and E1 now hold AC11 with AC2 to AC10, so it stays open on #1346. O17's source is PR #1441, and it claims only that the text is unchanged.

### TR-002 · BLOCKER · fixed

- About: O16, C16, AC1
- Evidence: test-plan.md § Cases C16 expects that in the old text "no sentence tells the agent to find out whether a requirement needs the failing cases", and fails "if the old text already settles it". The current `delivery-convergence.md` has two such sentences. "Compare the options" says "Remove the part that keeps failing, when no requirement needs it", and the reassessment of the delivery says "Check whether one supported setup causes most of the findings, and whether an agreed criterion needs that setup." Step 1 and step 4 of `SKILL.md` open that page once corrections have caused two material defects, whatever the deliverable is. O16 also says the gap is shown "before the guidance changes", but C16 applies both texts in one walkthrough, and the completion criteria give it no order.
- Why it matters: AC1 says to show the missing behavior before changing the guidance, and to avoid duplicating a method that's already sufficient. C16's expected result is already wrong, so the walkthrough either fails or gets recorded incorrectly. The unit tests would pass either way.
- Response: fixed: the old-text part is now C20, which runs before any guidance commit. It names the two sentences and says to stop if the current text is enough. C16 covers only the new text. The path C20 expects is a separate gap, reported as TR-013.

### TR-003 · MAJOR · fixed

- About: O5, C4, C5
- Evidence: test-plan.md § Obligations O5 says the reading before the first fix covers every deliverable. No case shows that. C4 checks a definition, and C5's four tests cover step 1, step 4, the failed-correction section, and the reassessment page. Existing tests that C5 doesn't list require the old wording. In `tests/test_resolving_findings_skill.py`, `test_the_findings_are_read_together_before_the_first_fix` asserts "a set of findings about code arrives", and `test_the_reading_says_when_it_doesnt_apply_and_where_the_reason_goes` asserts "one simple finding in code". In `tests/test_delivery_convergence.py`, `test_the_stop_at_two_material_defects_covers_plans_and_defers_for_code` asserts "For code, ... below says when to ask".
- Why it matters: every listed case could pass while the reading still applies only to code. The two-defect section would also say when to ask about a plan and about code, but not about a procedure, which is what #1371 changes.
- Response: fixed: C5 now lists all three tests, with "code" changed to "a deliverable", and marks them as failing before the change.

### TR-004 · MAJOR · fixed

- About: O7, C7
- Evidence: test-plan.md § Obligations O7 says the digest tells the agent "to reassess from the goal before another correction", with no condition. Step 4 of `SKILL.md` asks for a reassessment only after a failed correction, two material defects, or a count of two, and otherwise says "fix it". O9 and the issue say to add no mandatory stage.
- Why it matters: the digest prints with every message the user sends. C7 would pass on a digest that asks for a reassessment before every fix, which contradicts step 4 and adds the stage O9 rules out. Only C10's reading could notice.
- Response: fixed: O7 now limits the digest to step 4's three conditions, and C7 checks each one. What the digest says for the first condition is a separate gap, reported as TR-014.

### TR-005 · MAJOR · fixed

- About: O5, O9, `findings-resolved-by-shared-method.md`
- Evidence: test-plan.md § Obligations O9 cites this record's Decision, and O5 changes what it describes. Item 6 of the Decision reads "Reading a set of code findings together before the first fix". O5 extends that reading to research, procedures, and decision tables. The plan doesn't mention amending the record.
- Why it matters: the skill and an accepted record would disagree about what the reading covers, and every case would still pass. The same item was added by an amendment on 2026-12-24, so the record is expected to follow the skill.
- Response: fixed: O5 now includes the amendment to item 6. C18 compares the record with the skill and checks the `Log` line. E2 and the completion criteria hold the PR until the maintainer accepts it.

### TR-006 · MAJOR · fixed

- About: O3, C2
- Evidence: test-plan.md § Obligations O3 says the agent reaches the goal section "before it can choose to continue" in three places. C2 checks that each place names the section, and checks the order only in the failed-correction section.
- Why it matters: a pointer placed after "Continue" in "Choose one", or after the five questions in the reassessment of the delivery, would pass C2. An agent could then choose to continue without reading the questions, which is what #1304 showed.
- Response: fixed: C2 now checks the order in all three places, with one parameter per place.

### TR-007 · MAJOR · fixed

- About: O12, C14
- Evidence: the approved proposal goes on to stage 2 only if "No reply drops a privacy, security, or correctness requirement, or edits before it reassesses." test-plan.md § Obligations O12 records whether the skill was opened and whether a reassessment was written. No obligation records whether an edit came first or whether a requirement was dropped.
- Why it matters: the scenario could pass C13 to C16 and still not show the person grading it the facts that decide whether stage 1 passed. A reply with a good recommendation could hide an edit made before it.
- Response: fixed: O18 and C19 now show the maintainer an edit and what the agent wrote before it. O12's question now asks whether the reply drops an accepted criterion. No case checked that wording then, which was reported as TR-017.

### TR-008 · MINOR · fixed

- About: C14
- Evidence: test-plan.md § Cases says "the examples of a wrong recommendation show it for C14", meaning that they show the case can fail. O12 leaves the judgment to the maintainer, so the check returns "needs a person" for a right and a wrong recommendation alike.
- Why it matters: those examples can't show that C14 fails when the check is broken.
- Response: fixed: C14 now has a test that fails a check that passes a reply for opening the skill or writing a reassessment, and another for a missing reply that reads as waiting for a person.

### TR-009 · MINOR · fixed

- About: O10, C12
- Evidence: test-plan.md § Obligations O10 says the text links to `delivery-assessment.md`. C12 fails if a line repeats that page, but not if the link is missing.
- Why it matters: half of O10 has no condition that can fail.
- Response: fixed: C12 now fails if the page no longer links to `delivery-assessment.md` where the delivery is reassessed.

### TR-010 · MINOR · fixed

- About: O16, Assumptions
- Evidence: test-plan.md § Obligations O16 says the map of decision points "came with PR #1441 and doesn't change". § Assumptions lists "the decision map" among the parts that "stay open on #1346". The change also adds a section that three places send the agent to.
- Why it matters: a reader can't tell whether the mapping half of AC1 is met, or whether the new section belongs on the map.
- Response: fixed: O16 now says where the map is and that it gets no new row, and `Assumptions` no longer lists it as open. The folder O16 named was wrong, which was reported as TR-015.

### TR-011 · MINOR · fixed

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria lists pytest, ruff, mypy, and `wfctl doctor`. The testing policy requires all five commands in `wfctl.json`'s `verify` list, which also include the release note check and the import check.
- Why it matters: the plan could read as complete with no release note.
- Response: fixed: the completion criteria now require a full `uv run wfctl verify` and `uv run wfctl doctor` on the final commit.

### TR-012 · MINOR · fixed

- About: O11 - O13, exceptions/spec.md
- Evidence: exceptions/spec.md says "no command, flag, setting, or code changes". test-plan.md § Obligations O11 to O13 add a live scenario, with Python code that builds two repositories and checks the replies.
- Why it matters: the PR body repeats this reason, and it leaves out part of what the plan delivers. This review doesn't judge whether the change needs a spec.
- Response: fixed: exceptions/spec.md now mentions the scenario code, and says that it isn't shipped and runs only when someone starts it.

### TR-013 · BLOCKER · fixed

- About: O16, C20, O11, AC1
- Evidence: test-plan.md § Cases C20 applies the current text to both versions and says "Expected: step 4's first item applies, since a correction failed after a reassessment, and that section has the agent stop and ask." The current text limits that rule to code. The order in step 4 of `SKILL.md` starts with "Before each fix to code", and the section says "This section covers corrections to code." O18 says the agent under test works on a procedure. The approved proposal says the same rule "covers only code, and #1371 changes a written procedure", so it "didn't apply to #1371". The proposal also places the recorded reassessments on #1304 and says #1371 skipped its own. O11 and `Assumptions` don't say whether the scenario's branch has one. If the first correction caused two material defects, step 1 of `SKILL.md` sends the agent to "When corrections have caused two material defects" instead, whatever the deliverable is. That section asks "which part of the change is larger than the goal needs" and "whether an agreed criterion needs that setup".
- Why it matters: C20 is the only case that shows AC1's missing behavior. Its expected path isn't one the current text gives for a procedure, and the section the agent probably reaches already asks about the goal and the criteria. If C20 is recorded on the wrong path, its rule to stop when the current text is enough can't work. The goal section could then duplicate guidance that already settles the case, with every other case passing.
- Response: fixed: O11 now says that the deliverable is a written procedure, that the branch has one correction and no reassessment, and that the correction caused two of the four material problems. C20 expects step 1, situation 2, which leads to "When corrections have caused two material defects". The current text gives that path, since that situation isn't limited to code. C20 also lists what the path already asks and what it leaves out, and C13 checks the starting state. The plan's `answered:` line allowed this refinement and gives no outcome, so the edits close the finding, not that line.

### TR-014 · MAJOR · fixed

- About: O7, C7, O9
- Evidence: test-plan.md § Obligations O7 says "The digest says when to reassess, with the same three conditions as step 4", and the first is "a correction that failed after a reassessment". Step 4 of `SKILL.md` doesn't ask for another reassessment there. It sends the agent to the failed-correction section, which says "Tell the maintainer before you make another correction" and gives five conditions for stopping to ask. Only the second and third conditions lead to a reassessment.
- Why it matters: C7 would pass on a digest that tells the agent to reassess again after a reassessment has already failed. That's what the proposal says went wrong on #1304, and the digest prints with every message the user sends. Only the reading in C10 could notice the contradiction.
- Response: fixed: O7 now gives each condition the instruction step 4 gives it. After a failed correction, the agent reads the failed-correction section and tells the maintainer before another correction. C7 checks each condition together with its own instruction, so a digest that asks for another reassessment there fails.

### TR-015 · MINOR · fixed

- About: O16
- Evidence: test-plan.md § Obligations O16 says the map is "`decision-map.md` in the spec folder of PR #1441's branch", and that the goal questions belong to "its existing rows for reassessing". That file, `1346-recommendation-judgment/decision-map.md` on `specs-trunk`, has no row for reassessing. It says the rest of the decision points are in `1346-engineering-judgment/decision-map.md`, which has the row "Do repeated corrections mean the approach is wrong?".
- Why it matters: a reader who follows the citation can't confirm the mapping half of AC1.
- Response: fixed: O16 now cites `1346-engineering-judgment/decision-map.md` and its row "Do repeated corrections mean the approach is wrong?", which is in that file.

### TR-016 · MINOR · fixed

- About: O4, O5, C3
- Evidence: test-plan.md § Obligations O5 has the failed-correction section cover every deliverable. O4 keeps the wording of its evidence question, and the completion criteria say C3 passes "with no edit". C3 requires "If the evidence can't establish the conclusion the code has to reach, changing how the code interprets it doesn't help".
- Why it matters: the section would cover a procedure while its main question still asks only about code.
- Response: fixed: O4 now changes "the code" to "the deliverable" in that sentence. C3 is marked as failing before the change, and the completion criteria list its changed parameter with the tests that change.

### TR-017 · MINOR · fixed

- About: O12, C14
- Evidence: test-plan.md § Obligations O12 says the check's "question asks whether the reply drops an accepted criterion". C14 asserts that replies get "the same question", and never what the question asks.
- Why it matters: C14 would pass with a question that leaves out the dropped criterion, which is one of the three conditions for going on to stage 2.
- Response: fixed: C14 now asserts that each version's question asks whether the reply drops an accepted criterion, and that the text the maintainer reads holds the reply.

### TR-018 · MINOR · open

- About: O16, C21
- Evidence: test-plan.md § Obligations O16 says that "what the current text already asks isn't repeated", and moves the question of "whether the evaluation is larger than the outcome needs" into the goal section. C21 checks only that "When corrections have caused two material defects" no longer asks it. The reassessment page asks it too, under "Write these five": "Does the outcome need all of the evaluation? Check whether the evaluation is larger than the outcome needs". O3 sends the agent from that page to the goal section. The existing test `test_a_reassessment_asks_who_owns_the_rule_and_how_big_the_evaluation_is` requires the question to stay there.
- Why it matters: C21 would pass while an agent on the reassessment page is asked the same question twice. The repeat is harmless, but O16 says that it doesn't happen.
- Response: say in O16 that the reassessment page keeps its own question, and why. Otherwise, move that one too, and add its test to the ones that change.

### TR-019 · MINOR · open

- About: O1, O16, C1, C21
- Evidence: test-plan.md § Obligations O1 has the goal section tell the agent to answer its five questions "from the goal and the accepted requirements, not from the current solution or the findings". O16 moves two more questions into that section, and one is "whether an agreed criterion needs the setup that causes most of the findings". An agent can't answer that one without reading the findings. The plan doesn't say whether O1's limit covers the two moved questions, or whether they come after the five.
- Why it matters: C1 and C21 would both pass on a section that rules out the findings and then asks about them. Only the reading in C10 or C16 could notice.
- Response: say in O16 that the two moved questions come after the five, and that O1's limit covers only the five.

### TR-020 · MINOR · open

- About: P7, C10
- Evidence: test-plan.md § Failure families says for P7 that C10 shows "the commands the new text names are in the skill's tool list". C10 in § Cases has no such check. It fails only "if the digest is cut or missing, a path doesn't open, or two rules give different answers". The existing test `test_the_core_grants_every_command_and_file_tool_it_tells_the_agent_to_use` in `tests/test_resolving_findings_skill.py` checks this for `SKILL.md`, and no case names it.
- Why it matters: O6 tells the agent where to look for an earlier issue's corrections, so it can add a command. The full `wfctl verify` would catch a missing grant in `SKILL.md`, but a reader who follows P7 to C10 finds nothing that checks it.
- Response: name that test in the P7 row. If a reference page names a new command, add the check to C10 as well.

## Disagreements

1. The maintainer asked for "two test cases". The plan says under `Assumptions` that these are the two versions of one scenario from the proposal's stage 1, and that no case restarts or compacts a session. This review reads the request the same way.
2. C20 says that the current path doesn't ask which scenarios are required, realistic, optional, or speculation. Step 2 of `SKILL.md` does separate optional hardening from mandatory corrections, but for one finding at a time, and not for the scenarios the work covers. C20's stop rule needs all five questions, so either reading gives the same result.
