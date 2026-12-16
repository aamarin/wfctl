# Implementation Plan: Accept several records with one approval

**Branch**: `756-arch-accept-yes` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md`, with `design.md`

## Summary

`wfctl arch accept` takes several record names and `--yes` in place of `--agreed`. The function behind it, `_accept_record` in `wfctl/cli.py`, splits into a check and a write. The command checks every name before it writes any, then reports how many it accepted. If a write fails, it lists what's outstanding and prints the command that finishes the run.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: none new. `typer` and `rich`, as today
**Storage**: record files under the arch root, each replaced in one step by `write_atomic`
**Testing**: `pytest` through typer's `CliRunner`, `ruff`, `mypy`
**Target Platform**: wherever wfctl runs
**Project Type**: CLI
**Performance Goals**: none set. Each write reads the records folder once more, which holds 137 small files
**Constraints**: `wfctl arch agent-accept` and the worktree guard don't change. `wfctl/cli.py` reaches the arch package only through its public names (`contexts-are-packages`)
**Scale/Scope**: one command, its check, and the text that describes them

## Constitution Check

The repository has no constitution, so these gates come from its accepted records and testing policy.

- [x] Validation plan exists: `test-plan.md` and `quickstart.md`.
- [x] Complexity is justified: the split adds one function, and `756-accept-checks-before-writing.md` says why a loop isn't enough.
- [x] Ownership is stated: the user decides whether a record is accepted, and wfctl decides whether it passes the checks. Each record's `Log` holds the answer, and nothing reads the count back.
- [x] The approval shows every record it covers (`prompt-approves-person-commands`).
- [x] A failing test comes before its code (`testing-policy`).
- [x] The branch commits a release note (`change-carries-release-note`).

Re-checked after design: all hold.

## Project Structure

### Documentation (this feature)

```text
756-arch-accept-yes/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── test-plan.md
└── scans/
```

### Source Code (repository root)

```text
wfctl/cli.py                      # the accept, check-accept, and agent-accept commands
wfctl/arch/__init__.py            # exports RecordChanged
wfctl/arch/_records.py            # the drawing comparison, RecordChanged, and doctor's line for a changed drawing
wfctl/agents/skills/testing-strategy/SKILL.md
wfctl/agents/skills/testing-strategy/policy-record-template.md
docs/reference.md
changes/756.change.md
tests/test_arch_accept_many.py    # new: several names, failed writes, resuming
tests/test_arch_accept.py, test_arch_accept_dry_run.py, test_arch_accept_drawing.py,
tests/test_arch_drawing_fingerprint.py, test_arch_records.py, test_prompted.py,
tests/test_testing_strategy_skill.py   # moved to --yes
tests/test_arch_agent_accept.py   # loses its citation test, and gains two cases
tests/test_review_gate.py         # adds --yes rows, and keeps every --agreed row
```

**Structure Decision**: single project. The check and the write stay in `wfctl/cli.py`, since most of the check picks the wording for each refusal. The arch package keeps the rules.

The guard doesn't change, so `tests/test_review_gate.py` keeps its `--agreed` rows as they are. The guard still reads that flag when it looks for `--dry-run` (research R7), and those rows test it.

## How the accept runs

1. Refuse if the guard hook or an `ask` rule is missing, as the accept does today (`_refuse_unprotected`). This runs once, before anything is read. A dry run skips it.
2. Remove repeated names, keeping the first of each. With no names, or only blank ones, print the listing and exit 1. A blank name beside another name stays in the list, and step 4 refuses it as a name that matches no record.
3. In the user's own terminal, refuse a run without `--yes` and print the full command. This comes before any record is checked (research R6). A dry run skips it.
4. Check every name in order, even after one fails. Each record that passes is applied to an in-memory copy of the records, so the next check sees the state this run would leave (research R2).
5. If any check failed, say that nothing was accepted and exit 1. A dry run ends here either way, and leaves out that sentence, since it never accepts anything.
6. Refuse if there's no terminal and no host that asks first. This stays after the checks, so a dry run still makes every other refusal the real run makes.
7. Write each record in order. Before each write, read the records again. The write fails if either of these is true:
   1. The record's text or one of its drawings differs from what step 4 checked.
   2. `predecessor_outcome` now refuses, such as when the older record lost its `## Log` section (research R3). If the older record was retired instead, the write goes ahead and leaves it as it is. A record that only needs its drawing signed off skips this, in the check and in the write, as it does today.
8. Print the count. If a write failed, also list the accepted and outstanding records and print the command for the outstanding ones, then exit 1.

If a name matches no record and isn't close to one, the listing of what could be accepted prints once, after every record's problems, however many names are unknown.

`wfctl arch agent-accept` calls the same check and write for its one record, and runs step 1 as it does today. It keeps its own listing and its own message for each failed write, and it skips steps 3, 6, and 8. It also leaves out step 5's `Nothing was accepted.` Its output doesn't change.

### What a failed write prints

The write returns why it failed, and each command chooses the words:

| Why | `wfctl arch accept` prints |
| --- | --- |
| The file couldn't be read or written, or the write refused for a reason not listed here | `✗ wfctl couldn't write record-b.` |
| The record changed after its check | `✗ record-b changed after wfctl checked it, so it wasn't accepted.` |
| The older record can no longer be marked | `✗ record-b cannot be accepted yet.` and the same reason the check gives |

None of them tells the user to run the command again, since step 8 prints the command that works. `accept` and `redraw` raise `RecordChanged`, a kind of `ValueError`, when the record differs from what was checked. That tells a changed record apart from every other refusal, which gets the first line above. One of those is a file saved with bytes that aren't UTF-8, since Python raises that as a `ValueError` too. `agent-accept` still catches `RecordChanged` as a `ValueError` and prints what it prints today.

### A record that changes during the run

The user decided on 2026-12-15 that wfctl accepts only the version of a record it checked. Currently, only `agent-accept` compares the two, and the user's accept saves whatever the file holds by then. With this change, the user's accept compares them too:

1. The check keeps the record's text and drawing fingerprints as it read them from the files, not from the in-memory copy. The write compares both with the files. The comparison ignores the kind of line ending, so an unchanged record saved with Windows line endings is still accepted.
2. The write also passes the text and the fingerprints to `accept` or `redraw`. Both already compare the text in the same read they write from, through `expect`. A new optional argument, `expect_drawings`, does the same for the drawings: they compute the fingerprints once, compare them, and write those same values on the `Log` line. That catches an edit made just before the write. They compare before any other check. Otherwise, a drawing that was removed, broken, or put back to the signed-off version would fail one of those checks first, and the run wouldn't say that the record changed.
3. If anything differs, wfctl doesn't write the record, and the edit stays in the file. The run ends as step 8 describes.
4. The records accepted before it stay accepted. The command that step 8 prints checks the changed record again before accepting it.

`agent-accept` doesn't pass `expect_drawings`, since the user asked for it to stay as it is. It can still sign off a drawing that changes just before its write, which #925 covers. #925 also covers a save that lands between the comparison and the file being replaced. wfctl overwrites that save, but the text it accepts is still the text it checked.

## Order of work

1. Write the failing tests and commit them.
2. Split `_accept_record` into the check and the write, with every existing test still passing.
3. Add several names, `--yes`, the count, the resume command, and the comparison for the user's accept, and remove `--agreed`.
4. Move the remaining tests, `doctor`'s line, `docs/reference.md`, and the `testing-strategy` skill to the new form.
5. Add the release note, install the skills, and run the walkthroughs in `quickstart.md` and `test-plan.md`.

Step 2 changes no behavior, so a reviewer can read the split apart from the new behavior.

## Complexity Tracking

No gate is violated.

## Reassessment

### PR-009

PR-009, PR-021, and PR-022 are the same kind of gap: a planned test leaves out part of what its source promises.

1. **Intended outcome.** Every result the spec, the contract, and the records promise has a test that fails without it. The testing policy and the user's answer on the plan review both ask for this.
2. **Why it keeps happening.** The test plan tracks coverage by ID, and an ID covers too much.
   1. One obligation often holds several promised results. For example, User Story 3's first scenario promises five: the run stops, two files stay unchanged, the count, the two lists, and the exit code.
   2. A case counts as showing the obligation once it names the ID, even if its description mentions only some of those results. Planning has no step that compares the two, and the testing review's reference check only looks at whether each ID exists.
   3. A fix may change only what its finding names, so the same gap stayed in every other row.
   4. The rule that would catch this, "check that a test can fail for each one", is in the skill for resolving findings. The planning skill doesn't mention it.
3. **The earlier fixes and the check.** The fixes for PR-003, PR-004, PR-008, and PR-009 each assumed the gap was in one row. If that were true, comparing the other rows with their sources would find nothing. The comparison found gaps in C1, C5, C7, C8, C10, C12, C13, C18, C29, C33, and C34. For example, no case checked that a record the command doesn't name stays unaccepted, which FR-004 promises.

   The next fix was the `Promised outcomes` table, with one row for each result and the case that checks it. It assumed that splitting the results apart was enough. The third plan review showed that it wasn't, with PR-027 to PR-030 and PR-032. A row still counted as covered once it named a case, and nothing asked whether that case could fail. For example, the table said C15 shows that a dry run doesn't need `--yes`, but C15 ran only where a missing `--yes` is never refused.
4. **Choice: continue, with a stronger table.** Each row now also names the defect its case must detect, which is a code change that would break that result. To fill it in, the author has to check that the defect would show up in the setup the case describes. A result that has to hold on more than one path or setting gets a row for each. The user asked for this on 2026-12-16. We didn't choose to fix only the rows the review named, since that has failed three times. We also didn't change the planning skill here, since it's outside #756.
5. **What changes.** The first comparison added O34, O35, C39, and C40. Naming the defects then found gaps the review hadn't reported:
   1. No case said that its names are out of alphabetical order. wfctl loads records alphabetically, so code that ignored the order the user typed would have passed C1, C5, and C8.
   2. C18 didn't show that a failing record's problems still print with no terminal.
   3. C11 didn't state its closing line.

   The review's own findings added O36, O37, and C41 to C43, and more rows to C5, C15, and C30.

The user allowed one more plan review, limited to these corrections. If it finds another substantive gap of this kind, the next step is to reassess the method with the user, not to fix the rows it names.
