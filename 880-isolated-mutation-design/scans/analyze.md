# Analyze scan for #880

## Session 2026-12-06

- Verdict: satisfied
- Scanned: spec.md, plan.md, tasks.md — all three present and read
- Findings: 26 · Critical: 0 · Acted on: 24 · Accepted: 2
- Detail: /home/pfms/wfctl-specs/880-isolated-mutation-design/checklists/analysis-report.md

### Coverage

| Pass | Status |
| --- | --- |
| A · Duplication | Resolved (1 LOW fixed) |
| B · Ambiguity | Resolved (1 LOW fixed) |
| C · Underspecification | Resolved (3 MEDIUM fixed) |
| D · Constitution alignment | Clear (no constitution; checked against AGENTS.md and the accepted records the plan cites) |
| E · Coverage gaps | Resolved (7 MEDIUM, 2 LOW fixed) |
| F · Inconsistency | Outstanding (1 MEDIUM, 1 LOW accepted; 4 HIGH, 2 MEDIUM, 3 LOW resolved) |
| G · Design-record contradiction | Resolved (1 HIGH, record amended; 2 records read) |
| Requirement-to-task coverage | 100% |

### Findings

- **G, HIGH** — A task kept a leftover copy the level-3 record said the next run always deletes.
  → Fixed: the record's Decision and Consequences now name the copy kept for an unconfirmed process group. Decided against changing the task: the kept copy is research R5's answer to a group wfctl can't safely kill. This edit is outside the three artifacts; see the report's last section.
- **F, HIGH** — FR-010 and US2 scenario 2 required deleting every leftover copy.
  → Fixed: both state R5's exception. Decided against dropping the exception: deleting a copy under a running group breaks that group's run.
- **F, HIGH** — The orphan list lived in lock content a clean run empties.
  → Fixed: research R5, R6, and data-model.md move it to `faults/orphans.json`, written under the flock. Decided against keeping it in the lock: the leftover-content rule would read every clean run as killed. Outside the three artifacts.
- **F, HIGH** — The level-2 record called every missing report `inconclusive`.
  → Fixed: the record splits a missing report by exit code, and FR-005 cites research R3. Decided against citing R3 alone: the record is what the user accepts, so it has to be right. Outside the three artifacts.
- **F, HIGH** — Interruption tests read `fault list` before any task built it, and probe timeouts needed US2.
  → Fixed: tasks.md orders the stories US1, US4, US2, US3 and states why. Decided against a list task inside US1: it would put US4's code ahead of US4's failing tests.
- **C, MEDIUM** — `run_probe`'s lock, reservation, timeout, and signal handling were unstated.
  → Fixed: T033 states them, and C46 with O37 tests a probe stopped by a signal.
- **C, MEDIUM** — The sources of a hard-kill record's fields were unstated.
  → Fixed: research R6 names each field's source, and data-model.md allows the `null` values. Outside the three artifacts.
- **C, MEDIUM** — The `-k us1` selectors matched nothing.
  → Fixed: tasks.md groups each story's cases in a named class and selects with `-k Us1`.
- **E, MEDIUM** — No task tested contract refusal 3. → Fixed: T014 adds it.
- **E, MEDIUM** — The lock refusal's start time wasn't asserted. → Fixed: T027 asserts it.
- **E, MEDIUM** — No worktree snapshot after a signal or a kill. → Fixed: T025 and T026 take one.
- **E, MEDIUM** — The SC-004 batch had 4 faults. → Fixed: T039 runs 5.
- **E, MEDIUM** — C38 never ran through the command. → Fixed: T011 runs it.
- **E, MEDIUM** — Nothing asserted an unreadable report is recorded `inconclusive`. → Fixed: C47 in test-plan.md, T003, and T011.
- **E, MEDIUM** — The closed-terminal and failed-write paths were untested. → Fixed: C45 and O36 in test-plan.md, and T029. Outside the three artifacts.
- **F, MEDIUM** — The contract lacked the no-PID refusal line. → Fixed in contracts/cli.md. Outside the three artifacts.
- **F, MEDIUM** — FR-008 said an interrupted run leaves no outcome. → Fixed: FR-008 says no `killed` or `survived` record.
- **F, MEDIUM** — The test plan's Assessment is stale.
  → Accepted: only the plan review writes that section, and the findings it lists have since been fixed.
    Not filed: nothing is broken; the next plan review rewrites it.
- **F, LOW** — The tasks note omitted C44. → Fixed.
- **F, LOW** — design.md kept `mutmut show`, a 300s limit, and "on main". → Fixed. Outside the three artifacts.
- **F, LOW** — "Interrupted" against the contract's wording. → Fixed in T022 and T026.
- **F, LOW** — A test-plan note cites the wrong test file for the trunk fixture, and two rows sit out of order.
  → Accepted: cosmetic, and T001 names the right file.
    Not filed: too small to track.
- **A, LOW** — FR-004 and FR-007 both stated the baseline-timeout rule. → Fixed: FR-007 refers to FR-004.
- **B, LOW** — FR-007 promised to stop every process; SC-004 named no machine. → Fixed: FR-007 says the process group, and SC-004 records the CPU count and cache state.
- **E, LOW** — No task ran a full `wfctl verify`. → Fixed: T041 names the pipeline's `full-verify` step.
- **E, LOW** — The #879 comment mapped to no requirement. → Fixed: T040 cites the handoff that asks for it.

### Filing

- No issue filed. Seven findings needed edits outside `spec.md`, `plan.md`, and `tasks.md`, all to this branch's own unmerged design artifacts. They were fixed on the branch rather than filed, as the report's last section explains.
