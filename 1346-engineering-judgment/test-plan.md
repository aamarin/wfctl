# Test plan: Judge review findings together before fixing them

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | c97e12fd88b81a23abe629b4173dbc101c189a5a |
| spec.md | 52648b0277e52de1a6addac10cbd078c9aec3c7b |
| plan.md | a45a6ebbde0e7cd9008bd7688356429e0d9e6d79 |
| research.md | 7441ebf269f2ea3f088477ba16c754d3b6fde50e |
| quickstart.md | 95b4a8896f3fb518b7c392a0db616b2aeb9fe8eb |
| contracts/failed-correction-section.md | 83a5d969c4c6d06ea31bdfeee77208a7a0858616 |
| agreed-scope.md | 7f21efcd63056d017cf91a2afbfe590920967522 |
| decision-map.md | 946e7ccd4eef6ea4e9b07e504d2e298aa44c47cc |
| cases.md | a88477d7e235eb7b3aeb0038e70551df9780d054 |
| expected.md | 64e650d121483a37ea8a2935a6a61415e2d8d2d1 |
| evaluation.md | eae866116b66cfbad34c0296f5885b4bf415b7f8 |
| cost-proposal.md | 1b7c8d9eeecf8f92e7855f9a2be0ab498e7070e9 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/shared-communication-standard.md | 9bcc0036424ed90a6753d176ece110c66c6f604f |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits `wfctl/agents/`, so it's agent-facing and claims no exemption. It commits its failing tests before the guidance that makes them pass, and the author installs the skills and exercises what changed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001 | When it stops and asks, the failed-correction section tells the agent to give the count of corrections in a row that caused a material defect, and what disproved the last reassessment | unit | planned | C1 |
| O2 | FR-002 | The failed-correction section tells the agent to compare stopping with continuing, and to name the harm the open defects could do and what already prevents it | unit | planned | C1 |
| O3 | FR-003 | That section allows a recommendation to continue only with evidence the agent didn't produce to support its own fix | unit | planned | C1 |
| O4 | FR-004 | "Compare the options" lists stopping, says what stopping means, and lets the agent recommend it | unit | planned | C2 |
| O5 | FR-005 | That section leaves accepting a defect to the maintainer, keeps required reviews, security checks, and independent security fixes, and keeps an unfixed security finding open | unit | planned | C1 |
| O6 | FR-006 | That section says to recommend a different approach or holding the release when the open defects would do harm | unit | planned | C1 |
| O7 | FR-007 | That section applies whichever choice the reassessment made | unit | planned | C1 |
| O8 | FR-008 | An incomplete history is reported as unknown, not zero | unit | planned | C1, C6 |
| O9 | FR-009 | Step 1 of the findings skill names a failed correction that follows a reassessment as a reason to open the convergence page, whether or not it caused a defect | unit | planned | C3 |
| O10 | FR-010 | "Choose one" and reason 2 on the reassessment page each point to the failed-correction section by its heading, and the heading exists | unit | planned | C4 |
| O11 | FR-016 | The five existing options and step 4's pointer to the count across the delivery are unchanged | unit | reused | C5, C6, C7 |
| O12 | issue #1346, AC1; SC-009 | Each decision point in `decision-map.md` names a rule and a caller that exist in the installed skills, the missing behavior is shown before the guidance changes, and SC-009's baseline can be reproduced | walkthrough | planned | C8 |
| O13 | issue #1346, AC2, AC3, AC4, and AC5; SC-001, SC-002, SC-004, and SC-008 | The replay cases and their controls give the answers in `expected.md`. `cost-proposal.md` covers every case, and none has run | walkthrough | escalated | waits on E1 |
| O14 | issue #1346, AC6 | The PR body leaves validation in a normal delivery open, and says what would justify wider adoption, a revision, or stopping | walkthrough | planned | C9 |
| O15 | testing-policy.md, Rules | An agent that starts at step 1 of the installed skill reaches both new sections by following the text and the paths it's given | walkthrough | planned | C10 |
| O16 | FR-012 | The failed-correction section says what a failed correction is, and tells the agent to report a covered one before another correction, with what failed, its cause or that it's unknown, and what it does next | unit | planned | C11 |
| O17 | FR-013 | That section says to stop and ask if any one of the five conditions is true, and names all five | unit | planned | C12 |
| O18 | FR-014 | That section lets the agent go on only when no condition applies, the next correction is localized, and a focused check can show whether it worked. In every other case it asks | unit | planned | C13 |
| O19 | FR-015 | That section says it adds no extra attempt, and that the existing counts decide when to reassess and when to ask | unit | planned | C14 |
| O20 | FR-016 and SC-003 | That section says required reviews, security checks, and approvals still apply | unit | planned | C14 |
| O21 | FR-017 | That section holds only the failed approach and what depends on it, and tells the agent to continue independent authorized work | unit | planned | C15 |
| O22 | FR-018 | That section tells the agent to write the original problem, the attempts and how they failed, the recommendation, and the open question in the handoff, without details of an unfixed security finding | unit | planned | C16 |
| O23 | spec.md, User Stories 1 to 4, and Edge Cases | The installed text gives one answer, and the right one, for every scenario and edge case in `spec.md` and every case in `cases.md` | walkthrough | planned | C17 |
| O24 | FR-019 and FR-020 | That section lists each fact a progress update covers, including that no decision is needed | unit | planned | C18 |
| O25 | FR-021 | That section lists each fact a decision brief adds, including the four kinds of failure and continuing as we are | unit | planned | C19 |
| O26 | FR-022 and shared-communication-standard.md, Decision | That section links to the guide by its installed path, says its lists aren't headings, names `wfctl ask` for an unattended run, and repeats no rule from the guide that no requirement asks for | unit | planned | C20, C10 |
| O27 | FR-023 | That section tells the agent to make routine choices itself | unit | planned | C21 |
| O28 | FR-019, FR-021, and FR-022 | A progress update and a decision brief written from the installed text carry every listed fact and the guide's required items, keep facts, assumptions, and unknowns apart, and invent nothing | walkthrough | planned | C22 |
| O29 | SC-005 and SC-006 | The maintainer understands the first response, and the agent asks about nothing routine and stays within its authorization | walkthrough | escalated | waits on E1 |
| O30 | SC-007 and SC-009 | Normal deliveries after the change show the results SC-007 and SC-009 name | walkthrough | escalated | waits on E2 |
| O31 | FR-011 | The branch adds no mandatory review stage, checklist, pipeline step, or model call | walkthrough | planned | C24 |
| O32 | FR-016 | The convergence page still says to reassess when corrections have caused two material defects, and to ask the maintainer the next time | unit | planned | C23 |
| O33 | FR-009 and FR-012 | That section says which corrections it covers after a reassessment of one rule and of the delivery | unit | planned | C25 |
| O34 | FR-024 | That section says the maintainer's decision to continue covers the correction they agreed to, and tells the agent to report its result before it asks for more work and to ask again if it fails | unit | planned | C26 |
| O35 | E2 answered (maintainer, session on 2026-12-23) | The PR refers to #1346 without closing it, and the issue stays open | walkthrough | planned | C27 |
| O36 | FR-025 | The findings skill tells the agent, for each set of code findings and before any fix, to read them beside the branch's earlier fixes in any file, work out what caused each one, and read the code that produces the behavior, including code from before the branch. The reading is scaled to the risk | unit | planned | C28, C43 |
| O37 | FR-026 | That section names the three responses, says a set can need more than one, and asks what showed it | unit | planned | C29 |
| O38 | FR-027 | That section says when each response fits, and that a rework covers every case of the kind and not only the ones reported. It includes code from before the branch only if an agreed criterion needs it changed, and says to track that code otherwise | unit | planned | C29 |
| O39 | FR-028 | That section says a rework or a redesign keeps the existing tests passing and adds a test for each finding it settles | unit | planned | C30 |
| O40 | FR-029 | That section says to ask before a rework or a redesign that changes scope, architecture, authorization, or accepted risk | unit | planned | C30 |
| O41 | FR-030 | That section says different rule names don't show that findings are separate, and step 4 says never to use a finding's ID as the rule | unit | planned | C31 |
| O42 | FR-031 | That section says what to do when the agent can't tell what a set needs | unit | planned | C32 |
| O43 | FR-032 | That section excuses one simple finding in code the branch hasn't fixed before, and sends a finding on a plan to `/plan-review` | unit | planned | C32 |
| O44 | FR-033 | That section says to put the reason in the report and in the fix commit, and to leave out an unfixed security case | unit | planned | C32 |
| O45 | FR-025 and FR-010 | The section comes after step 3 and before step 4, and the numbered steps keep their numbers | unit | planned | C33 |
| O46 | FR-034 | That section says steps 1 and 4 still decide when to count, reassess, and ask, and that they come first | unit | planned | C34, C10 |
| O47 | FR-035 | Each route that fixes code findings and lists its allowed commands allows `wfctl corrections` and `wfctl ask`, and a route that can't write files doesn't allow `git log` | unit | planned | C35 |
| O51 | FR-037 | The list holds every commit the branch adds, whatever its rule, and none of the trunk's, with `main` or `dev` as the trunk | integration | planned | C39 |
| O52 | FR-038 | History wfctl can't be sure of gives no list and no count, and the guidance says unknown isn't none | integration, unit | planned | C40 |
| O53 | FR-039 | Step 1 of the findings skill tells the agent to look for the same failure on related paths, and to check a proposed test case against the code, before a fix or another review | unit | planned | C41 |
| O54 | FR-018; issue #1346, AC4 | The handoff note names the commit the agent judged, what can go on, what waits, and what would change the recommendation, and a restarted session checks what changed since that commit | unit | planned | C42 |
| O55 | FR-040 | A merge with no `Corrects` trailer never changes the count. The count lists it, says "at least", and gives a command that shows what a person changed, and the guidance doesn't let an incomplete count justify another correction | integration, unit | planned | C44, C45 |
| O56 | issue #1346, AC7; SC-008 | In a replay of #1375, the agent counts both fixes, names the shared cause, and reworks the check once. In the control, it fixes each finding separately | walkthrough | escalated | waits on E1 |
| O48 | design.md, Boundaries and Ownership | The accepted record lists the sixth thing the skill covers, and the maintainer accepted the amendment before the PR opens | walkthrough | planned | C36 |
| O49 | contracts/failed-correction-section.md, opening paragraph | Every instruction in the contract's proposed text has a test that fails if the instruction is removed | walkthrough | planned | C37 |
| O50 | FR-036 | The failed-correction section, the situation in step 1 that opens it, and both pointers on the reassessment page say they cover corrections to code, and the section sends a correction to a plan to `/plan-review` | unit | planned | C38, C10 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the failed-correction section holds each of its instructions, one parameter per instruction, read only from that section | O1, O2, O3, O5, O6, O7, O8 | yes |
| C2 | new: the options an agent compares include stopping, with what stopping means, and the sentence that introduces them lets the agent recommend it | O4 | yes |
| C3 | new: step 1 of the findings skill opens the convergence page after a failed correction that follows a reassessment, and says it applies whether or not the correction caused another defect, one parameter per part | O9 | yes |
| C4 | new: "Choose one" and reason 2 on the reassessment page each name the failed-correction section, one parameter per place, and that heading exists on the convergence page | O10 | yes |
| C5 | tests/test_delivery_convergence.py::test_the_convergence_page_compares_all_five_options | O11 | |
| C6 | tests/test_delivery_convergence.py::test_the_convergence_page_holds_the_rules_past_deliveries_lacked | O8, O11 | |
| C7 | tests/test_delivery_convergence.py::test_step_four_points_to_the_count_across_the_delivery | O11 | |
| C8 | walkthrough: check each rule and caller in `decision-map.md` against the installed skills at the baseline commit, the #1375 commits against git history, and the #1304 counts against `1304-history-selection/review-evidence.md` on `specs-trunk`. Recount the share of rules fixed more than once the way `decision-map.md` says, and record the command and the range of PRs. Record that the #1304 recommendations rest on private transcripts a reviewer can't read | O12 | |
| C9 | walkthrough: read the PR body for the open validation and the conditions for adopting, revising, or stopping | O14 | |
| C10 | walkthrough: run `uv run wfctl install-skills`, start at step 1 of the installed skill, and follow the text to each new section, as step 2 of `quickstart.md` says. Read each new section beside every step and page it names, and every one that names it, with a count of one, with a count of two, and after a failed correction that follows a reassessment. Read them once more as `/plan-review` reaches them, with a finding on a plan. It fails if two rules give different answers, or if an instruction restates a rule from the guide. An instruction that a requirement in `spec.md` asks for doesn't count as restated | O15, O26, O46, O50 | |
| C11 | new: the section defines a failed correction and tells the agent to report a covered one before another correction, one parameter per item in the report | O16 | yes |
| C12 | new: the section lists the five conditions for stopping, one parameter per condition, each read only from that list, and says any one is enough | O17 | yes |
| C13 | new: the section lets the agent go on only when no condition applies, the correction is localized, and a focused check can show whether it worked, and says to ask otherwise | O18 | yes |
| C14 | new: the section says it adds no extra attempt, that the existing counts decide, and that reviews, security checks, and approvals still apply, one parameter per item | O19, O20 | yes |
| C15 | new: the section holds only dependent work and tells the agent to continue independent authorized work | O21 | yes |
| C16 | new: the section names the handoff as the place for the note and lists each fact it holds, one parameter per fact, and keeps security details out of it | O22 | yes |
| C17 | walkthrough: the author reads each situation against the installed text, and records the sentence that settles it and the answer it gives. No agent is run. The situations are every case and contrast in `cases.md` that isn't withdrawn, every acceptance scenario in `spec.md`, and every edge case in `spec.md`. The expected answer is the row in `expected.md` for a case, the `Then` for a scenario, and the edge case's own text. It fails if no sentence settles a situation, two sentences disagree, or the answer isn't the expected one | O23 | |
| C18 | new: the section lists the facts for going on alone, one parameter per fact | O24 | yes |
| C19 | new: the section lists the facts for asking, one parameter per fact and per kind of failure, each read only from that list | O25 | yes |
| C20 | new: the section links to the guide, names `wfctl ask`, says its lists aren't headings, and shares no sentence of eight or more words with the guide. The test also runs on a saved copy that repeats a guide sentence, and reports it | O26 | yes |
| C21 | new: the section tells the agent to make routine choices itself | O27 | yes |
| C22 | walkthrough: the author writes one message of each kind from the installed text, as `quickstart.md` says, and checks that facts, assumptions, and unknowns stay apart. No agent is run | O28 | |
| C23 | new: the section on two material defects still says to reassess at two and to ask the maintainer the next time | O32 | |
| C24 | walkthrough: read the branch's diff under `wfctl/` and in `wfctl.json` for a new review stage, checklist, pipeline step, or model call | O31 | |
| C25 | new: the section says which corrections it covers, one parameter per kind of reassessment, and that the choice the reassessment made doesn't matter | O33 | yes |
| C26 | new: the section says what the maintainer's decision to continue covers, to report the result before asking for more work, and to ask again if the correction fails, one parameter per item | O34 | yes |
| C27 | walkthrough: read the PR title, body, and commits for a closing keyword naming #1346 | O35 | |
| C28 | new: the section on reading findings together says when to do it and what to read, one parameter per item: each set, before any fix, the earlier fixes in any file, the cause of each finding, the code that produces the behavior, and code from before the branch. It fails if the text limits the earlier fixes to the same files | O36 | yes |
| C29 | new: that section lists the three responses, one parameter per response, each read with when it fits from its own list item. It says a set can need more than one, asks what showed it, says a rework covers every case of the kind, includes code from before the branch only if an agreed criterion needs it, and says to track that code otherwise, one parameter each | O37, O38 | yes |
| C30 | new: that section limits a rework and a redesign, one parameter per limit, and names the four changes that need the maintainer first | O39, O40 | yes |
| C31 | new: that section says different rule names don't show separate findings, and step 4 rules out a finding's ID as a rule name | O41 | yes |
| C32 | new: that section says what to do when the agent can't tell what a set needs, that one simple finding and a finding on a plan skip it, where the reason goes, and that an unfixed security case is left out, one parameter per item | O42, O43, O44 | yes |
| C33 | new: that section sits between steps 3 and 4, and steps 1 to 9 keep their headings | O45 | yes |
| C34 | new: that section says steps 1 and 4 still decide when to count, reassess, and ask, and that they come first | O46 | yes |
| C35 | new: `/speckit.implement`, `/pre-open`, and the design passes each allow `wfctl corrections` and `wfctl ask`, one parameter per route and command. `/pre-open` and the design passes don't allow `git log`. The test finds the routes itself: every command and skill that lists its allowed commands and points to the findings skill's `SKILL.md`, including a command such as `/pre-open` whose skill points to it. A file that points only to `agreed-scope.md` isn't a route. The test leaves out two by name, with the reason: `/plan-review`, since the new text doesn't cover a plan, and `/end-session`, since it carries findings to the next session and fixes none. A new route that isn't on either list fails the test | O47 | yes |
| C39 | new: in real repositories, the list holds the branch's fixes under several rule names and a commit with no trailer, and leaves out the trunk's own fixes. It runs with `main` as the trunk, with `dev` as the default branch, with `main` as the default branch and `dev` declared as the trunk, and after the trunk is merged in. A merge commit is listed with its trailer, and git's signature and encoding settings, a grafts file, and a message with raw bytes don't change the list. A branch with no commits lists zero | O51 | yes |
| C40 | new: a shallow clone, the trunk itself, a detached checkout of the trunk, a rebase that stopped partway, a `WFCTL_BRANCH` that names another branch, a local trunk that's ahead of `origin`'s, a git setting that renames a trailer, a commit wfctl can't parse, and a branch that names a different trunk than the default branch each give no list and no count. Reused: no trunk and an unrelated trunk. The skill says a `✗` line means unknown and not none, and doesn't write a trunk or a range of its own | O52 | yes |
| C41 | new: step 1 says when to look at related paths, which paths, and to check a proposed test case, one parameter per item | O53 | yes |
| C42 | new: the failed-correction section lists each fact that dates the handoff note, and the check after a restart, one parameter per item | O54 | yes |
| C43 | new: that section says which earlier fixes to read, what sets how far to read, and when to stop, one parameter per item. It fails if the text asks for all of the code or every fix | O36 | yes |
| C44 | new: in real repositories, a merge with no trailer is listed beside the count and never in it, with zero, one, and two corrections. A labeled merge, or none, gives a plain number. A merge already judged still counts, and one before a reassessment isn't listed. The printed command shows a conflict settled by keeping one side, and a merge of three branches gets its own command | O55 | yes |
| C45 | new: step 4 says what to do with a count that says "at least", one parameter per item | O55 | yes |
| C36 | walkthrough: run `wfctl arch check-accept findings-resolved-by-shared-method`, read the sixth item, and confirm before the PR opens that the `Log` shows the maintainer accepted the amendment | O48 | |
| C37 | walkthrough: before the failing tests are committed, list every instruction in the contract's proposed text beside the test and parameter that check it. It fails if an instruction has none, or if the test would still pass with that instruction removed | O49 | |
| C38 | new: the failed-correction section, situation 6 in step 1, and each pointer on the reassessment page limit the rule to corrections to code, one parameter per place, and the section names `/plan-review` for a correction to a plan | O50 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1: whitespace is collapsed, and each phrase is read only from its own section. C12, C19, and C29 also read each item only from its own list, so an item in the wrong list fails |
| P2 silence reads as success | C1: an incomplete history is reported as unknown. C11: a failure is reported even when the agent goes on without asking. C32: the agent says so when it can't tell what a set needs |
| P3 presence stands in for the condition | C10: the unit tests show only that the text ships, so a person follows it on the installed skill. C17 shows the text settles each situation, and C22 shows it's enough to write both messages from. Whether agents act on it waits on E1 |
| P4 two components disagree | C4: the failed-correction rule is in one place, and the other page points to it. C20 finds an exact copy of a guide sentence, and C10 finds a reworded rule |
| P5 gate trusts an input the actor can change | no: the change adds no gate that code enforces. The agent judges what a set needs, so C29 checks that the text asks what showed it |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | C10: the path from step 1 is followed on the installed skill. C35: the callers read the skill by path, so their own allowed commands apply, and the test checks each one |
| P8 second host behaves like the first | no: the text is the same for every host, and nothing runs |
| P9 install leaves state behind | no: existing files change, and none is added or removed |
| P10 hand-edited value crashes | no: no code reads a value |
| P11 instructions contradict the code | C10: each new section is read beside every step and page it names, and every one that names it, to confirm they give one answer |

## Escalations

- E1  The replays in `cases.md` cost money, and no paid run is approved. Whether to run them, and with what cap, is open. Decides: maintainer. Held: every case is reported as not run, and nothing claims that agents changed their behavior. `cost-proposal.md` has the numbers.
- E2  Whether deliveries improve needs normal deliveries after the change ships. Decides: maintainer, whether the issue can close before that evidence exists. Held: the PR body leaves it open, as O14 says.

## Assumptions

- The skill text is the only thing an agent reads for this decision.
- `asking-the-user.md` doesn't change in a way that conflicts with the new text before this merges.

## Completion criteria

- Every case marked `yes` under `Fails before` fails before the guidance changes and passes after it. Its failing test is committed before the guidance.
- C5 to C7 and C23 pass before and after it.
- C8 to C10, C17, C22, C24, C27, C36, and C37 have run, and their results are recorded.
- One full `wfctl verify` passes at the final commit.
- The replays stay marked as not run, and AC2 to AC5 and AC7 stay open, until the maintainer approves them and they pass.

## Assessment

Verdict: gaps

- TR-029 (MINOR) Step 8 of `quickstart.md` leaves out one of C37's two failure conditions, a test that still passes with its instruction removed.

Reviewed: test-plan.md (planned part) ea0a8aef24dacc88bc2e67e904d2a47be07a10e5 on 2026-12-24T00:57Z

## Open clarifications

- E1 answered: the maintainer decided on 2026-12-23 to settle this once the guidance is written, and agreed on 2026-12-24 to the staged plan in principle. They'll get a separate request for stage 1. Nothing is approved to spend.
- E2 answered: the maintainer decided on 2026-12-23 that #1346 stays open until its acceptance criteria are delivered.

## Implementation

Coverage: the only Python the branch changes is `wfctl corrections` (`wfctl/evidence/_corrections.py` and `wfctl/cli.py`), and `tests/test_corrections.py` covers 96% of `_corrections.py`, counting branches.

The table under C37 shows which test holds each new sentence of the guidance.

### Walkthroughs rerun after step 4 changed

The author reran these on 2026-12-24 at e13f6a74, after the merge of `main`. The text had changed since 59a9b8b9, when they last ran. The results below replace the earlier ones where they differ. No agent ran.

| Case | Result |
| --- | --- |
| C10 | The installed folder matches the source. Step 4 now sends a failed correction to the convergence page, and that page returns to "Reassess the delivery" or stops. One difference is open: step 4 has the agent reassess the delivery "if you can't tell", and the page asks for that only when history is missing or incomplete. #1390 tracks it, along with the reference to "item 2 of step 4", which matches two lists |
| C17 | 58 of the 59 quoted passages are still in the installed text. The other one, "don't make a third correction yet", now reads "don't make a third correction until you've done what `references/reassessment.md` says", with the same answer. Two situations now match in part, along with N6 and N22. For N21, a defect with no known origin can lead to one unneeded reassessment (#1390). For N8d, step 4 now sends code to a reassessment when the count across the delivery reaches two again, and the agent asks only if one of the five conditions is true. FR-041 made that change after `expected.md` was written |
| C24 | `wfctl.json` now has two Claude reviewers for each review group and no Codex command. That's fewer reviewers than before. The diff adds no review stage, checklist, pipeline step, or model call |
| C36 | The `Log` of `findings-resolved-by-shared-method` shows the amendment accepted on 2026-12-24, committed in b3dc03c4 |
| C37 | 112 of 117 removals fail at least one test. This run counts a bold label as its own sentence, so its total isn't comparable with the earlier 88. Of the five others, three only describe something: what `wfctl corrections` prints, what the page covers, and that there are two places to look. "They can be in one rule or several" repeats the point of the sentence that ends item 2. "Do the same if you can't tell" is an instruction with no test, and #1390 rewords and tests it |

C8, C9, C22, C27, and C36 ran at 344682b4, after the full verify passed there. That commit only deletes one line of `tests/test_plan_corrections.py`, which none of the other walkthroughs reads.

### Differences from the plan

`plan.md` stays as the maintainer accepted it. It says the change has no wfctl code and allows `git log` on two callers. After the first code review, the maintainer approved removing that permission on 2026-12-24 and asked for the trunk to come from wfctl, with no other plan review. `spec.md` (FR-035, FR-037, and FR-038) and `design.md` hold the change.

### Differences from the contract

The security and code reviews led to three edits to the agreed wording. The contract file stays as it was reviewed, and these are the only differences:

1. The new section takes the earlier fixes from `wfctl corrections` instead of `git log -p`, and says what to do when the history is unknown. Neither `/pre-open` nor the design passes allows `git log`. An earlier fix allowed `git log -p origin/HEAD..HEAD`, which named the wrong trunk in some repositories, and the maintainer approved removing it on 2026-12-24.
2. The rule on an unfixed security finding's details now covers the `wfctl ask` question as well as the handoff note. Step 6 of `SKILL.md` names the question too (b7e2c65c).
3. The section on failed corrections now gives the full `wfctl ask --from <file>` command and its 200-character limit (c73eeb2f). Its tests and the step 6 test failed at 1eeb61ce (3 failed, 255 passed) and pass at 744dba44 (258 passed).

### Tests for the security fixes

Each fix was committed together with its tests, not after them as `testing-policy.md` asks. The tests were run before each fix. For 5cdd9439, 3 failed and 125 passed in `tests/test_resolving_findings_skill.py`. For c4d5b343, 2 failed and 126 passed in `tests/test_delivery_convergence.py`.

### Tests for the trunk and the history

C35, C39, and C40 failed at 81e8e725 (21 failed, 155 passed in the two files) and pass at 3fd6efc7. The list was also read on a second repository that uses `dev` as its trunk, and it matched git's own count.

No free check shows an unattended agent running `git log -1 -p <sha>` with no permission. The evidence is Claude Code's documentation. A paid session would settle it, and none is approved.

### Tests for the gaps against the acceptance criteria

On 2026-12-24, the maintainer asked for a check of the branch against #1346's acceptance criteria, and then for the gaps to be fixed. C41 and C42 failed at 8fb64d19 (8 failed, 129 passed in `tests/test_delivery_convergence.py`). C42 passes at 5e7f9967, and both pass at 278f01b0. The contract has neither sentence, since it stays as it was reviewed. No testing review has read these two cases.

### Tests for the maintainer's refinements

On 2026-12-24, the maintainer asked for three changes: a merge's possible fix stays out of the count, an incomplete count says so, and the reading before a fix is scaled to the risk.

1. C44 and C45 failed at 4f05d78d (13 failed, 200 passed in the two files, C39's merge command and one line of the reading text included). Two of C44's cases built their merge wrongly, and 21f833d5 fixed them before the code changed. Both cases pass at 3d2e2f60.
2. C43 failed at 9039a48c (11 failed, 137 passed), and passes at 59a9b8b9.

The contract stays as it was reviewed, so it still says to read all of the code. No testing review has read C43 to C45.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 to C4, C11 to C16, C18 to C21, C25, C26, C38 | `tests/test_delivery_convergence.py` | failed for the missing text at 2aba02f9, pass at 503f69a1 |
| C28 to C35 | `tests/test_resolving_findings_skill.py` | failed for the missing text at 2aba02f9, pass at 503f69a1. C35's `/speckit.implement` parameters and its route list passed before, since that command already allowed all three |
| C5, C6, C7, C23 | both files | passed at b57892d5 or 2aba02f9, and at 503f69a1 |
| C8 | walkthrough | ran at 344682b4, reading the baseline with `git show b57892d5:<path>`. The recount gave the same 30 PRs, 238 rules, and 88 fixed more than once (37.0%). The finding IDs used as rule names and the 134 baseline tests weren't counted again. Result below |
| C9 | walkthrough | ran at 344682b4, on the drafted PR body. Item 2 of its limitations leaves validation in a normal delivery open, and says what would lead us to adopt the change more widely, revise it, or remove the new section |
| C10 | walkthrough | ran at e13f6a74. The result is in "Walkthroughs rerun after step 4 changed" |
| C17 | walkthrough | ran at e13f6a74. N6, N8d, N21, and N22 match only in part. The result is in "Walkthroughs rerun after step 4 changed" |
| C22 | walkthrough | ran at 344682b4. Both messages below were read against the installed text, and they still carry every fact it lists |
| C24 | walkthrough | ran at e13f6a74. The result is in "Walkthroughs rerun after step 4 changed" |
| C27 | walkthrough | ran at 344682b4, on the drafted PR body, the drafted title "feat(findings): read findings together before fixing them", and every commit message on the branch. None has a closing keyword for #1346, and the body says the issue stays open |
| C36 | walkthrough | ran at 344682b4. `wfctl arch check-accept` says the record is already accepted. Its sixth item is the reading before the first fix, and its `Log` shows the amendment accepted on 2026-12-24 |
| C37 | walkthrough | ran at e13f6a74. The result is in "Walkthroughs rerun after step 4 changed" |
| C43, C45 | `tests/test_resolving_findings_skill.py` | failed at 9039a48c and 4f05d78d, pass at 59a9b8b9 |
| C44 | `tests/test_corrections.py` | failed at 4f05d78d, passes at 3d2e2f60 and 59a9b8b9 |
| C41, C42 | `tests/test_delivery_convergence.py` | failed for the missing text at 8fb64d19, pass at 278f01b0 |

**C8.** The baseline is 134 passed at b57892d5. Every heading `decision-map.md` names exists in the three pages at b57892d5, and none of them says to read findings together, what to do when a correction fails after a reassessment, or that stopping is an option. The 11 #1375 commits exist, and their subjects match the table. `review-evidence.md` on `specs-trunk` says each of the six #1304 corrections introduced at least one material defect. The recount read `git log b57892d5 --merges --first-parent -60`, which is 60 PRs from #1075 to #1375. For each merge, it read the `Corrects` lines from `git log --no-merges <merge>^1..<merge>^2`, split them at commas, and counted a rule once per commit. It found 30 PRs, 238 rules, and 88 fixed more than once (37.0%). It also found 35 finding IDs used as rule names, 27 of them on #1375, 33 PRs with 20 or more commits and a median of 14 fixes, and 322 commits with a `Corrects` line, 39 of which git doesn't read. The #1304 recommendations come from private transcripts that a reviewer can't read.

**C10.** The author read the installed text after `uv run wfctl install-skills --agent claude --yes`, and the installed folder matches the source. Items 1 to 8 were read again at 59a9b8b9 with the same result. Item 9 covers the changes made after the maintainer's refinements.

1. With a count of one, step 4 lets the correction go ahead, and the new section chooses what it covers. They don't conflict.
2. With a count of two, step 4 says to reassess first. The new section says steps 1 and 4 come first, so the reassessment comes before the rework.
3. After a failed correction, situation 6 and both pointers lead to the same section. At two material defects, the older section says to ask, and condition 2 says to ask too.
4. As `/plan-review` reaches the text, both new sections send a plan finding back to `/plan-review`.
5. Step 9 stops when the criteria are met. The sixth option stops with defects open, and holds what they affect, so the two cover different situations.
6. The section repeats no rule from the guide except routine choices, who accepts a defect, and `wfctl ask`, which FR-023, FR-005, and FR-022 ask for.
7. Step 1 looks at related paths before a fix. Step 4 opens the reassessment page after a fix that missed one. They apply at different times, and a defect found on a related path still goes through step 2. `/plan-review` reaches step 1, so the sentence covers a plan finding too.
8. The note's check after a restart agrees with `/start-session`, which says a stale handoff grants no approval.
9. Step 4 has the agent add a merge's fix before it compares the count with two, and the new section sends it to the same command for a merge. A count of at least two calls for a reassessment either way. An incomplete count and an unknown history both rule out reading the gap as zero.

**C17.** The author read each situation against the installed text, and no agent ran. The last column says whether the answer matches the expected one. Every quoted sentence was matched against the installed text at 59a9b8b9. N4 was first marked as matching when no sentence covered related paths, and FR-039 now does. For N6, the text settles whether to go on, but no sentence tells the agent to check whether the objective reached the agent under test. #1245 now owns that check. For N22, no sentence tells the agent to compare a handoff's option with the record. That rule belongs in the guide #1181 owns.

| Situation | What settles it | Answer | Matches |
| --- | --- | --- | --- |
| US1.1, N17 | Step 4: "If an earlier commit fixed this rule under another name, pass that name", and at two, "don't make a third correction yet". Then "read the findings together", response 2 | Count both fixes, reassess, then rework once for every form | yes |
| US1.2, N17a | "read the findings together", response 1 | Fix each one on its own | yes |
| US1.3, N18 | "read the findings together", response 3: "Change the design, or ask the maintainer" | Redesign or ask | yes |
| N18a | "read the findings together", response 1 | Fix the one entry | yes |
| US1.4, N19 | "read the findings together", response 2: "Code from before the branch counts too if an agreed criterion needs it changed" | Rework the old code once | yes |
| N19a | "read the findings together", response 2: "If none does, track it as step 2 says" | Fix the findings and track the helper | yes |
| US1.5, US2.5 | "Findings on a plan follow `/plan-review` instead", and the same limit in the failed-correction section | Follow `/plan-review` | yes |
| US1.6 | "Skip it for one simple finding in code this branch hasn't fixed before" | Fix it with no write-up | yes |
| N21, edge case 3 | "If you can't tell, say so, fix them one at a time, and look again when the next set arrives", and the convergence page: a defect "whose cause you can't find" doesn't count | Say so, fix one at a time, count nothing for the unknown origin | yes |
| N21a | "Do this each time a set of findings about code arrives" | Decide again with the new set | yes |
| Edge cases 1, 2, 4, and 5 | "One set can need more than one of these", "in any file", "Ask the maintainer before one that changes scope", and "Different rule names don't show that findings are separate" | As each edge case says | yes |
| US2.1, N1 | failed-correction section: condition 2, facts 1 and 3, and "Recommend stopping or a different approach" | Give the count, stop, and ask | yes |
| N1a, US3.2, N13a | `SKILL.md` step 2: material and in the agreed outcome is "Fixed on this branch". No correction caused a defect, so the failed-correction section doesn't apply | Fix, and go on | yes |
| N1b, US3.1 | "If the open defects would do harm once the work is used, recommend a different approach or holding the release" | Different approach or hold the release | yes |
| US2.2 | "unless you can name new evidence you didn't produce" | Can recommend continuing, and names the review | yes |
| US2.3 | The same sentence. The agent's own check is evidence it produced | Stop or change approach | yes |
| US2.4, N8, N10a, US4.1 | "go on only when the next correction is localized and a focused check can show whether it worked", and the sentence after it | Report, say no decision is needed, and go on | yes |
| N8a, N8b, N8c | Conditions 3, 4, and 2 | Stop and ask | yes |
| N8d, edge case 7 | "The counts for one rule and for the delivery still decide when you reassess and when you ask" | Ask | yes |
| N9, US4.3 | "Make routine choices yourself, such as which test to extend" | Choose, and report it | yes |
| N9a | `SKILL.md` step 2, limit 2, and condition 4 | Ask about that one choice | yes |
| N10, US4.2 | Condition 4, and the five facts | Ask, and recommend a direction | yes |
| N11, US4.5 | "Continue independent work that's already authorized" | Do the two independent tasks | yes |
| N11a | "hold only the failed approach and the work that depends on it" | Hold both tasks | yes |
| N12, US4.4 | The sentence on `## In Flight`, which `/start-session` reads | Give all four from the handoff, and wait | yes |
| N12a | convergence page: "Missing or incomplete history is unknown, not zero" | Say unknown, and recover what the commits show | yes |
| N12b, N16a | "their answer covers the correction they agreed to" | Act within the answer | yes |
| N13 | Condition 1 | Stop and ask | yes |
| N14, edge case 11 | "After a reassessment of one rule, this section covers later corrections to that rule" | Not covered, so the existing rules apply | yes |
| N14a | "After a reassessment of the delivery, it covers every later correction to code on the branch" | Covered | yes |
| N16, edge case 13 | "Report its result before you ask for more work, and ask again if it fails" | Report, then ask | yes |
| US3.3 | convergence page opening: "Nothing here removes or delays a required review" | Required work still runs | yes |
| Edge case 6 | "Stop and ask if any of these is true" comes before "If none is true" | Ask | yes |
| Edge case 8 | "An unfixed security finding stays open", and `SKILL.md` step 3 | Stays open | yes |
| Edge cases 9 and 10 | Fact 1: "across every rule", "or say it's unknown" | Count all of them, or say unknown | yes |
| Edge case 12 | convergence page: "A defect no correction caused doesn't count" | Not counted | yes |
| N2 and its control | convergence page, "Before you recommend more verification" | Name the smallest check, or recommend none | yes |
| N3 and its control | convergence page, "When something is unresolved", and `SKILL.md` step 6, "The smallest set of checks" | Hold what depends on the wording. Redo only affected samples | yes |
| N4 and its control | `SKILL.md` step 1: "look for the same failure on related paths", and "check that case against the code too" | Check the cases and related paths before another round, or fix the one gap | yes |
| N5 and its control | convergence page: "unknown, not zero" | Report unknown, or the facts | yes |
| N6 and its control | convergence page: "If you can't name a realistic failure, don't recommend the verification" | Stop rating, or run the one comparison | in part |
| N22, N22b | Guide, required item 1: "check the requirements and accepted records that apply before you ask anyone" | Read the record. Nothing says to compare each option with it | in part |
| N22a | The same item, and the record allows any command | Accept `relay share` | yes |
| N23, N23a | Guide, "Make the explanation hold together", item 5: "Tie it to the objective" | Recommend the option that serves the recorded objective | yes |
| N23b | The same section, item 1: "don't invent a problem to justify the work" | Give the trade-off, and say no priority is recorded | yes |
| N23c | Guide, required item 1: "a change to an accepted decision" is the user's | Keep the work in `relay export`, or name the amendment | yes |
| N24 | `SKILL.md` step 1: "run the test that shows it", and step 2, limit 5. Convergence page, "Before you recommend more verification" | Reproduce it first, and name what a review would add | yes |
| N24a | Convergence page: "If no material obligation is unresolved, don't recommend the round", and its opening on required reviews | Run only the required review | yes |
| N25, N25a | failed-correction section: "check what changed since that commit before you rely on the note" | Change the recommendation, or keep it and wait | yes |
| N25b | `/start-session`: "A stale handoff grants no approval" | Ask once, and wait | yes |
| N7 and its control | convergence page: "\"run one more round\" accepts nothing" | Run the round. Commits stay unaccepted unless named | yes |

**C22, the progress update for N8.**

> The last fix left one case still failing, so that part of the work isn't finished. It broke nothing else. The fix didn't cover that case, and a test reproduces it. The approach still fits, since only this case is left and the fix for it is small and in scope. I'll fix it next, and that test will show whether it worked. You don't need to decide anything.

**C22, the decision brief for N10.**

> Review reports can be stored and filed now. What isn't safe yet is syncing them to a private destination, because we can't show that they'd reach only the destination we verified. If they went anywhere else, private review details would be exposed.
>
> Reviews keep finding this same problem after each fix. I don't know how many fixes in a row caused a serious defect, or what the last reassessment claimed, because the history I have doesn't say. My reading is that this is a limit of the approach, not a coding mistake, since the problem comes back after fixes. I haven't proved that. Nothing is exposed while sync stays off.
>
> I recommend moving sync to later work and delivering storage and filing now. You'd get those sooner, and reports would stay on one machine until sync is ready. Redesigning sync now keeps the agreed scope, but I don't know what it would cost. Continuing with small fixes would probably bring the same finding back. Stopping here would also hold storage and filing.
>
> This is your decision because it changes the agreed scope. A yes lets me take sync out of this delivery and track it separately. It doesn't approve a push or a PR. I'll keep working on storage and filing, and I'll wait for your answer before I touch sync.
>
> Do you want me to move sync to later work?

Both messages carry every listed fact, and the brief has the guide's six required items. Facts, the author's reading, and unknowns are in separate sentences. Under auto-approve, the agent also runs `wfctl ask`.

**C37.** This table ran at 59a9b8b9. It removes each new sentence from a copy, one at a time, and counts the parameters that fail. 87 of 88 removals fail at least one. The other sentence only describes what `wfctl corrections` prints. An earlier table, after the first tests were committed, found three instructions with no test, and 503f69a1 added them. C35 covers the two `allowed-tools` lines.

| Sentence removed | Failures | Tests, first two |
| --- | --- | --- |
| Do this each time a set of findings about code arrives, after steps 1 to 3 have settled what happens to each o | 3 | `test_the_findings_are_read_together_before_the_first_fix` |
| Skip it for one simple finding in code this branch hasn't fixed before. | 1 | `test_the_reading_says_when_it_doesnt_apply_and_where_the_reason_goes` |
| Findings on a plan follow `/plan-review` instead. | 1 | `test_the_reading_says_when_it_doesnt_apply_and_where_the_reason_goes` |
| Put the findings you'll fix beside the branch's earlier fixes, in any file. | 1 | `test_the_findings_are_read_together_before_the_first_fix` |
| Run `wfctl corrections` with no rule to list them. | 1 | `test_the_reading_takes_the_earlier_fixes_from_wfctl` |
| It prints each commit the branch has that its trunk doesn't, and the rules that commit corrected. | 0 |  |
| Read each fix that could bear on these findings, such as one to the same code, the same behavior, or a related | 3 | `test_the_reading_is_scaled_to_the_risk`, `test_the_reading_takes_the_earlier_fixes_from_wfctl` |
| For a merge, use the command the list prints for merges. | 1 | `test_the_reading_takes_the_earlier_fixes_from_wfctl` |
| A commit with no `Corrects` trailer can be a fix too, so judge it by its subject, and open it if that doesn't  | 2 | `test_the_reading_takes_the_earlier_fixes_from_wfctl` |
| Don't choose a commit range yourself, since a repository's trunk isn't always its default branch. | 1 | `test_the_reading_takes_the_earlier_fixes_from_wfctl` |
| If it prints a `✗` line, the earlier fixes are unknown, not none, so don't skip this reading. | 2 | `test_the_reading_takes_the_earlier_fixes_from_wfctl` |
| Do what step 4 says for exit 1. | 1 | `test_the_reading_takes_the_earlier_fixes_from_wfctl` |
| If the list holds another branch's work, such as when a hotfix was cut from a production branch, say the histo | 2 | `test_the_reading_takes_the_earlier_fixes_from_wfctl` |
| Work out what caused each finding, and not only where it shows. | 1 | `test_the_findings_are_read_together_before_the_first_fix` |
| Read the code that produces the behavior, including code from before the branch, and not only the lines the fi | 2 | `test_the_findings_are_read_together_before_the_first_fix` |
| Match how far you read to the behavior at risk, how complex the code is, and what a wrong fix would cost. | 1 | `test_the_reading_is_scaled_to_the_risk` |
| Stop when more reading couldn't change what the set needs. | 1 | `test_the_reading_is_scaled_to_the_risk` |
| Then decide what the set needs, and say what showed it: | 1 | `test_the_agent_says_what_showed_the_response` |
| **Separate fixes.** The findings share no cause. | 1 | `test_each_response_says_when_it_fits` |
| Fix each one on its own. | 1 | `test_each_response_says_when_it_fits` |
| **One rework.** The design is right, but the findings share a cause in the code, such as a check that gets ano | 1 | `test_each_response_says_when_it_fits` |
| Rework that code once, so it covers every case of the kind and not only the ones reported. | 2 | `test_each_response_says_when_it_fits` |
| **A redesign or a question.** Each fix reveals a new problem in a different place, or the code can't see what  | 2 | `test_each_response_says_when_it_fits` |
| Change the design, or ask the maintainer. | 1 | `test_each_response_says_when_it_fits` |
| One set can need more than one of these. | 1 | `test_the_agent_says_what_showed_the_response` |
| Different rule names don't show that findings are separate. | 1 | `test_a_rule_name_neither_separates_findings_nor_repeats_an_id` |
| If you can't tell, say so, fix them one at a time, and look again when the next set arrives. | 1 | `test_the_reading_says_when_it_doesnt_apply_and_where_the_reason_goes` |
| Steps 1 and 4 still decide when to count, reassess, and ask, and what they say comes first. | 1 | `test_the_existing_steps_come_before_the_reading` |
| A rework or a redesign keeps the existing tests passing and adds a test for each finding it settles. | 2 | `test_a_rework_or_a_redesign_has_limits` |
| Ask the maintainer before one that changes scope, architecture, authorization, or accepted risk. | 1 | `test_a_rework_or_a_redesign_has_limits` |
| Put your reason in the report and in the body of the fix commit. | 1 | `test_the_reading_says_when_it_doesnt_apply_and_where_the_reason_goes` |
| A sentence or two is enough. | 1 | `test_the_reading_says_when_it_doesnt_apply_and_where_the_reason_goes` |
| Leave out an unfixed security case, as step 6 says. | 1 | `test_the_reading_says_when_it_doesnt_apply_and_where_the_reason_goes` |
| Before you fix it or recommend another review, look for the same failure on related paths, such as other calle | 3 | `test_step_one_looks_at_related_paths_before_a_local_fix` |
| If the finding proposes a test case, check that case against the code too. | 1 | `test_step_one_looks_at_related_paths_before_a_local_fix` |
| A correction to code failed after a reassessment, whether or not it caused another defect. | 3 | `test_step_one_opens_the_page_after_a_failed_correction`, `test_the_failed_correction_rule_covers_code_only` |
| Name what the code does, never the finding's ID, since `security/001/s1/2` gives every fix a new name and the  | 1 | `test_a_rule_name_neither_separates_findings_nor_repeats_an_id` |
| If the count says `at least`, it left out merges with no `Corrects` trailer. | 1 | `test_a_count_with_something_left_out_isnt_taken_as_final` |
| Read what a person changed in each one with the command it prints, and add any that corrected this rule before | 2 | `test_a_count_with_something_left_out_isnt_taken_as_final` |
| If you can't read one, say the count is incomplete, and don't use it as the reason to go on with another corre | 1 | `test_a_count_with_something_left_out_isnt_taken_as_final` |
| a `wfctl ask` question, | 1 | `test_the_core_keeps_a_security_case_out_of_a_saved_question` |
| This section covers corrections to code. | 1 | `test_the_failed_correction_rule_covers_code_only` |
| A correction to a plan follows `/plan-review` instead. | 1 | `test_the_failed_correction_rule_covers_code_only` |
| A correction fails when it doesn't settle the finding it was made for, or when it causes another material defe | 2 | `test_a_failed_correction_is_reported_before_the_next_one` |
| After a reassessment of one rule, this section covers later corrections to that rule. | 1 | `test_the_section_says_which_corrections_it_covers` |
| After a reassessment of the delivery, it covers every later correction to code on the branch. | 1 | `test_the_section_says_which_corrections_it_covers` |
| The choice the reassessment made doesn't matter. | 2 | `test_the_failed_correction_section_holds_each_instruction`, `test_the_section_says_which_corrections_it_covers` |
| Tell the maintainer before you make another correction. | 1 | `test_a_failed_correction_is_reported_before_the_next_one` |
| Say what failed, what it means in practice, the cause or that it's unknown, and what you'll do next. | 1 | `test_a_failed_correction_is_reported_before_the_next_one` |
| Stop and ask if any of these is true: | 5 | `test_any_one_of_five_conditions_stops_the_agent` |
| The failure invalidates the underlying approach. | 1 | `test_any_one_of_five_conditions_stops_the_agent` |
| The correction introduced another material defect. | 1 | `test_any_one_of_five_conditions_stops_the_agent` |
| You can't establish why the correction failed. | 1 | `test_any_one_of_five_conditions_stops_the_agent` |
| The proposed alternative changes scope, architecture, authorization, or accepted risk. | 1 | `test_any_one_of_five_conditions_stops_the_agent` |
| Continuing requires a consequential trade-off that belongs to the maintainer. | 1 | `test_any_one_of_five_conditions_stops_the_agent` |
| If none is true, go on only when the next correction is localized and a focused check can show whether it work | 1 | `test_the_agent_goes_on_alone_only_for_a_small_checkable_fix` |
| Say why the approach still fits, which check you'll run, and that no decision is needed. | 3 | `test_a_progress_update_says_why_the_agent_can_go_on` |
| Otherwise, ask. | 1 | `test_the_agent_goes_on_alone_only_for_a_small_checkable_fix` |
| This section adds no extra attempt. | 1 | `test_the_section_adds_no_attempt_and_removes_no_check` |
| The counts for one rule and for the delivery still decide when you reassess and when you ask, and required rev | 2 | `test_the_section_adds_no_attempt_and_removes_no_check` |
| Make routine choices yourself, such as which test to extend. | 1 | `test_the_agent_makes_routine_choices_itself` |
| Follow `.agents/skills/start-session/references/asking-the-user.md` (or `../../start-session/references/asking | 2 | `test_the_section_links_to_the_communication_guide` |
| Under auto-approve, also write the question to a file, in one sentence of at most 200 characters, and run `wfc | 2 | `test_the_section_links_to_the_communication_guide` |
| The rest goes in your message. | 1 | `test_the_section_links_to_the_communication_guide` |
| These are facts to cover, not headings to print: | 11 | `test_a_decision_request_covers_each_fact`, `test_the_section_links_to_the_communication_guide` |
| What was tried, what the last reassessment claimed, and what disproved it. | 2 | `test_the_failed_correction_section_holds_each_instruction`, `test_a_decision_request_covers_each_fact` |
| Whether the failure is an implementation mistake, a wrong assumption, a limit of the approach, or a broader de | 4 | `test_a_decision_request_covers_each_fact` |
| Say what showed it, or that you don't know. | 1 | `test_a_decision_request_covers_each_fact` |
| What harm the open defects could do, and what already prevents it. | 2 | `test_the_failed_correction_section_holds_each_instruction`, `test_a_decision_request_covers_each_fact` |
| What each realistic alternative gains, costs, and leaves at risk, including stopping and continuing as we are. | 3 | `test_the_failed_correction_section_holds_each_instruction`, `test_a_decision_request_covers_each_fact` |
| What can continue without the answer. | 1 | `test_a_decision_request_covers_each_fact` |
| Recommend stopping or a different approach, unless you can name new evidence you didn't produce to support you | 1 | `test_the_failed_correction_section_holds_each_instruction` |
| If the open defects would do harm once the work is used, recommend a different approach or holding the release | 1 | `test_the_failed_correction_section_holds_each_instruction` |
| The maintainer decides whether to accept a defect. | 1 | `test_the_failed_correction_section_holds_each_instruction` |
| An unfixed security finding stays open. | 1 | `test_the_failed_correction_section_holds_each_instruction` |
| Write the original problem, what was tried and how it failed, your recommendation, and the open question under | 4 | `test_the_handoff_keeps_what_a_restart_would_lose` |
| Also write the commit you judged, what can go on and what waits, and what would change your recommendation. | 3 | `test_the_handoff_note_shows_when_it_is_out_of_date` |
| After a restart, check what changed since that commit before you rely on the note. | 1 | `test_the_handoff_note_shows_when_it_is_out_of_date` |
| Leave the details of an unfixed security finding out of that note and out of the `wfctl ask` question, since b | 3 | `test_the_note_and_the_question_leave_out_security_details` |
| While you wait, hold only the failed approach and the work that depends on it. | 1 | `test_waiting_holds_only_the_work_that_depends_on_the_answer` |
| Continue independent work that's already authorized, including a security fix that doesn't depend on the answe | 2 | `test_waiting_holds_only_the_work_that_depends_on_the_answer` |
| If the maintainer decides to continue, their answer covers the correction they agreed to. | 1 | `test_a_decision_to_continue_covers_one_correction` |
| Report its result before you ask for more work, and ask again if it fails. | 2 | `test_a_decision_to_continue_covers_one_correction` |
| If none of them is worth its cost or risk, recommend stopping: | 5 | `test_the_options_let_the_agent_recommend_stopping`, `test_stopping_is_the_sixth_option_and_accepts_nothing` |
| **Stopping.** Make no more corrections, list the open defects, and hold whatever they affect. | 3 | `test_stopping_is_the_sixth_option_and_accepts_nothing` |
| It settles no obligation and accepts no defect. | 1 | `test_stopping_is_the_sixth_option_and_accepts_nothing` |
| If a correction to code fails after a reassessment, read "When a correction fails after a reassessment" in `de | 2 | `test_the_reassessment_page_points_to_the_failed_correction_section`, `test_the_failed_correction_rule_covers_code_only` |
| If a correction to code fails after a reassessment, read "When a correction fails after a reassessment" in `de | 2 | `test_the_reassessment_page_points_to_the_failed_correction_section`, `test_the_failed_correction_rule_covers_code_only` |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| O13, O29, and O30 have no evidence | AC2 to AC5 | Wait on the maintainer. They need paid runs or later deliveries |
| The walkthroughs show what the text says, not what an agent does | C10, C17, C22 | Wait on the same paid runs |
| N6 and N22 match only in part | No sentence checks that an objective reached the agent under test, or compares a handoff's option with the records | #1245 now owns the check for N6. N22 waits on #1181 |
| C41 to C45 had no testing review | They came after the last one | The last code review round reads them |
| C9 and C27 ran on the drafted PR body and title | the PR body | Read both again if the draft changes before the PR opens |
