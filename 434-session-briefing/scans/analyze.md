# Analyze scan: 434-session-briefing

## Session 2026-12-14

- Verdict: satisfied
- Scanned: spec.md, plan.md, tasks.md — all three present and read, with test-plan.md, data-model.md, contracts/session-report.md, research.md, and design.md beside them
- Findings: 13 · Critical: 0 · Acted on: 9 · Accepted: 4
- Detail: /home/pfms/wfctl-specs/434-session-briefing/checklists/analysis-report.md

There's no `.specify/memory/constitution.md`, so pass D read the accepted records in force (`wfctl arch context`, 44 of 77 for `session-continuity` and `agent-host`), as `plan.md § Constitution Check` does. With no constitution MUST, pass D's automatic CRITICAL doesn't apply, and each pass D finding takes its severity from step 5's other clauses.

Design records: none. `design.md` records no level-3 decision.

### Coverage

| Pass | Status |
| --- | --- |
| A · Duplication | Clear |
| B · Ambiguity | Outstanding (1 HIGH) |
| C · Underspecification | Outstanding (2 MEDIUM) |
| D · Constitution alignment | Outstanding (1 HIGH; 1 HIGH and 1 MEDIUM resolved) |
| E · Coverage gaps | Resolved (1 MEDIUM, tasks fixed) |
| F · Inconsistency | Resolved (1 HIGH and 5 LOW, artifacts fixed) |
| G · Design-record contradiction | Clear (design.md lists none) |
| Requirement-to-task coverage | 100% |

### Findings

- **B · Ambiguity, HIGH** — "The issue body is empty" (FR-002, Story 4 scenario 3, data-model rule 1) has no definition wfctl can compute. A GitHub issue with a title and no body reads `ok`, and the body is only the text after `--`, which is GitHub's shape.
  → Accepted: choosing the test (status `none`, blank text after `--`, or something else, and what a backend without `--` gives) is a decision none of the three artifacts made.
    Not filed: waiting on the user.
- **C · Underspecification, MEDIUM** — The commit window's range isn't stated per branch kind (T035, research R3). On a trunk branch `merge-base..HEAD` holds only unpushed commits, and with no trunk found it's the last 20. R3 also doesn't say what an earlier `end` with no digest does or which branch filter the walk uses.
  → Accepted: each range and rule is a choice the artifacts left open.
    Not filed: waiting on the user.
- **C · Underspecification, MEDIUM** — The plan doesn't say whether three of today's step 7 and 8 rules stay: the `(no spec dir found)` design-passes answer, the `PR: failed` re-read, and step 7's placeholder sentence that `test_step_7_routes_the_placeholder_to_the_check_not_to_silence` pins, now that a notice covers it.
  → Accepted: no accepted record or artifact decides them, and the SC-001 byte cap pushes toward dropping text.
    Not filed: waiting on the user.
- **D · Constitution alignment, HIGH** — The step 8 rewrite (FR-008, T044) didn't carry what accepted records and pinned tests require: the rule that the agent never runs what the issue names (`session-start-reads-branch-progress`), the `wfctl issue view` read the third call depends on, and the quote's single source. It kept the "don't judge the handoff's age" line the check route replaces, and the plan didn't list the two test files that pin this text.
  → Fixed: FR-008 names the guard, the issue read, the quote source, and the dropped line. `plan.md § Summary` gains a paragraph saying the same, and `§ Project Structure` lists `tests/test_start_session_commands.py` and `tests/test_handoff_records_work_in_flight.py` as T049's gate. T044 carries all of it. Decided against leaving the rules to T049's tests alone: an implementer under the byte cap would meet them as failures rather than as instructions.
- **D · Constitution alignment, MEDIUM** — FR-009 and T043 dropped quoting the In Flight entries word for word, which `session-briefing-covers-notices` item 2 requires.
  → Fixed: FR-009 and T043 quote the entries word for word when that notice is present. Decided against leaving it to the record: the spec is what T039's test is written from.
- **D · Constitution alignment, HIGH** — `session-report-names-start-route § Decision` says the report ends with the `Start` line. The plan, the contract, T022, and T026 print it above the handoff so the handoff stays last.
  → Accepted: the fix is amending an accepted record or reversing the handoff-last order, and both are outside the three artifacts. Graded HIGH, not CRITICAL, because two bindings conflict (the record's wording and the existing handoff-last rule in `_session_report.py`) rather than the tasks reversing the record's intent.
    Not filed: waiting on the user.
- **E · Coverage gaps, MEDIUM** — Three spec edge cases had no task: a `worktree-handoff` document counts as naming something, an empty handoff counts as none, and a stale stop on another branch in a shared state dir is ignored.
  → Fixed: T016, T017, and T028 now carry them. Decided against filing: the spec already states each case.
- **F · Inconsistency, LOW** — FR-008 gave step 8 two agent calls, and the plan gives three (PR-029).
  → Fixed: FR-008 lists the three calls. Decided against keeping "two": the third comes from the accepted `session-start-reads-branch-progress`.
- **F · Inconsistency, HIGH** — Step 8's "follow the `Start` line" didn't say which line when the handoff, printed below wfctl's, holds one of its own.
  → Fixed: FR-008, the new plan paragraph, and T044 say to follow the `Start` line above the `Handoff` heading. Decided against moving `Start` below the handoff: that reverses the handoff-last order the contract already fixes.
- **F · Inconsistency, LOW** — SC-001 said 4,424 characters, and `wc -c` and T041 measure bytes.
  → Fixed: SC-001 says bytes.
- **F · Inconsistency, LOW** — FR-007's "the CLI contract" didn't name the file.
  → Fixed: FR-007 names `contracts/session-report.md`, the file `plan.md § Phase 1` writes. Decided against #432's `contracts/cli.md`, which `design.md` names: the plan already chose the new file.
- **F · Inconsistency, LOW** — Phase 4's goal and checkpoint said every route but `check` prints there, while T019 and T024 already select `check`.
  → Fixed: the goal and checkpoint say `check` is selected in Phase 4 and gets its window in Phase 5.
- **F · Inconsistency, LOW** — T008 tests FR-006's six facts and T012 implements seven kinds, with nothing saying how they map.
  → Fixed: T012 says FR-006's second fact gives `in-flight` or `in-flight-unfilled`.

Test plan: every `Inputs` row matched before remediation, so pass F has no stale-input finding. Every `planned` obligation has a task naming its ID, so pass E has no obligation finding. This run then edited `spec.md` and `plan.md`, so their `Inputs` rows are stale now.

### Filing

- **The empty issue body has no computable test** — B. Not filed: waiting on the user.
  Title: Define how the session report tells an issue body is empty
  Body: The start route sends an issue branch with no first action to `ask` when the issue body is empty (#434 spec FR-002, data-model rule 1). Today the agent makes that call in step 8 of `start-session`, and the route moves it into wfctl without saying how wfctl reads it.

  wfctl has two readings, and they give different routes for the same issue:
  1. The tracker read's status is `none`. A GitHub issue with a title and no body prints its header and reads `ok`, so this reading sends it to `pipeline`, which FR-002 forbids.
  2. The text after the `--` line is blank. This is GitHub's shape, and `_trim_issue` leaves text with no `--` line as it is, so another backend needs its own answer.

  This means T024 can't implement rule 1 as written, and two implementers would pick different routes. State the test in `data-model.md § Start route`, read from the untrimmed issue text, and say what an unknown shape gives.
- **The commit window's range and rules are open** — C (window). Not filed: waiting on the user.
  Title: State the stale handoff's commit window for each branch kind
  Body: The check route lists the commits since the session that left the handoff unchanged started (#1172). Research R3 takes them from `git log --since=<ts>` over `read_commits`' range, which is `merge-base(trunk, HEAD)..HEAD`, or the last 20 commits when no trunk is found.

  On a trunk branch, the merge base is the trunk's head once its commits are pushed, so the range holds only unpushed commits. A continued trunk branch whose work was pushed gets an empty window, and the contract then tells the agent to start on the quoted action because nothing could have done it. That's the stale-work case #1172 exists to stop.

  R3 also leaves two smaller choices open. An earlier `end` with no digest can be read as differing, which starts the window there, or skipped, which reaches further back. And R3 doesn't say whether the walk uses `last_stop_event`'s branch filter, where a line with no `branch` counts as the branch's. Either answer is safe, but C4 can't pin one until it's written down.

  State the range for each branch kind and for the no-trunk case, limit "nothing could have done it" to the ranges where it holds, and name both choices in R3.
- **Three of today's step 7 and 8 rules have no decision** — C (rules). Not filed: waiting on the user.
  Title: Decide which remaining start-session step 7 and 8 rules survive the rewrite
  Body: #434 shrinks steps 7 and 8 of `start-session/SKILL.md` below 4,424 bytes. The analyze step settled the rules an accepted record or a pinned test already requires, and three are left with no decision:
  1. The `(no spec dir found)` rule, which answers step 1 of `design-passes` before the first action. No test pins it.
  2. "`PR: failed` or `PR: timeout` is not the PR's state", which tells the agent to run `wfctl status --session` again. The new `tracker` notice reports the failure, and nothing says whether the re-read stays.
  3. Step 7's placeholder sentence, which `test_step_7_routes_the_placeholder_to_the_check_not_to_silence` pins. The `in-flight-unfilled` notice now covers that case, so the test is either kept or rewritten.

  This means an implementer under the byte cap decides each one, and the plan doesn't record the choice. Say in `plan.md` which stay, move into the report, or go, and which tests change with them.
- **The record and the plan place the Start line differently** — D (placement). Not filed: waiting on the user.
  Title: Amend session-report-names-start-route to put Start above the handoff
  Body: `session-report-names-start-route § Decision` says `wfctl status --session` ends its report with the `Start` line. The #434 plan and `contracts/session-report.md` print `Notices` and `Start` above the handoff instead, since the report keeps the handoff last so nothing below it can be forged (`_session_report.py`).

  The plan's order is the one to keep, and step 8 now names the `Start` line above the `Handoff` heading as the one to follow. The record's sentence still says otherwise, and the plan doesn't note the deviation.

  Amend the record's placement sentence with an `amended` line in its `Log`, and accept it again, before the #434 PR opens.

### Deferred

- **Test plan refresh** — this run edited `spec.md` and `plan.md`, so `test-plan.md`'s rows for both are stale. The fixes for D (In Flight quote), E, and F (`Start` line above the handoff) add expectations no case asserts yet. `/test-planning` owns that refresh, so this step didn't edit `test-plan.md`.
- **research.md R5 and R6** — R5 names the unfilled In Flight kind `placeholder` where `data-model.md` says `in-flight-unfilled`, and R6 still says "two agent calls". Both are outside the three artifacts this step edits, and plan review carries them as PR-024 and PR-029.
