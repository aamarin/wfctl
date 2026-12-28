# Delivery Plan: Measurements stay private by default (1384)

**Feature**: `1384-publish-selected-measurements` | **Date**: 2026-12-28
**Source**: `tasks.md` (43 tasks)

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| One PR for #1384 | T001 to T043 | about 14 files in `wfctl/`, 9 test files, `docs/reference.md`, one skill, one release note | L | `wfctl verify` passes, both review groups have reviewed the last commit, and the maintainer approves |

**Rationale**: Single PR. The first story moves the measurement out of the spec folder, and until the second one lands, `wfctl cleanup` would keep every worktree because it still looks for the measurement in the spec store. The third and fourth stories edit the same files. The size is over the point where the maintainer should hear about it, so the PR's summary and the next message to them say so.

**PR closes**: `Closes #1384`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1384 | T001 to T043 | Keep measurements private by default | L | the PR for this branch |

**Grouping pattern**: Single issue
**Rationale**: No story can merge alone without leaving a removal path broken or an older measurement unread.

Every obligation, O1 to O38, belongs to #1384.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 | the list of file names comes first |
| 1 | Sequential | T004 to T013 | the tests in T004 to T007 are in four separate files |
| 2 | Sequential | T014 to T021 | needs the private folder |
| 3 | Sequential | T022 to T031 | needs the confirmed save |
| 4 | Sequential | T032 to T035 | needs the private folder only |
| 5 | Sequential | T036 to T043 | documentation, walkthroughs, and the final check |

**Single-agent order**: T001 to T043, in order. Most tasks share `wfctl/cli.py` or `wfctl/_spec_store.py`, so parallel agents would edit the same files.
