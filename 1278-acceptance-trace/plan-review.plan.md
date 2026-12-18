# Implementation Plan: Trace agreed criteria into the test plan and flag stale walkthroughs

**Branch**: `1278-acceptance-trace` | **Date**: 2026-12-18 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this spec folder

## Summary

wfctl adds two checks. `acceptance-coverage` numbers the agreed criteria and checks that each has a test plan obligation naming it, and `wfctl scope check` and `wfctl pre-open` both report it. `stale-walkthrough` runs in pre-open and reports each walkthrough whose `ran at` commit is older than a code change on the branch. Both read the test plan through one table reader that also replaces the `Inputs` loop in `_scope.py`. Four skills change their text so plan review and analyze act on the coverage line and `test-planning` writes criterion numbers.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: the standard library only; `typer` and `rich` are already used by `wfctl/cli.py` and nothing new is added
**Storage**: none new. The checks read `agreed-scope.md` and `test-plan.md` in the spec folder and the branch's git history, and pre-open's existing `pre-open.json` records their problems
**Testing**: `uv run pytest -q`, with new `tests/test_coverage.py` and `tests/test_walkthrough.py`, new cases in `tests/test_pre_open.py`, and the reused `tests/test_scope.py` cases; `uv run ruff check wfctl/ tests/`; `uv run mypy`
**Target Platform**: Linux and macOS shells where wfctl runs today
**Project Type**: CLI
**Performance Goals**: each check makes at most three git calls per walkthrough row and none for coverage, so pre-open's run time grows by well under a second on a plan with 20 rows
**Constraints**: `_pre_open.py` keeps its standard-library-only top level, since the worktree guard imports it before every shell command; the new checks load inside their wrapper functions, as `_agreed_scope` does. `wfctl scope check` keeps its exit codes. Minimal-complexity bias.
**Scale/Scope**: one issue's criteria (typically 3 - 10) and one test plan's tables (typically under 50 rows)

## Design records

Resolved from `design.md` as `reading-design-records` says:

- docs/architecture/design/1278-coverage-prints-with-scope-check.md: present, proposed. The plan follows it: coverage in `_coverage.py`, printed by `wfctl scope check`, the stale check in `_walkthrough.py`, and one reader in `_plan_tables.py`.

Accepted level-2 records this plan is written against: `plan-covers-agreed-criteria.md`, `walkthrough-evidence-goes-stale.md`, `agreed-scope-kept-with-specs.md`, `pre-open-is-pipeline-step.md`, `a-rule-is-expressed-as-a-check.md`, and `contexts-are-packages.md`.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` (definition of done, imports and the Context Map, testing conventions) and the accepted testing policy, and Complexity Tracking records the substitution.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, the release note check, `uv run wfctl doctor`, and the walkthroughs C19 - C21 after `uv run wfctl install-skills --agent claude`.
- [x] Complexity is justified: two new check modules and one shared reader. The reader replaces an existing loop, so the change adds one table parser where there would otherwise be three (`1278-coverage-prints-with-scope-check.md`).
- [x] Ownership is stated: wfctl computes coverage and staleness; the agent writes the plan's rows and decides which obligation covers a criterion; the maintainer decides whether a criterion leaves the scope (`plan-covers-agreed-criteria.md`, `walkthrough-evidence-goes-stale.md`).
- [x] Imports follow the Context Map: the three new modules are in `wfctl/evidence`, and `_scope.py` and `_pre_open.py` import them from inside the same package. No new arrow and no baseline line.
- [x] Testing policy: every new behavioral case commits its failing test before the code that makes it pass.
- [x] Release note: `changes/1278.addition.md`, since both checks are new to an existing user.

Re-checked after Phase 1: unchanged.

## Phase 0 and Phase 1 outputs

- `research.md`: the git commands and their exit codes, the criteria reader, and the `check-body` subjects.
- `data-model.md`: the criterion, obligation, coverage result, and walkthrough row.
- `contracts/cli.md`: the exact lines `wfctl scope check` and `wfctl pre-open` print, and the problem kinds and subjects.
- `quickstart.md`: how to see both checks on a scratch plan.

## Implementation outline

1. `wfctl/evidence/_plan_tables.py`: `plan_table(text, heading) -> list[dict[str, str]]` returns the rows of the first table under the `## ` or `### ` heading named `heading`, keyed by the header cells, with backticks stripped from each cell. A row with fewer cells than the header is left out. `_scope._plan_inputs` uses it.
2. `wfctl/evidence/_coverage.py`:
   1. `agreed_criteria(text) -> list[str]` reads the checkbox items under the first `##` heading containing "acceptance criteria", case ignored, up to the next `##` heading.
   2. `coverage(folder) -> Coverage` reads `agreed-scope.md` and `test-plan.md`, compares the plan's `agreed-scope.md` row with the file's blob id (skipped when the plan has an `issue #<n>` row instead), and returns the state and per-criterion results.
   3. `coverage_lines(result) -> list[str]` renders the strings in `contracts/cli.md`.
   4. `coverage_problems(result) -> list[Problem]` gives pre-open's problems with the kinds and subjects in `contracts/cli.md`.
3. `wfctl/evidence/_walkthrough.py`: `stale_walkthroughs(session, branch, head, trunk) -> list[Problem]` reads `Case evidence` rows, takes the commit after `ran at`, and runs the three git calls in `research.md`. The commit list uses `git log --full-history --format='%h %s' <full>..HEAD -- . ':!tests' ':!docs' ':!changes'`, not the plain `git log` that `research.md` gives. Checked in a scratch repository on 2026-12-18: after merging a `main` commit that changed `wfctl/x.py`, the plain form listed only the `main` commit, and `--full-history` listed the merge as well, which the maintainer's rule counts. The diff alone decides whether a row is stale; the list and its count are for the message.
4. `wfctl/evidence/_scope.py`: `scope_lines` callers in `cli.py` append `coverage_lines` after the scope lines. The exit code stays `scope_exit_code(found)`. Coverage prints nothing of its own when no agreed scope is saved.
5. `wfctl/evidence/_pre_open.py`: two wrapper functions that import inside the function body, and two entries in `CHECKS`: `("acceptance-coverage", …)` and `("stale-walkthrough", …)`.
6. Skill text under `wfctl/agents/`:
   1. `skills/test-planning/references/plan-contract.md`: `Source` names `AC<n>` for each criterion an obligation delivers, both checks are described, and the line "wfctl's code doesn't parse the plan" says which tables wfctl reads.
   2. `skills/test-planning/SKILL.md` step 5: write `AC<n>` in `Source`.
   3. `commands/plan-review.md` section 4, the pipeline's additions to the method: run `wfctl scope check` and record a `✗ acceptance-coverage` line as a BLOCKER, and a `⚠` line as a finding the maintainer decides. Not `skills/plan-review/SKILL.md`, which names no pipeline (`plan-review-boundaries.md`).
   4. `commands/speckit.analyze.md`: record a `✗ acceptance-coverage` line as a CRITICAL finding. The wrapper, not `speckit-analyze/SKILL.md`, since that file is spec-kit-derived.
   5. `skills/pre-open/SKILL.md`: what to do for each new problem, including rerunning a stale walkthrough.
7. `changes/1278.addition.md`.

## Open for the maintainer

None. E1 was answered on 2026-12-18: #1147 owns both, and the maintainer had the agent edit #1278's issue text to drop them.

## Project Structure

### Documentation (this feature)

```text
/home/pfms/wfctl-specs/1278-acceptance-trace/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── test-plan.md
├── agreed-scope.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/evidence/
├── _plan_tables.py      # new: one reader for the test plan's tables
├── _coverage.py         # new: acceptance-coverage
├── _walkthrough.py      # new: stale-walkthrough
├── _scope.py            # changed: Inputs reader uses _plan_tables
└── _pre_open.py         # changed: two CHECKS entries
wfctl/cli.py             # changed: scope check prints coverage
wfctl/agents/skills/test-planning/SKILL.md
wfctl/agents/skills/test-planning/references/plan-contract.md
wfctl/agents/commands/plan-review.md
wfctl/agents/skills/pre-open/SKILL.md
wfctl/agents/commands/speckit.analyze.md
tests/test_coverage.py   # new
tests/test_walkthrough.py  # new
tests/test_pre_open.py   # changed
changes/1278.addition.md
```

**Structure Decision**: everything lives in the `evidence` context's package, beside the scope check and pre-open it extends, so no import crosses a context.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution file; gates taken from `AGENTS.md` and the testing policy | The template asks for a constitution's gates | A gate with no source is decorative, and these are the repository's own definition of done |
