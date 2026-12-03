# Implementation Plan: testing-strategy outside wfctl

**Branch**: `893-testing-strategy-outside-wfctl` | **Date**: 2026-12-01 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder

## Summary

`/testing-strategy` gets a rule for each of the four cases the #876 quickstart
reached in pfms. Every change is prose in the skill plus one line in its
wrapper, and new tests pin each rule a file can show. wfctl's code doesn't
change.

1. Case 1: when there are no contexts, every run lists the accepted records
   that show an area reason, from a new section 2 item, and section 12 gains
   that closing line.
2. Case 2: section 3 gains a step that checks whether two files answer the
   same question. A conflict goes to the maintainer, or to an open decision.
3. Case 3: section 4 step 5 says who validates. That's a reviewer the
   repository names, or otherwise the maintainer at the PR.
4. Case 4: the skill and the wrapper grant each read-only command bare and
   after `uv run`, as `docs/architecture/design/893-testing-strategy-grants-uv-run.md`
   decides.

## Technical Context

**Language/Version**: Markdown skill files; tests in Python 3.11+
**Primary Dependencies**: none added
**Storage**: N/A
**Testing**: `uv run pytest -q` (new tests in
`tests/test_testing_strategy_skill.py`), `uv run ruff check wfctl/ tests/`,
`uv run mypy`, `uv run wfctl install-skills`, `uv run wfctl doctor`, and a
headless run against a scratch copy of pfms (quickstart.md)
**Target Platform**: any repository that installs wfctl's skills
**Project Type**: CLI with a shipped skills bundle
**Performance Goals**: N/A
**Constraints**: section 7 of the skill stays byte-identical, since #891
removes it. `policy-record-template.md` doesn't change, since #877 and #890
read its shape. Minimal-complexity bias.
**Scale/Scope**: two shipped files, one test file, and one release note

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`, so the gates come from
`AGENTS.md` instead. They're its Definition of done, its rule that a change
under `wfctl/agents/` is exercised after `install-skills`, and its Testing
conventions.

- [x] Validation plan exists: the three DoD commands, `doctor`, the tests
      under Test mapping, and the pfms run in quickstart.md.
- [x] Complexity is justified: the change adds only prose and grant entries.
      The record rejects a `wfctl_command` config key, since two grant forms
      cover the problem.
- [x] Ownership is stated: the skill derives every new value at run time from
      files it already reads. The area reasons come from accepted records, a
      conflict from two cited files, and the validator from `CODEOWNERS` or the
      maintainer's answer. wfctl computes none of them, since its code doesn't
      change.
- [x] A change under `wfctl/agents/` is exercised: quickstart.md runs the
      installed skill against a scratch copy of pfms.
- [x] Tests follow the conventions: sentence names, and a docstring saying
      which failure each test catches.

Post-design re-check: still passing. Phase 1 added no file beyond the two
shipped ones and the test.

## Design records

design.md lists one record, `docs/architecture/design/893-testing-strategy-grants-uv-run.md`,
which is proposed. Its decision is the grant set under Case 4 below. It
rejects `uv run --project *`, so this plan doesn't grant that form.

## Changes by section

All edits are to `wfctl/agents/skills/testing-strategy/SKILL.md` unless named
otherwise. The exact strings are in `contracts/skill-output.md`.

### Frontmatter and the wrapper (case 4)

The `allowed-tools` line in both files becomes:

```
allowed-tools: Read Glob Grep Write Edit Bash(wfctl arch context*) Bash(wfctl arch-root) Bash(wfctl arch check*) Bash(wfctl status --json) Bash(uv run wfctl arch context*) Bash(uv run wfctl arch-root) Bash(uv run wfctl arch check*) Bash(uv run wfctl status --json)
```

Section 1 keeps naming the bare commands. One sentence in the skill's intro
says to run each `wfctl` command as `uv run wfctl` if the repository runs
wfctl that way, so the agent doesn't treat the bare form as required.

Both additions put `uv run` in `SKILL.md`, which
`test_no_shipped_file_names_the_wfctl_repository` currently forbids. #876
added that check (its SC-005) because `uv run` was how only the wfctl
repository ran its tools, so a skill naming it sent other repositories to a
command they didn't have. That reason still holds for `uv run pytest` or
`uv run --project`, and no longer holds for `uv run wfctl`, since any
repository that pins wfctl through uv runs it that way. That's why the check
narrows its `uv run` needle to the pattern `uv run(?! wfctl)` instead of
dropping it. The other three needles stay as they are. This decision was made
under `auto_approve`, and the maintainer approves it at the PR.

The `uv run` grants rest on a trust assumption that the design record doesn't
state yet. In a uv project, `uv run wfctl` syncs and runs the project's own
wfctl, and the skill grants `Write` and `Edit` with no path limit. So in
wfctl's own repository, or any repository that vendors wfctl's source, a run
could edit wfctl's code and then run the edited copy without a prompt. We
accept that, because the four granted commands only read, and the agent can
already run code it writes through the host's other permissions. The grant
removes a prompt and gives the agent nothing it couldn't already do. We didn't
choose `uv run --frozen` or `--no-sync`, because both still run the project's
source. We didn't choose to grant no `uv run` form, because that leaves case 4
unfixed. Implementation adds one paragraph saying this to the design record's
Consequences. This decision was also made under `auto_approve`, and the
maintainer approves it at the PR.

### Section 1 step 3 (case 1)

Step 3 tells the agent to note each accepted record that shows one of the
three area reasons, with its reason, whether or not the repository has
contexts. Section 8 step 2 reads that list.

### Section 3 (case 2)

Step 1 changes from "the repository already answers it" to "the repository
answers it with one answer". A new step 2 follows it.

Some bank questions ask two things at once. Line 11 asks which command runs
the tests, and whether every change has to pass it. So step 2 splits a
question into its parts first, and compares two files part by part:

1. If two files answer different parts, or different questions, they don't
   conflict. Cite both under `## Evidence` and ask nothing about them.
2. If two files give opposite answers to the same part, they conflict. Cite
   both with their lines under `## Evidence`, and treat that part as one the
   repository doesn't answer. Attended, ask the maintainer with the conflict
   prompt. Unattended, write an open decision (section 9).
3. No file outranks another because of its type or how recently it changed.
   An accepted record counts as a file like any other here.

In pfms, `AGENTS.md:294` names `pnpm test:e2e` as the E2E command, and
`.claude/context/testing.md:167` says no E2E suite is used. Both answer
whether the repository has an E2E suite, and they disagree, so they conflict.
`AGENTS.md:363` says nothing gates `e2e/`, which answers whether a change has
to pass the suite, so it conflicts with neither (research.md R2). design.md
cites a different pfms file for this case. Brainstorm wrote that example
before R2 checked the checkout, so the rerun checks R2's lines instead.

Section 9 defines the stricter reading for a rule, and a conflict can be over
a fact. For a fact, the stricter reading is the answer that makes more rules
apply. For example, "the repository has an E2E suite" is stricter than "it has
none", since a policy can require a suite that exists and can't require one
that doesn't. Section 9 gains that sentence.

### Section 4 steps 4 and 5 (case 3)

Step 4 says the validator it names for each exemption is the one step 5
chooses. Step 5 fills in the drawing's validator in this order:

1. A reviewer the repository names. That's a second person in `CODEOWNERS`, or
   a review group the maintainer confirms validates exemption claims. An
   unattended run never counts a review group.
2. Otherwise, the maintainer, at the PR.

The validator is never the agent that classified the change, and never blank.
Attended, the agent confirms the fallback with the maintainer. Unattended, it
writes the fallback under `## Open decisions` with the default in the
contract.

### Sections 2 and 8 (case 1)

Today a first run never reaches section 8 step 2. Section 2 item 6 runs
section 8 only once a repo-wide policy is accepted, and section 8 step 1
stops on a proposed one. FR-002 needs the records closing line on that first
run, so the gate changes in two places:

1. Section 2 gains an item after item 1: "**Report records with no area**, on
   every run. If the domain page has no `Contexts` line and the section 1
   list isn't empty, print the records closing line from section 12." It
   runs whatever the repo-wide policy's status and in both modes, since it
   offers no interview.
2. Section 8 step 2 says that when the list isn't empty, that line has
   already printed and replaces the plain no-contexts line. When the list is
   empty, step 2 prints the plain line as today, under today's conditions.

Section 8 step 1 doesn't change, so an accepted repo-wide policy is still what
opens area interviews. The agent never derives an area name from a record's
name or slug. The rest of step 2, about an area the maintainer names and its
warning, stays.

### Section 9 (cases 2 and 3)

An open-decision item can carry citations after its default, as `since
<file:line> ... and <file:line> ...`. The item keeps its shape, so the
`test_each_*_shapes_its_open_decisions` tests keep passing. Unattended item 1
("Ask nothing") already sends a conflict and the validator question here, so
it doesn't change.

Section 9 also says "State no rule for the question elsewhere in the record."
The drawing has to name a validator, so section 9 gains one exception. The
drawing names the fallback validator while the open decision stands.

### Section 11 (case 1)

If there are no contexts, `## Evidence` names each record from the step 3
list, its reason, and "no area to tie it to".

### Section 12 (case 1)

Section 12 gains the records closing line, and keeps the no-contexts line
unchanged beside it.

### Section 7

Not edited. The spec's Validation Strategy asked for a test, and the plan
moves the check to the quickstart instead. A test reading `main`'s copy fails
in CI's shallow checkout, and fails on #891's branch once section 7 is gone
(research.md R3). `git diff origin/main -- wfctl/agents/skills/testing-strategy/SKILL.md`
shows no hunk inside section 7.

## Test mapping

New or changed tests in `tests/test_testing_strategy_skill.py`:

| Test | Holds |
|---|---|
| `_GRANTS` gains the four `uv run` entries, and the grant test also checks `uv run wfctl arch accept testing-policy` | FR-012, FR-013 |
| `test_no_shipped_file_names_the_wfctl_repository` matches `uv run(?! wfctl)` instead of `uv run`, and its docstring says why `uv run wfctl` is allowed | FR-012, and #876's SC-005 kept for every other `uv run` form |
| the records closing line names `/model-the-domain`, and the plain no-contexts line is unchanged | FR-001, FR-004 |
| section 2 reports records with no area on every run, before the drafting items | FR-002 |
| section 8 tells the agent not to derive an area name from a record | FR-005 |
| section 3 checks that two files answer the same part of a question before calling it a conflict, and ranks no file | FR-006, FR-009 |
| section 4 names the maintainer at the PR when the repository names no reviewer, and never the agent | FR-010 |

The pinned lines sit inside fenced blocks, and `_section` strips fences, so
these tests slice the raw text of a section by its heading instead.

FR-014 is checked by `git diff` in the quickstart, for section 7 and for
`policy-record-template.md`, since no test holds either. FR-003, FR-007,
FR-008, and FR-011 show only in a run, so the quickstart checks them too.

## Project Structure

### Documentation (this feature)

```text
<FEATURE_DIR>/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/skill-output.md
└── tasks.md            # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/agents/skills/testing-strategy/SKILL.md
wfctl/agents/commands/testing-strategy.md
tests/test_testing_strategy_skill.py
changes/893.change.md
```

**Structure Decision**: edits only. No new file ships, so
`test_the_skill_folder_holds_only_its_three_files` passes as it is.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|---|---|---|
| No constitution, so the gates come from `AGENTS.md` | the template asks for the substitution to be recorded | N/A |
