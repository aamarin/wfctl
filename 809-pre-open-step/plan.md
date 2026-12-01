# Implementation Plan: Pre-open checks step

**Branch**: `809-pre-open-step` | **Date**: 2026-11-30 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/809-pre-open-step/spec.md`

## Summary

wfctl gains a `pre-open` step after `review`. The `wfctl pre-open` command
runs the step's list of checks against HEAD, prints every problem grouped by
kind, and writes a pre-open result to the branch's state dir. The step's
evidence reader decides done, stale, or in progress from that result, HEAD,
the tree's state, the shipped check list, and the approval mode. It never
takes the agent's word.

The step ships with the two record checks the guard already runs. They split
out of `_record_gate.refusal` into two functions that return every problem,
and the guard joins their output, so the guard and the step can't disagree.
`check-body` gains a pre-open finding, a `/pre-open` command ships, and
`opening-a-change` copies each problem that needs a person into the PR body.

Records this plan is written against:

- `docs/architecture/pre-open-is-pipeline-step.md` (level 2, proposed): its own
  step, a recorded result, the guard keeps its checks, the mode read at read
  time.
- `docs/architecture/design/809-check-returns-every-result.md` (level 3,
  proposed): each check is a function returning every problem, kept in one
  tuple.

## Technical Context

**Language/Version**: Python 3.11+ (CI runs 3.11 and 3.13)
**Primary Dependencies**: `typer`, `rich`. Nothing new.
**Storage**: one JSON file per branch, `pre-open.json`, in the state dir that
`resolve_agent_dir` returns, beside `verify.json`.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run
mypy`. Tests build real git repos in `tmp_path`, as `tests/test_record_gate.py`
does, and pin `NO_COLOR` where they assert on output.
**Target Platform**: macOS and Linux terminals, run by an agent or the
maintainer.
**Project Type**: CLI plus shipped agent skills and commands.
**Performance Goals**: `wfctl status` adds no subprocess beyond the `git
rev-parse HEAD` and `git status --porcelain` that `verification_block` already
runs, and only once `review` is done. The record checks keep the guard's
existing timeout.
**Constraints**: no new top-level module, since a flat module needs a new
import-baseline line, and only a person can approve one (`wfctl arch
approve-imports`). The new code goes in the `wfctl/evidence/` package, which is
the context the record checks, verify, and the pipeline already belong to.
Minimal-complexity bias.
**Scale/Scope**: one new step, one command, two checks, one finding in
`check-body`, one command file, and edits to two skills and three docs.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`. The gates below come
from `AGENTS.md` and the accepted records, as recorded under Complexity
Tracking.

- [x] Validation plan exists: the three commands in `AGENTS.md`'s Definition of
      done, a test per acceptance scenario written before the code
      (`testing-policy`), `uv run wfctl install-skills --agent claude` and an
      exercise of `/pre-open` with a problem of each kind, `uv run wfctl
      doctor`, and `changes/809.addition.md` (`change-carries-release-note`).
- [x] Complexity is justified: one named tuple and one tuple of functions. No
      class hierarchy and no registry, per
      `809-check-returns-every-result.md`. No dependency.
- [x] Ownership is stated: wfctl runs the checks and records the pre-open
      result; the agent shouldn't report its own result, since it would be
      grading its own work (`wfctl-runs-the-verification`,
      `pre-open-is-pipeline-step.md`). wfctl reads the approval mode when it
      reads the step, so the result doesn't store the mode's answer.
- [x] Imports follow the Context Map (`contexts-are-packages`): the new module
      sits in `wfctl/evidence/`, and it imports only `evidence`-context modules
      and the shared `core`. `cli.py` is wiring. No baseline line and no new
      arrow.
- [x] The guard is not loosened (`security-change-needs-threat-model` does not
      apply): it refuses in the same cases, and its refusal names every
      problem rather than the first.
- [x] A rule the change ships is a check where it can be
      (`a-rule-is-expressed-as-a-check`): "the PR body lists each problem that
      needs a person" is checked by `check-body`; "run the step after review"
      is the pipeline's order.
- [x] Derived skills stay unedited (`vendor-upstream-skills`): the edits go to
      `opening-a-change`, `speckit-orchestrate`, and a new command file, all
      wfctl's own.

## Project Structure

### Documentation (this feature)

```text
specs/809-pre-open-step/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── pre-open-cli.md
├── scans/clarify.md
└── tasks.md             # /speckit.tasks writes it
```

### Source Code (repository root)

```text
wfctl/
├── evidence/
│   ├── __init__.py          # export the pre-open names lazily, as the package already does
│   └── _pre_open.py         # NEW: Problem, the CHECKS tuple, run(), the result's read and write, assess()
├── _record_gate.py          # split refusal() into contradictions() and unaccepted(), both returning list[Problem]; refusal() joins them
├── _evidence.py             # Evidence gains pre-open fields; build_evidence fills them once review is done; new reader pre_open()
├── _pipeline.py             # "pre-open": Step("/pre-open", _AUTOMATIC, _evidence.pre_open) after "review"
├── _declared.py             # "pre-open" takes no declared passes, like "review"
├── cli.py                   # `wfctl pre-open` command; check-body's _pre_open_findings()
└── agents/
    ├── commands/pre-open.md # NEW: runs `wfctl pre-open`, fixes, re-runs, hands back to speckit-orchestrate
    └── skills/
        ├── opening-a-change/SKILL.md     # run /pre-open after the panel; copy problems that need a person into the body
        └── speckit-orchestrate/SKILL.md  # "review is the last step" becomes pre-open

tests/
├── test_pre_open.py         # NEW: the command, the result file, assess(), the stub check
├── test_record_gate.py      # every problem in one refusal; existing single-problem texts kept
├── test_pipeline_commands.py, test_pipeline_sections.py, test_storyctl.py,
│   test_declared.py, test_evidence.py           # step list now ends with pre-open
├── pipeline_payload_snapshot.json               # regenerated
└── the check-body tests                         # the pre-open finding

README.md, AGENTS.md, docs/reference.md          # step list and table gain pre-open
changes/809.addition.md
```

**Structure Decision**: one new module inside the existing `evidence` package.
The two record checks stay in `_record_gate.py`, where the guard already
imports them, and change shape only. Everything else is an edit to a file that
already owns that concern.

### Mechanism notes for tasks

1. **Module-level imports in `_pre_open.py` are standard library only**
   (`json`, `subprocess`, `typing`, `pathlib`). `_verify`, `core`,
   `_record_gate`, and `_review` are imported inside the functions that use
   them. That keeps the guard's import cost flat when `_record_gate` imports
   `Problem`, and it rules out a cycle with `_evidence` (PR-001).
2. `Problem` is a `NamedTuple`: `check: str`, `kind: Literal["fix", "person"]`,
   `subject: str`, `lines: tuple[str, ...]`. `lines` holds this problem's own
   lines, with no group header or trailer (PR-002):
   - A contradiction is one problem per contradicting record. Its `lines` are
     the existing block, without the leading `✗ `: the "touches … but its spec
     folder says …" line, the "The record answers …" line, and the `rm` line.
     Its subject is the record's slug.
   - An unaccepted record is one problem per record. Its `lines` is
     `("<slug> (<status>)",)`, and its subject is the slug.
3. The check names are constants in `_record_gate.py`, `CONTRADICTION =
   "record-contradiction"` and `UNACCEPTED = "record-unaccepted"`, and `CHECKS`
   in `_pre_open.py` refers to them, so each name is written once (PR-002).
4. **The guard's text is built from problems and doesn't change.**
   `refusal()` prints each contradiction as `✗ ` plus its first line, then its
   other lines indented. It prints the unaccepted problems under the existing
   header and trailer, one `  <line>` each. A single problem prints exactly the
   text `tests/test_record_gate.py:70-113` asserts today. Two kinds print both
   blocks, contradiction first. The contradiction function now reports every
   contradicting record, where it used to return the first.
5. **`wfctl pre-open` prints the step's own grouping** from the same problems:
   `✗ to fix` with each fix problem's lines indented, then `⚠ needs a person`
   with each person problem's lines and one closing line, `ask the user to
   accept or reject each one`, followed by the mode line from the contract.
6. A check is `Callable[[session, str, str, str], list[Problem]]`, taking the
   session, the branch, HEAD, and the trunk ref. The trunk ref is
   `_review.trunk_refs(root, TIMEOUT)[0]`, the ref the guard's coverage check
   diffs against, so the step and the guard read the same range (PR-005).
7. The record checks take the `_Session` protocol `_record_gate` already
   declares (`root`, `run`). `_pre_open.py` supplies a small session that runs
   `git -C <root>` with `check=True` and the guard's `TIMEOUT`, so any git
   error raises, as in the guard.
8. **A check that can't finish writes a pre-open result carrying `error`**
   (PR-004). `run()` catches the exception, and `wfctl pre-open` prints `✗ the
   pre-open checks couldn't finish: <reason>`, writes `{sha, dirty, at,
   checks: [], problems: [], error: "<reason>"}`, and exits 1. The step reads
   it as in progress with the error as its reason, the way the review step
   reports an error, so a stale "done" from an earlier run at the same HEAD
   can't stand. This matches both records' wording.
9. **The mode is read once per report and passed in** (PR-003). `Evidence`
   gains `auto_approve: bool = False`. `_infer_steps` already receives
   `auto_approve`, and it sets the field with `replace(ev,
   auto_approve=auto_approve)` before calling any reader, on both the
   `ev`-given and `ev=None` paths. `build_evidence` never reads the mode.
10. `assess(result, sha, dirty, shipped, auto_approve)` is pure and returns a
    plain `(state, reason, display)` tuple. `_evidence.pre_open` wraps it in
    an `Assessment`, so `_pre_open.py` never imports `_evidence` (PR-001). The
    states are tested without git.
11. The reader returns `pending` until `review(ev).state == "done"`, the same
    way `review()` waits for `implement`. `build_evidence` loads the pre-open
    result and calls `code_identity` only after that. `verification_block`
    makes its own `code_identity` call, so `status` runs those two git
    commands twice once review is done. That is accepted for now, and the two
    calls run a moment apart on the same tree (PR-012).
12. A problem to fix leaves `reason` empty, so the step stays automatic and an
    unattended run re-enters `/pre-open` to fix it. A problem that needs a
    person with auto-approve off sets `reason`, which blocks the step.
13. The stall digest gains the pre-open result's `sha` and problem subjects
    when `Evidence` carries one, so a `/pre-open` pass that fixes a problem and
    commits counts as progress (PR-006).
14. A dirty tree reads `stale — checked at <a>, tree has uncommitted changes;
    commit first`, and `/pre-open` says to commit before running the step
    (PR-008).
15. `check-body` calls the same `assess()` with the live HEAD, dirtiness, and
    shipped names. Any in-progress state other than an attended person
    problem prints `pre-open: <display or reason> — run \`wfctl pre-open\``,
    and each person problem whose subject the body lacks prints its own line
    (PR-009).
16. The package exports `Problem`, `CHECKS`, `run_checks`, `load_result`,
    `write_result`, and `assess`, never `record` or `load_record`, which the
    import check reserves for the `arch` context. `cli.py` imports them from
    `wfctl.evidence`, not from `wfctl.evidence._pre_open` (PR-010).
17. No event is appended to the event log. No requirement asks for one, and
    the pre-open result carries the time (PR-011).

Accepted without a change: PR-007. A design exception written after the run
leaves the step done, and the guard still refuses on it at `gh pr create`.
#811 asks the boundary question on the final branch and is where spec-folder
changes become part of the check's input.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution; gates taken from `AGENTS.md` and accepted records | The template asks for a source for every gate | Borrowing another project's constitution would be false, per the template |
