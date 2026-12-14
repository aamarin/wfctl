# Research: A brief of earlier review rounds for later reviewers

The spec left no `NEEDS CLARIFICATION` marker, so this file records the decisions the plan makes about how the brief is built. Each one names what was checked in the code.

## R-001: The brief is built in a new module, and `start` calls it

Decision: a new module, `wfctl/evidence/_brief.py`, builds the brief's text and its summary from values it's handed. It reads no files and runs no git commands. `_review.start` gathers the earlier runs, the finding records, and which commits are still on the branch, and then calls it.

Rationale: `_review.py` is 2,407 lines and is placed in the evidence context by the import check's baseline. A new module under `wfctl/evidence/` is in the same context, so `_review.py` may import it with no new baseline line (`check_imports.py`, rule 2: the same context is allowed). Because the module is handed plain values, its tests need no git repo and no state dir, and #1159's reader plugs into `start` without changing it.

Alternatives considered:

1. Write the brief code inside `_review.py`. We didn't choose this because the file is already the largest module in the context, and `contexts-are-packages` asks new code to go into the package rather than grow a flat module.
2. Put the builder in a new flat module such as `wfctl/_review_brief.py`. We didn't choose this because a new flat module needs a new placement line in the baseline, which waits for a person to run `wfctl arch approve-imports`.

## R-002: `brief.md` is written before `run.json`, inside the start lock

Decision: inside `_start_lock`, once the new run folder exists, `start` writes `brief.md` with `write_atomic` and then writes `run.json` with its `brief` field.

Rationale: `_run_numbers` counts a folder as a run only when it holds `run.json`. If `start` is interrupted between the two writes, the folder holds only `brief.md`, and every reader already passes over it as an interrupted start. In the other order, a crash would leave a `run.json` whose `brief` field names a file that doesn't exist. Writing both under the same lock is what `696-brief-written-at-start` decides.

Alternatives considered:

1. Write `brief.md` after `run.json`. We didn't choose this because the `brief` field could name a missing file after a crash.

## R-003: Earlier runs are read leniently, except the latest

Decision: a new function in `_review.py`, `earlier_runs(agent_dir, group)`, returns every numbered run folder holding `run.json`, lowest first. It catches the `ReviewError` that `_read_json` raises, and marks that run as unreadable instead.

The latest run is still read by `latest_run`, which raises on a broken `run.json`, and `start` calls it to pick the next number. That refusal is unchanged, as the spec's FR-011 now says.

Rationale: the brief is context that refuses nothing (`review-brief-from-records`), so one broken earlier record shouldn't stop a review of new commits. The latest run is different, because `start` can't pick the next run number without it, and changing that would change how runs are numbered, which FR-009 rules out.

Alternatives considered:

1. Use `_read_json` and let it raise. We didn't choose this because a broken record from run 001 would refuse every later start, which the clarify answer rules out.
2. Read the latest run leniently too. We didn't choose this because `start` takes the next number from it, and that's outside this feature.

## R-004: Until #1159 ships, every earlier run's findings read as unrecorded

Decision: `start` takes the finding reader as a parameter, `findings: FindingReader | None`. With `None`, which is what the CLI passes on this branch, every earlier run's findings read as unrecorded. A reader returns a `RunFindings` for a run with a record, and `None` for a run without one. If it raises, `start` treats the run as unrecorded (FR-011).

Rationale: #1159 hasn't settled its format (E1 in `test-plan.md`), and the brief's run history works without it, as User Story 1 says. Passing the reader in keeps the format in one place, which is the change `696-brief-written-at-start` is built to absorb.

Alternatives considered:

1. Write a reader for the field list in design.md now. We didn't choose this because #1159 hasn't agreed the field list, and a reader for a format nobody writes would read nothing and need rewriting.
2. Hold the whole feature until #1159 ships. We didn't choose this because User Story 1 is independent of it, and the spec gives it priority P1.

## R-005: The commit list depends on whether any findings were recorded

Decision: the brief's `## This run's commits` section appears only when at least one earlier run's findings were recorded. Each commit then reads `corrects F-…` or `no earlier finding`. If some other earlier run's findings are unrecorded, a commit with no match reads `no recorded finding` instead. If no earlier run's findings were recorded, the section is replaced by one line saying no commit can be matched to a finding.

Rationale: FR-007 says an unrecorded run never reads as zero findings. "No earlier finding" for a commit claims that no earlier finding names it, which is unknown when a run's findings weren't recorded. Before #1159 ships, that's every run, and listing every commit as `no recorded finding` would add one line per commit and tell the reviewer nothing.

Alternatives considered:

1. Always list every commit as `no earlier finding`. We didn't choose this because it reads as zero findings for a run whose findings are unrecorded, which FR-007 rules out.
2. Always list the commits, with `no recorded finding` when findings are unrecorded. We didn't choose this because before #1159 ships, each later run would list every commit with a label that says nothing.

## R-006: A rewritten commit is one that isn't an ancestor of the head

Decision: a correcting commit counts as rewritten when `git merge-base --is-ancestor <sha> <head>` fails, or when the commit doesn't exist. `_review._is_ancestor` and `is_commit` already run these checks.

Rationale: after a rebase, the old commit may still exist in the object store without being on the branch, so `is_commit` alone isn't enough. This is the same ancestry test `commit_range` uses to decide whether the last reviewed commit is still under the head.

## R-007: The `earlier` line's format

Decision: the line reads `earlier: <runs> · <completion> · <findings> · brief.md`, and leaves out a part that has nothing to say:

1. `<runs>` is `run 001` for one run, `runs 001-005` for consecutive numbers, and a comma list such as `runs 001, 003` when a folder with no `run.json` left a gap.
2. `<completion>` is left out when every earlier run completed. Otherwise it's `none completed`, or `not completed: 002, 004`. An unreadable run reads `run 003 unreadable`, and counts as neither completed nor not.
3. `<findings>` is `N findings (a applied, b rejected, …)` over the recorded runs, listing only the dispositions that occur in the order `resolving-engineering-findings` gives them. When some runs are unrecorded, it adds `findings unrecorded for run 002`, or `findings unrecorded` when every run is.

Rationale: this matches design.md's Level 1 examples. Leaving out a part with nothing to say keeps the common case to one short line.

## R-008: Quoted text is kept on one line

Decision: text quoted from a finding record, such as a summary, a reason, or a check, is written on one line inside double quotes. Newlines and carriage returns become spaces, and a double quote inside the text becomes `\"`.

Rationale: FR-013's framing tells reviewers that quoted text is data. A reason holding a newline and a `## ` heading could otherwise start a new section of the brief that looks like wfctl wrote it.

## R-009: The content hash is SHA-256 of the file's bytes

Decision: the `brief` field's `sha256` is the hex SHA-256 of `brief.md`'s UTF-8 bytes, computed from the same bytes `write_atomic` writes.

Rationale: SC-001 asks that every reviewer read byte-identical text, and a later reader checks that by hashing the file. `hashlib` is in the standard library, so this adds no dependency.

## R-010: `wfctl measure` and `review check` are unchanged

Decision: neither reads the new field or the new file on this branch.

Rationale: `_measure/_sources.py` reads named keys from `run.json` and reports named `<id>.md`, and `_review._roster` reads only `<id>.md` files whose id matches `[a-z][0-9]+`. Neither of them globs the run folder, so `brief.md` isn't read as a report (checked with `grep` for `glob("*.md")` and `iterdir` in both). Comparing runs with and without a brief is #1038's job (SC-005).

## R-011: The fan-out skill edit comes last, after #1174

Decision: the dispatch bullet in `fanning-out-code-review` is the last part implemented. If #1174 has merged by then, the bullet goes on top of its version. If not, the bullet is written against `main`'s copy as a single new bullet after the six existing ones, so the conflict with #1174 is one hunk.

Rationale: #1174 also changes that file and hasn't merged (`git log origin/main` on 2026-12-14). The bullet does nothing until the brief exists, which is why User Story 3 is P3.
