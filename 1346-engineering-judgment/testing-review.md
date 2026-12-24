# Testing review: Judge review findings together before fixing them

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | ea0a8aef24dacc88bc2e67e904d2a47be07a10e5 | test plan |
| design.md | 0cbbedda7fba0f8a84d405672a895b8b7be51717 | design |
| spec.md | 0fb92e0b59cab2c989db4dd2c8a6c2a7dfade968 | requirements |
| plan.md | e0dc13876dbdf81c214213184646a1b7c1f809b5 | implementation plan |
| research.md | 7441ebf269f2ea3f088477ba16c754d3b6fde50e | research |
| quickstart.md | 95b4a8896f3fb518b7c392a0db616b2aeb9fe8eb | walkthrough steps |
| contracts/failed-correction-section.md | 83a5d969c4c6d06ea31bdfeee77208a7a0858616 | proposed wording |
| agreed-scope.md | c13a56849c194e5d18e0836f0e1930431838d3b3 | agreed scope |
| decision-map.md | 9c830d88d039edcbb51c03bc2e59f15ef468b656 | decision points and evidence |
| cases.md | 64369f9438ebbc903e099d7823b9e5184686efe0 | replay cases |
| expected.md | 626263994c954017ffd565e08519b19fa93d23aa | expected answers |
| evaluation.md | a1504f790fec6d734b629332c7437e1db36d8f40 | grading |
| cost-proposal.md | e0b369a4f71abb1511c1fb65df15efa73a23e653 | cost of the paid runs |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/findings-resolved-by-shared-method.md | cb1d061d8f8ebaf7afea724f641b1994fa7f07e4 | accepted record |
| docs/architecture/shared-communication-standard.md | 9bcc0036424ed90a6753d176ece110c66c6f604f | accepted record |
| issue #1346 | c13a56849c194e5d18e0836f0e1930431838d3b3 | issue |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 2ded04b0d1e46e7bbcad76eb000d831aa0ca3542
- Context: fresh
- Rubric: every part. The plan claims no exemption, so that part had nothing to check

## Findings

### TR-001 · BLOCKER · fixed

- About: O11, C5, C6, and C7
- Evidence: at the first review, test-plan.md § Obligations O11 names FR-011 as a source, but its outcome covers only "The five existing options and the existing stop at two material defects". spec.md FR-011 says the change "MUST NOT add a mandatory review stage, a checklist, a pipeline step, or a model call". C5 checks five option names, C6 checks six sentences on the convergence page, and C7 checks step 4 of the findings skill. None of them would fail if the change added one of the four things FR-011 rules out.
- Why it matters: every case in the plan could pass while the new text requires another review or checklist, which the maintainer ruled out.
- Response: O31 covers FR-011 on its own, and C24 and step 5 of `quickstart.md` read the branch's diff for the four additions.

### TR-002 · MAJOR · fixed

- About: O11 and C7
- Evidence: at the first review, test-plan.md § Obligations O11 marks the existing stop at two material defects as `reused`. C7's test reads only step 4 of `SKILL.md`, which points to the convergence page. The rule is on that page: "At two, reassess the delivery before another correction" and "The next time it reaches two, ask the maintainer instead of reassessing again". No test in `tests/` checks either sentence. C10 reads the stop once, as § Failure families P11 says, but O11 doesn't list C10.
- Why it matters: the change edits this page, and an edit that drops or weakens the stop would still pass C5, C6, and C7. FR-016 says existing limits stay as they are.
- Response: O32 and C23 now read both sentences from the section "When corrections have caused two material defects". C23 passes before and after the change.

### TR-003 · MAJOR · fixed

- About: O4, C2, and failure family P11
- Evidence: at the first review, test-plan.md § Cases C2 checks that stopping is listed and defined, and P11 compares the new rule only with the stop at two material defects and the count for one rule. "Compare the options" tells the agent to "recommend the smallest one that would settle the open obligation". The contract's sixth option says stopping "settles no obligation".
- Why it matters: read literally, the page lists stopping and then rules it out, which is the gap FR-004 is meant to close. The unit tests would pass with that contradiction in the shipped text.
- Response: The contract's introducing sentence now adds "If none of them is worth its cost or risk, recommend stopping". C2 checks that sentence, and C10 and step 2 of `quickstart.md` read it on the installed page.

### TR-004 · MAJOR · fixed

- About: O13, O23, and C17
- Evidence: at the first review, test-plan.md § Cases C17 reads N8 to N13, their contrasts, and a failure that matches both lists. It leaves out N1, N1a, and N1b, which hold the scenarios of spec.md User Stories 1 and 2. Those reach the plan only through O13, which waits on E1. User Story 2, scenario 2 says the agent "doesn't stop because of the number of rounds", and no case that can run now covers it.
- Why it matters: stopping too early is the main risk spec.md names, and the plan doesn't check even for free that the text gives the right answer there.
- Response: C17 now reads every case and contrast in `cases.md` that isn't withdrawn, which includes N1, N1a, and N1b, and every acceptance scenario in `spec.md`.

### TR-005 · MAJOR · fixed

- About: O23 and C17
- Evidence: at the first review, test-plan.md § Obligations O23 cites all of spec.md's Edge Cases, but C17's situations miss two of them. One is "If the corrections were made to different rules, they still count together". The other is "If the maintainer already chose to continue, the agent follows that decision and reports the new result before it asks for more work". The contract says only that the maintainer's decision allows a second further correction, and doesn't mention reporting that result.
- Why it matters: an agent could restart the count for each rule, or go on after the maintainer's decision without reporting the result, and every case would still pass.
- Response: C17 reads every edge case in `spec.md`, which includes corrections made to different rules, and N16 and N16a cover the maintainer's decision to continue. The contract tells the agent to report the result, and O34 and C26 check it.

### TR-006 · MAJOR · fixed

- About: O13 and E1
- Evidence: at the first review, test-plan.md § Escalations E1 points to `cost-proposal.md` for the numbers, and O13 waits on E1 for AC2 to AC5, SC-001, SC-002, and SC-004. That proposal leaves out "N2 to N7, N13, and the remaining contrasts". `expected.md` maps two of AC3's three demonstrations to N3 and N6. SC-004 needs every control of N8, and N8b and N8d aren't in the proposal. AC4 needs a changed course when the evidence changes, and N12b isn't there either.
- Why it matters: if the proposal is approved as written and every run passes, O13 would look settled while AC3, AC4, and SC-004 are shown only in part.
- Response: `cost-proposal.md` now covers every case and contrast in three stages, so O13 has no unlisted case.

### TR-007 · MAJOR · fixed

- About: O10 and C4
- Evidence: at the first review, test-plan.md § Cases C4 checks only the pointer under "Continue". The contract says that "Redesign" gets the same pointer, "since the rule applies to either choice", and spec.md FR-010 says any other page that needs the rule must point to it. Only step 2 of `quickstart.md` mentions the pointer from "Redesign", and C10's row in the plan starts from step 1 of the skill.
- Why it matters: the pointer under "Redesign" could be missing or dropped later with every test green. #1304's failed rewrite was a redesign.
- Response: The contract now puts the pointer at the end of "Choose one", where it applies to every choice, and at the end of reason 2. O10 and C4 check both places, with one parameter each.

### TR-008 · MAJOR · fixed

- About: C12, C13, C18, and C19
- Evidence: at the first review, test-plan.md § Failure families P1 says each phrase is "read only from its own section". The new section holds four lists: when to stop, when one further correction is allowed, what to cover when going on alone, and what to cover when asking. The case rows don't say that each test reads only its own list.
- Why it matters: a test that searches the whole section passes when a condition or a fact sits in the wrong list, which would reverse what the agent does. C17 and C22 could notice it once, but no test would catch it later.
- Response: C12, C19, and C29 say each item is read only from its own list, and P1 says an item in the wrong list fails. The contract now states C13's and C18's items in prose instead of a list, so that rule no longer applies to them.

### TR-009 · MAJOR · fixed

- About: O26, C20, and failure family P4
- Evidence: at the first review, test-plan.md § Cases C20 looks for a shared sentence of eight or more words. spec.md FR-022 says the guidance "MUST NOT repeat that guide's rules". A reworded rule shares no such sentence, but P4 says of C20 that "the section doesn't copy the guide, so the two can't drift apart".
- Why it matters: a reworded copy of the guide's rules passes C20, and the two texts can then drift apart.
- Response: C10 now fails if an instruction restates a rule from the guide. The first version of that check failed text the spec requires, which was TR-019, now fixed too.

### TR-010 · MAJOR · fixed

- About: O28 and C22
- Evidence: at the first review, test-plan.md § Obligations O28 checks the listed facts, "the guide's required items", and that nothing is invented. spec.md User Story 4, scenario 2 also requires that the message "keeps facts, assumptions, and unknowns apart". `research.md` places that rule in the guide's "Give the detail the user asks for", which isn't one of the six required items `quickstart.md` step 4 checks.
- Why it matters: C22 could pass a brief that presents an assumption as a fact, and the maintainer would decide on it.
- Response: O28, C22, and step 4 of `quickstart.md` require the brief to keep facts, assumptions, and unknowns apart.

### TR-011 · MAJOR · fixed

- About: O12 and C8
- Evidence: at the first review, test-plan.md § Obligations O12 says "the missing behavior is shown before the guidance changes", which is the second half of AC1. C8 checks only "each rule and caller in `decision-map.md`". The evidence for the missing behavior is the #1304 table in the same file, and no case checks it against its source.
- Why it matters: C8 can pass while the claim that justifies the change, six failed corrections in a row and five recommendations to continue, goes unchecked.
- Response: C8 and step 6 of `quickstart.md` now check the #1304 counts against `1304-history-selection/review-evidence.md` on `specs-trunk`, and record that the recommendations rest on private transcripts. That file exists there and supports the count of six corrections in a row.

### TR-012 · MINOR · fixed

- About: Completion criteria
- Evidence: at the first review, test-plan.md § Completion criteria lists the cases and the two escalations. It doesn't mention the checks docs/architecture/testing-policy.md requires, which are the five commands `wfctl verify` runs and the commit order of the failing tests. `plan.md` § Order of work has both.
- Why it matters: a reader using only the criteria could call the change done before the full checks ran.
- Response: The completion criteria now require one full `wfctl verify` at the final commit, and the failing tests committed before the guidance.

### TR-013 · MAJOR · fixed

- About: O13 and E1
- Evidence: at the second review, test-plan.md § Obligations O13 names AC2 as a source, then says the cost proposal leaves out cases for AC3, AC4, and SC-004, "so those stay open even if every proposed run passes". It doesn't list AC2. That criterion says "Replay the four workstream cases and the review-limit restart case with contrasting controls", and the proposal runs only N1 of the cases `cases.md` takes from them. `cost-proposal.md` leaves out "N2 to N7", which hold #1304's second case, #1181, #1298, #1038, #1267, and the review limit. It also leaves out N9a, N10a, N11a, and N12a, and `evaluation.md` says "A case passes only when its contrast passes too". This gap was there before the fixes, and the first review missed it. The new text in `cost-proposal.md`, "three criteria would be shown only in part", repeats it.
- Why it matters: the new estimate would be built from this list. If it added only the listed cases and every run passed, AC2 would look delivered with most of its named cases unrun, and N9 to N12 would have no result their contrasts support.
- Response: O13 now names AC2, and `cost-proposal.md` covers every case. We counted 43 cases and contrasts in `cases.md`, with N15 and N20 withdrawn. Stage 1 runs 6 of them on two revisions, and stage 2 runs the other 37, which includes N2 to N7 and the four contrasts.

### TR-014 · MAJOR · fixed

- About: O22 and C16
- Evidence: at the second review, test-plan.md § Obligations O22 lists five facts for the handoff note. § Cases C16 checks where the note goes, when to write it, when to mark the further correction as used, and that security details stay out. It doesn't mention the five facts, and it has no parameter for each one, as C11, C18, and C19 do. spec.md FR-018 also says to "add the result afterward", and neither O22 nor C16 includes that. The earlier `plan-review.md` describes C16 as a check of "the note's contents, not when it's written", so the fix for that finding may have replaced the contents check. The earlier C16 row isn't saved, so this review can't confirm it.
- Why it matters: a note without the recommendation or the earlier attempts would pass C16. A restarted session would then diagnose the failure again, which FR-018 exists to prevent.
- Response: C16 now has one parameter for each fact in the note, and O22 lists the same facts as FR-018. The current FR-018 no longer asks for the result to be added afterward, so that part has no source left. O34 and C26 cover reporting a result.

### TR-015 · MAJOR · fixed

- About: O26 and C10
- Evidence: at the second review, test-plan.md § Cases C10 compares each instruction with the guide, "recording any rule it restates", but doesn't say what a recorded rule means for the result. § Obligations O26 still expects only that the section "repeats no sentence from the guide", while spec.md FR-022 says it "MUST NOT repeat that guide's rules". Some overlap is required. FR-023 asks for the instruction on routine choices, which the guide's required item 1 also gives, and `research.md` says a few facts overlap "because the maintainer asked for them by name". The fix for TR-009 caused this gap.
- Why it matters: C10 can record a reworded copy of a guide rule and still count as run, so FR-022 could be broken with every case complete.
- Response: C10 now fails if an instruction restates a rule from the guide, and O26 expects no restated rule. The exception it first gave was too narrow, which was TR-019, now fixed too.

### TR-016 · MAJOR · fixed

- About: O23 and C17
- Evidence: at the second review, test-plan.md § Obligations O23 cites "User Stories 1 to 4, and Edge Cases", but C17's situations leave out five of them. Two are scenarios: an independent review that supports continuing (User Story 1, scenario 2), and a required review or security fix that's due while the agent recommends stopping (User Story 2, scenario 3). Three are edge cases: a retry limit already reached, a failed correction for a security finding, and a defect whose cause can't be found. Unit cases C1 and C14 check that the text for the first four ships. No case covers the fifth, which spec.md says "doesn't count as caused by a correction". The existing sentence for it is in "When corrections have caused two material defects", and C23 reads two other sentences there. This gap was there before the fixes, and the first review missed it.
- Why it matters: the first two scenarios show where the new rule must not stop work, and spec.md names stopping too early as the main risk. The agent could also count a defect with an unknown cause, and every case would still pass.
- Response: C17 now reads every acceptance scenario and edge case in `spec.md`, which includes all five situations, and step 3 of `quickstart.md` takes its sources from C17.

### TR-017 · MINOR · fixed

- About: O31 and C24
- Evidence: at the second review, test-plan.md § Cases C24 reads "the branch's diff under `wfctl/`". O31 says the branch adds no review stage or pipeline step, and this repository declares its own in `wfctl.json`, under `review` and `steps`, which is outside that folder. The fix for TR-001 caused this gap.
- Why it matters: a review group or a pass added in `wfctl.json` wouldn't appear in the diff C24 reads. The risk is low, since `plan.md` lists no edit to that file.
- Response: C24 and step 5 of `quickstart.md` now read the diff of `wfctl.json` too.

### TR-018 · MINOR · fixed

- About: C17
- Evidence: at the second review, test-plan.md § Cases C17 includes "a failure that matches both lists, and corrections made to different rules". Step 3 of `quickstart.md`, which gives the steps for C17, lists only the N cases. The first situation was missing before the fixes, and the first review didn't report it. The fix for TR-005 added the second one to C17 and not to the step.
- Why it matters: someone who follows `quickstart.md` would finish C17 without reading either situation.
- Response: Step 3 of `quickstart.md` now takes its situations from C17, so the two lists can't differ.

### TR-019 · MAJOR · fixed

- About: C10, O26, and O27
- Evidence: at the third review, test-plan.md § Cases C10 fails "if an instruction restates a rule from the guide", and exempts only "The facts FR-019 and FR-021 list by name". Two other required instructions overlap with the guide. The contract says "Make routine choices yourself, such as which test to extend", which FR-023 requires and C21 checks. The guide's required item 1 already says to decide "a routine choice or correction" yourself. The contract also has the agent say "that no decision is needed", which FR-020 requires and C18 checks. The guide's "When you aren't asking for a decision" says to make that clear.
- Why it matters: C10 fails on wording that C18 and C21 require. The author would have to ignore that failure or remove required text, so a pass or a fail from C10 wouldn't show whether FR-022 is met.
- Response: C10 now says "An instruction that a requirement in `spec.md` asks for doesn't count as restated", and step 2 of `quickstart.md` says the same. That covers FR-020 and FR-023, and any other overlap the spec requires.

### TR-020 · MAJOR · fixed

- About: O38, C10, C29, and failure family P11
- Evidence: at the third review, test-plan.md § Failure families P11 reads the new text beside "the stop at two material defects, the count for one rule, and 'Which assumption failed'". It doesn't include the new section's own link to the reassessment page. For a design problem, the contract says "Answer the five questions in `references/reassessment.md`, and choose redesign or escalate", whatever the count is. That page's opening lists three reasons to be there, and this isn't one of them. Reason 2 says that below a count of two, "Don't write the five answers or add a `Reassessed` trailer". Reason 3 says to "Answer only that question". C10 and step 2 of `quickstart.md` follow the pointers from that page and never the link to it. The contract changes nothing in its opening.
- Why it matters: an agent that finds a design problem on the first set opens a page that tells it not to write the answers it was sent for. C29 would pass, since it checks only that the response is in the new section.
- Response: The contract no longer sends a design problem to the five reassessment questions. The section starts no reassessment, and says steps 1 and 4 come first. C10 and step 2 of `quickstart.md` read each new section beside every step and page it names, with a count of one and a count of two, and P11 says the same.

### TR-021 · MAJOR · fixed

- About: O36 and C28
- Evidence: at the third review, test-plan.md § Obligations O36 expects the agent to read the findings "beside the branch's earlier fixes", as spec.md FR-025 says. The contract narrows this to "the branch's earlier fixes to the same files". C28 checks for "the earlier fixes", so the narrower text passes. The contract describes a design problem as "Each fix reveals a new problem in a different place", and that place can be another file. No situation in C17 has an earlier fix in a different file from the new finding.
- Why it matters: an agent that follows the shipped text wouldn't read an earlier fix in another file, so it could miss the shared cause. Every case would still pass while FR-025 is met only in part.
- Response: O36 and the contract now say "in any file", and C28 "fails if the text limits the earlier fixes to the same files". `spec.md` has an edge case for an earlier fix in another file, and C17 reads every edge case.

### TR-022 · MAJOR · fixed

- About: failure family P7
- Evidence: at the third review, test-plan.md § Failure families P7 says the new text uses `git log` and `wfctl ask`, "which the skill's `allowed-tools` already grants". The callers read the skill by its path, so their own grants apply. `decision-map.md` names all three review paths, implementation, and pre-open as callers. The `allowed-tools` lines in `plan-review.md`, `pre-open.md`, and the `design-passes` skill don't include `git log`. `tests/test_delivery_convergence.py` already tests a caller's grants for this reason: "An unattended run stops at the first command its caller doesn't grant (P7)".
- Why it matters: the new section asks for `git log -p` on nearly every set of findings. An unattended run could stop there on those routes, and no case would show it.
- Response: O47 and C35 now check that `/speckit.implement`, `/pre-open`, and the design passes allow `git log` and `wfctl ask`, and the contract adds `git log` to the two that lack it. `/plan-review` no longer applies, since the section doesn't cover plan findings. `/full-verify` and the fan-out review skill list no allowed commands. TR-028 covers a narrower problem in how C35 finds the routes.

### TR-023 · MAJOR · fixed

- About: O23 and C17
- Evidence: at the third review, test-plan.md § Obligations O23 expects "one answer, and the right one" for each situation. § Cases C17 only "records which sentence settles it". Step 3 of `quickstart.md` fails when "two sentences disagree, or none applies". Neither compares the answer with `expected.md`. The nine situations C17 adds have no row in `expected.md`, and C17 doesn't name the spec.md line that gives each answer.
- Why it matters: text that gives one clear but wrong answer passes, such as a sentence that sends N17a to a rework. C17 is the only free check of what the text means, since the replays wait on E1.
- Response: C17 now records the answer as well as the sentence, names the source of each expected answer (`expected.md`, a scenario's `Then`, or the edge case's own text), and fails when the answer isn't the expected one. Step 3 of `quickstart.md` does the same.

### TR-024 · MAJOR · fixed

- About: C3, C20, and C29
- Evidence: at the third review, three rows in test-plan.md § Cases leave out part of the outcome their obligation gives. O26 expects the section to say "its lists aren't headings", from FR-022, and C20 checks only the link, `wfctl ask`, and shared sentences. O37 expects it to say "a set can have more than one" explanation, from FR-026, and C29 checks the five explanations, their responses, and what showed it. O9 expects the trigger to apply "whether or not it caused a defect", from FR-009, and C3 doesn't mention that.
- Why it matters: a test written from each row passes when that instruction is missing or removed later. Without the first, an agent could print the facts as a template, which FR-022 rules out.
- Response: C3 now checks "whether or not the correction caused another defect", C20 checks that the lists aren't headings, and C29 checks that a set can need more than one response.

### TR-025 · MINOR · fixed

- About: O23 and C17
- Evidence: at the third review, test-plan.md § Obligations O23 cites "User Stories 1 to 4, and Edge Cases". C17 leaves out three of their situations: a missing or incomplete correction history, new evidence that is only the agent's own check (User Story 2, scenario 3), and one simple finding in code the branch hasn't fixed (User Story 1, scenario 6). C1, C3, C6, and C32 check that the text for them ships.
- Why it matters: the walkthrough wouldn't show whether the installed text settles them. The first one also meets an existing instruction to reassess when the history is incomplete, so two sentences could disagree.
- Response: C17 no longer has its own list. It reads every case, every acceptance scenario, and every edge case from their sources, which includes these three.

### TR-026 · MINOR · fixed

- About: O12, O30, and C8
- Evidence: at the third review, test-plan.md § Cases C8 checks the #1375 commits and the #1304 counts. It doesn't check the counts from the last 60 merged PRs in `decision-map.md`, such as "88 of them (37%) were fixed more than once". spec.md SC-009 measures the result against that 37%.
- Why it matters: a wrong baseline would make the later comparison in SC-009 wrong, and nobody would have checked it.
- Response: C8 and step 6 of `quickstart.md` now recount the share the way `decision-map.md` says, and record the command and the range of PRs. This review ran that count from `b57892d5` and got the same figures: 30 PRs, 238 rules, and 88 fixed more than once.

### TR-027 · MAJOR · fixed

- About: O38, O23, and C29
- Evidence: at the fourth review, test-plan.md § Obligations O38 expected the section to say "when each response fits", and to include code from before the branch only if an agreed criterion needs it. § Cases C29 checked each response "with when it fits". spec.md FR-027 also says that a rework covers "every case of the kind", and that older code no agreed criterion needs changed is tracked. No obligation or unit case named either part.
- Why it matters: a test written from O38 and C29 would pass on text that leaves out covering every case of the kind. That instruction is what separates a rework from another patch for the reported inputs, which is the problem #1346 describes.
- Response: O38 now names both parts, and C29 checks "one parameter each". O49 and C37 also compare every instruction in the contract with its test before the failing tests are committed, so a part a row leaves out is found there. TR-029 covers a narrower gap in the steps for C37.

### TR-028 · MINOR · fixed

- About: O47 and C35
- Evidence: at the fourth review, test-plan.md § Cases C35 found its routes as every command and skill that "points to the findings skill". `/end-session` matched that description, doesn't allow `wfctl ask`, fixes no code finding, and isn't edited by this change.
- Why it matters: a test that followed the row as written would still fail after the change, on a file the plan can't edit.
- Response: C35 now counts a route only when it points to the findings skill's `SKILL.md`, and leaves out `/end-session` and `/plan-review` by name with the reason. We checked the files that list allowed commands. The routes left are the three C35 names.

### TR-029 · MINOR · open

- About: C37 and O49
- Evidence: test-plan.md § Cases C37 fails in two situations: "if an instruction has none, or if the test would still pass with that instruction removed". Step 8 of `quickstart.md`, which gives the steps for C37, has only the first: "If one has none, add it." The fix for TR-027 caused this gap, since it added C37 and step 8.
- Why it matters: someone who follows `quickstart.md` could pair an instruction with a test that checks only part of it and count C37 as done. O49 expects a test "that fails if the instruction is removed". The risk is low, since C37's own row has the full rule, and `plan.md` points to that row.
- Response: add the second situation to step 8, or have step 8 take its conditions from C37, as step 3 does for C17.

## Disagreements

- **E1's answer.** The plan describes the proposal the maintainer agreed to, and this review can't check that part, since the session isn't recorded in these files. The answer names no issue to defer to, which `plan-contract.md` asks for. The plan still treats spending as undecided, so this changes no case.
- **E2's answer.** The maintainer said the issue could stay open until its criteria are delivered, and the plan records that #1346 "stays open". That's firmer. O35 and C27 follow it, and they show only that the PR doesn't close the issue.
- The unit cases show that the text ships, not that agents follow it. The plan says so under P3 and leaves the behavior to E1 and E2, so this isn't a finding.
- O41 and C31 name only the second half of FR-030's naming rule, "never by the finding's ID", and not "name a rule by what the code does". O44 and C32 leave out FR-033's "A sentence or two is enough". Both are in the contract, and O49 and C37 require a test for each instruction there, so these aren't findings. The rows only summarize the contract, as `plan.md` § Reassessment says.
