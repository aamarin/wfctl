# Analyze scan: 935-verify-once-per-branch

## Session 2026-12-02

- Verdict: satisfied
- Scanned: spec.md, plan.md, tasks.md, all three present and read
- Findings: 7 · Critical: 0 · Acted on: 7 · Accepted: 0
- Detail: /workspaces/wfctl-specs/935-verify-once-per-branch/checklists/analysis-report.md

### Coverage

| Pass | Status |
| --- | --- |
| A · Duplication | Clear |
| B · Ambiguity | Clear |
| C · Underspecification | Clear |
| D · Constitution alignment | Clear (no constitution file; checked against `AGENTS.md` and the accepted records) |
| E · Coverage gaps | Resolved (2 MEDIUM, 1 LOW, tasks added or widened) |
| F · Inconsistency | Resolved (2 MEDIUM, 2 LOW, artifacts aligned) |
| G · Design-record contradiction | Clear (2 records read) |
| Requirement-to-task coverage | 100% |

### Findings

- **F · Inconsistency, MEDIUM**: Story 5 scenario 2 and T041 left out `wfctl/<path>/_<name>.py`, which the record's rule 3 and plan R11 include. A change to `wfctl/evidence/_timings.py` would have selected no tests.
  → Fixed: the spec scenario and T041 now name all three module forms. Decided against narrowing the record to match the spec, since several modules already live in packages and #768 moves more.
- **E · Coverage gaps, MEDIUM**: SC-001 had no task.
  → Fixed: added T049, which runs `quickstart.md` steps 4 to 7 and checks for exactly one full run. Decided against leaving it to the handoff's checklist, since the tasks are what implement works through.
- **E · Coverage gaps, MEDIUM**: no test covered `wfctl verify --light` with a malformed `verify_light`, which T013 implements.
  → Fixed: T008 now covers the malformed case. Decided against a separate task, since T008 already tests the same three checks for the missing key.
- **F · Inconsistency, MEDIUM**: T001 cited `tests/test_guard_entry.py`'s known failures but didn't run that file, so T046 would read them as new.
  → Fixed: T001 now runs it. Decided against running the full suite in T001, since that adds 17 minutes to establish one file's baseline.
- **E · Coverage gaps, LOW**: no test covered a light run that ends inconclusive.
  → Fixed: T016 now includes one. Decided against relying on the full run's existing inconclusive tests, since the light run prints and records through a new path.
- **F · Inconsistency, LOW**: the User Story Dependencies list said US1 stands alone, while T016 calls the option T013 adds.
  → Fixed: the line now says US1 builds on T013.
- **F · Inconsistency, LOW**: FR-017 left out `fanning-out-code-review`, which the plan and T045 edit.
  → Fixed: FR-017 now names it. Decided against dropping the edit from the plan, since a reviewer that runs `wfctl verify --light` overwrites the record the parent agent relies on.

### Filing

None. Every finding was fixed in the artifacts.

### Deferred

None.
