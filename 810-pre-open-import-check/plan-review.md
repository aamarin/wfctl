# Plan Review Report

Review state: completed
Review type: full

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 09c301a3dcc521470a965b73c731f33bbac88c09 | technical strategy |
| spec.md | aad0d25c9973406e91afc3477f5a0ea478eb18e2 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| research.md | 533a969661b82ddc6ecdfce4882fba1da56eb308 | planning evidence |
| data-model.md | a3aa56f725407765c82dd5323fef8a507823424a | planning evidence |
| quickstart.md | ef94f536eee6f808971950834868964e711cd5c4 | planning evidence |
| contracts/pre-open-output.md | 30a4ce6007cb789bdf5cc22bc997c2b690b2fea7 | output contract |
| design.md | 50630ccccec293a75dae756608099eb9506f1115 | design-record index |
| test-plan.md | ffc5a49bfc964f1dad02695cfe6c826e895d7b40 | test plan |
| docs/architecture/design/810-import-check-existing-flags.md | c2257b2682014c3271565237e7e396707f4c2643 | design record (level 3) |
| docs/architecture/pre-open-runs-trunk-import-check.md | 792eb1a3fc79d706bae42530062eaac1e9d1f95c | design record (level 2) |
| docs/architecture/pre-open-is-pipeline-step.md | 22bedbe218688f2b2ce2f3662746c6b16421d54e | design record (level 2) |

## Review scope

- Full review: no earlier report at the report path
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (with the verification lens run
  over test-plan.md against the spec)
- Conditional lenses: security and reliability applied. The change executes a
  script read from a git ref, draws the line between the branch's copy (which
  the agent can edit) and the trunk's copy, and prints branch-authored text to
  the person's terminal
- Existing code inspected: `wfctl/evidence/_pre_open.py` (`_Git`,
  `run_checks`, `CHECKS`), `wfctl/evidence/__init__.py`,
  `wfctl/_review_notes.py` (`_CHECK`, `run_approve_imports`),
  `wfctl/_record_gate.py` (`GitSession`, lazy `Problem` import),
  `wfctl/cli.py` (`pre_open_cmd`, `_pre_open_report`, `_pre_open_findings`),
  `wfctl/_review.py` (`trunk_refs`, `NoTrunk`), `wfctl/_review_gate.py`
  (`TIMEOUT`), `wfctl/_verify.py` (`code_identity`), `wfctl/_contract.py`
  (`_pre_opened`), `.github/scripts/check_imports.py` (`main`,
  `approval_check`, `_tree`, `additions`, `stale`, `violations`, `_shown`),
  `.github/scripts/check_imports.baseline`, `tests/test_pre_open.py`,
  `tests/test_review_notes.py` (`imports_repo`), `tests/test_review_gate.py`
  (`repos`), `tests/test_guard_entry.py`, `tests/conftest.py`
- Experiments run: `git cat-file -e` on a missing path and on a missing ref
  (git 2.43.0); the trunk's script, copied to a temporary file, run with
  `python -I` in all three modes on a scratch fixture whose trunk holds the real
  script, domain page, and an empty baseline, and whose branch adds one
  placement line; the worktree guard run on `git status` with `sys.modules`
  inspected afterwards
- Reviewers: the four lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 3
MINOR: 5

No BLOCKER findings identified in this review. The three MAJOR findings share a
theme: the plan's verification route for the approval check and its error path
rests on fixtures and git behavior that don't hold as written. R1's
`cat-file -e` claim is false (PR-001), a branch that adds only a baseline line
also fails the rule check (PR-002), and a missing trunk ref fails before any
import check runs (PR-003). The architecture holds: the shared constant
respects the Context Map, the new module can stay standard-library-only at its
top level, and the trunk's script runs on a fixture tree.

## Findings

### PR-001: `git cat-file -e` can't tell a missing script from a git failure

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `research.md §R1`: "`cat-file -e` exits 1 with no output for a missing
    path", and "If it fails, the trunk has no script and the check finds
    nothing"
  - Run here on git 2.43.0: `git cat-file -e HEAD:no/such/file` prints
    `fatal: path 'no/such/file' does not exist in 'HEAD'` and exits 128;
    `git cat-file -e refs/heads/nosuchref:x` prints `fatal: invalid object
    name` and exits 128
  - `wfctl/evidence/_pre_open.py §_Git.run`: every non-zero exit raises the
    same `RuntimeError`
  - `.github/scripts/check_imports.py §_tree`: the script itself uses `git
    ls-tree` because it "prints nothing for a missing path and fails only when
    the read does, so a missing file and a failed read can't be confused"
  - `test-plan.md §Failure families`, P2: claims a failed run records an error
    rather than nothing found
- Finding: R1's premise is wrong. A missing path and a failed read both exit
  128 with stderr, so through `_Git` they are the same exception. Taken
  literally, R1 reads every `cat-file -e` failure as "no script on the trunk",
  which is FR-003's nothing-found. R1 rejects parsing stderr, and lists `git
  ls-tree` as an alternative that "works equally well", when it is the one
  form that separates the two outcomes.
- Why it matters: FR-007 and SC-003 require a failure to run to be an error,
  and the failure family P2 says the plan prevents silence reading as success.
  As written, a git failure on that one call reads as a clean pass. An
  implementer has to choose between catching everything, parsing git's
  wording, or switching mechanism, and the three ship different behavior.
- Suggested response: Correct R1 to the observed exit codes, and settle the
  probe on `git ls-tree <trunk> -- .github/scripts/check_imports.py` (empty
  output means no script, a non-zero exit raises), the way `_tree` does.
- Corroborated by: adversarial implementation and verification; security and
  reliability (silence-as-success)

### PR-002: A branch that adds only a baseline line also fails the rule check

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C2: "the trunk holds the real script and an empty
    baseline, the branch adds a baseline line; ... under auto-approve it exits
    0, the step reads done"; C3 builds on the same branch and expects the `✓`
    line
  - `spec.md §User Story 2`, Independent Test: "On a branch that adds a
    baseline line, run `wfctl pre-open` with auto-approve off and on, and
    check the exit code"; AS2 expects exit 0
  - `quickstart.md` steps 2 and 3: add `_new.py evidence` to the baseline,
    commit, and under auto-approve expect exit 0 and `pre-open` done
  - `.github/scripts/check_imports.py §stale`: a placement whose
    `wfctl/<module>` isn't a flat file is a `stale-placement` failure
  - Run here on a scratch fixture shaped like `imports_repo`: the trunk passes
    the rule check, and the branch that adds only `_new.py evidence` gets `✗
    _new.py evidence is on the baseline, and wfctl/_new.py is no longer a flat
    module` and exit 1
- Finding: The scenario every approval case is built on also produces an
  `import-rules` problem of kind `fix`. `_pre_open_report` exits 1 on any fix
  problem, and `assess()` returns `in_progress` with `1 to fix`, so C2's
  auto-approve half, C3's `✓` line, US2 AS2's exit 0, and quickstart step 3
  can't hold with correct code. The `imports_repo` fixture the test plan cites
  never runs the rule check, which is why it gets away with the bare line.
- Why it matters: The red-green loop for O2, O3, and O8 would fail for a
  reason outside the code under test. An implementer could "fix" it by
  suppressing the stale-placement failure, which breaks FR-004.
- Suggested response: Have C2, C3, the US2 independent test, and quickstart
  step 2 add a flat module `wfctl/_new.py` beside its placement line, so the
  rule check passes and the widening is the only finding. Name that in the
  test plan's Assumptions.
- Corroborated by: adversarial implementation and verification; requirements
  and traceability

### PR-003: A missing trunk ref fails before either import check runs

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §User Story 3`: "When the import check can't run, such as when
    the trunk ref is missing, the step records an error"; AS1 requires "an
    error naming the import check"; FR-007
  - `design.md §Level 1`: "The trunk ref is missing ... `✗ the pre-open checks
    couldn't finish: import-approval: <...>`"
  - `contracts/pre-open-output.md §The import check can't run`: "The prefix
    names the check"
  - `wfctl/evidence/_pre_open.py §run_checks`: `trunk_refs(...)[0]` runs
    before any entry in `CHECKS`, and raises `NoTrunk` ("can't find the trunk
    branch ...") with no check name
  - `research.md §R1` concedes this: "run_checks would see the trunk lookup
    fail first"
  - `test-plan.md §Cases` C5: "the trunk ref that `trunk_refs` returns holds
    the script, and the approval run's `--json` pass fails because `--base`
    names a ref that doesn't exist"
- Finding: The trigger the spec and design name for this story never reaches
  the import check. The check receives `--base` from the same `trunk` value it
  read the script through, so C5's state (ref exists for `git show`, missing
  for `--base`) is reachable only through a seam the plan doesn't name. The
  failures that do reach the `--json` pass, such as no merge base or a HEAD
  without `docs/architecture/domain/wfctl.md` (`_side` raises), aren't named
  anywhere.
- Why it matters: US3 AS1 and FR-007's "naming the check" can't be observed
  through the trigger the spec gives, and C5 can't be written without
  inventing a monkeypatch. Two implementers would build different tests, and
  one may assert an error text the code can't produce.
- Suggested response: Restate the US3 trigger and design Level 1's state as a
  failure the `--json` pass reaches, such as unrelated histories (no merge
  base) or a branch that deletes the domain page, and build C5 on that.
  Record that a missing trunk ref is `run_checks`' existing error, unprefixed.
- Corroborated by: requirements and traceability; adversarial implementation
  and verification

### PR-004: C9 compares a constant the plan deletes, by an identity a duplicate passes

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C9: "`_review_notes._CHECK` and the pre-open
    module's path are the same object"
  - `research.md §R4`: "`_CHECK` is deleted"
  - `plan.md §Project Structure`: `_review_notes.py # _CHECK replaced by
    IMPORT_CHECK_SCRIPT`, and the tests line names no home for C9 or C17
- Finding: C9 reads an attribute R4 removes. Even with it kept, `is` on two
  equal string constants doesn't prove they share one definition.
- Why it matters: O10 (FR-009) has no case that can fail on a second literal.
- Suggested response: Assert that the literal `.github/scripts/check_imports.py`
  appears once under `wfctl/`, or that `run_approve_imports` reads the name
  from `wfctl.evidence` (patch it and watch the `git show` argument). Say
  which test file C9 and C17 live in.
- Corroborated by: adversarial implementation and verification

### PR-005: C10 never loads the module FR-011 constrains

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations` O11 → C10,
    `tests/test_guard_entry.py::test_the_guard_path_never_imports_typer_or_rich`,
    which runs the guard on `git status`
  - Run here: after `worktree_guard` on `git status`, neither
    `wfctl.evidence._pre_open` nor `wfctl._record_gate` is in `sys.modules`
  - `wfctl/_review_gate.py` line 2303: `_record_gate` loads only when the
    guard judges `gh pr create` or `gh pr merge`, and its functions import
    `Problem` from `wfctl.evidence`, which loads `_pre_open`
  - `plan.md §Technical Context`: "the worktree guard imports `_pre_open.py`
    before every shell command"
- Finding: The reused case can't fail if `_import_check.py` imports `typer`,
  `rich`, or `_review` at its top level. The plan's premise about when the
  guard loads `_pre_open.py` is also broader than the code.
- Why it matters: FR-011 would ship with no case able to observe a breach.
- Suggested response: Add a case that imports `wfctl.evidence._pre_open` in a
  fresh interpreter and asserts `typer`, `rich`, and `wfctl._review` are absent
  from `sys.modules`.
- Corroborated by: architecture and boundaries

### PR-006: The approval problem's lines are described three different ways

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md §R5`: "each addition indented four spaces", while its own
    example indents two
  - `data-model.md §Problem`: "each addition indented two spaces"
  - `contracts/pre-open-output.md` and `design.md §Level 1`: `baseline
    wfctl/_new.py evidence`
  - `.github/scripts/check_imports.py §Baseline.lines`: a placement addition
    is `_new.py evidence`, with no `wfctl/`; the scratch run printed
    `{"additions": ["_new.py evidence"], ...}`
  - The contract's `baseline` label column has no source in the plan: the
    `--json` payload carries no label, and the script's `_label` maps prefixes
    to `map`, `trusted`, and `baseline`
- Finding: The indent, the addition text, and whether a label is shown (and
  how it is derived) disagree or go unstated across the artifacts.
- Why it matters: C2 and C17 assert exact lines, so the implementer has to
  pick one form, and a re-derived label couples pre-open to the addition
  prefixes R5 says it avoids depending on.
- Suggested response: Fix one form in `data-model.md` and the contract, using
  the addition text the script emits, and say whether the label is shown and
  where its mapping comes from.
- Corroborated by: deterministic checks (cross-artifact agreement)

### PR-007: Additions from `--json` print without escaping non-printing characters

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md §R5`: the problem's lines are built from the `--json`
    additions
  - `.github/scripts/check_imports.py §_shown`: "a branch writes the names in
    an addition and a control code there could redraw the lines around it";
    `additions` builds `arrow`, `shared`, and `package` lines from the
    domain-page names the branch writes
  - `wfctl/_review_notes.py §run_approve_imports`: prints each addition
    through `_shown`
  - `wfctl/cli.py §pre_open_cmd`: prints with `markup=False`, which stops rich
    markup but not an ESC sequence
- Finding: The script's own text output and `approve-imports` both escape
  branch-authored names. The plan moves the rendering into pre-open and drops
  that step. The lines are also stored in `pre-open.json` and copied into the
  PR body.
- Why it matters: The output that tells the person what they are being asked
  to approve can be redrawn by the branch it describes. The decisive display
  stays `approve-imports`, which escapes, so the exposure is bounded.
- Suggested response: Escape each addition the same way `_shown` does before
  it goes into the problem's lines, and add one case with a control character
  in a context name.
- Corroborated by: security and reliability

### PR-008: SC-004 and one spec edge case trace to no obligation

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §SC-004`: "`wfctl pre-open` takes under 2 seconds longer on this
    repository"
  - `spec.md §Edge Cases`: "If the branch has both a record problem and an
    import widening, both print under `⚠ needs a person`, and one trailer
    covers both"
  - `test-plan.md §Obligations`: no row cites SC-004, and C8 covers record
    problems only
- Finding: A measurable success criterion and a stated output shape have no
  obligation, case, or inspection target.
- Why it matters: Both are outcomes the spec states, and the test plan is the
  place that says how each is observed or why it isn't.
- Suggested response: Add an obligation for SC-004 (a timed run, or an
  explicit disposition naming the 0.63s measurement as the evidence) and a
  case that combines a proposed record with an import widening.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Summary, §Structure Decision; data-model.md §Pre-open result | covered |
| FR-002 | plan.md §Summary; research.md §R2 | covered; `python -I` from a temp file runs on a fixture tree (verified) |
| FR-003 | research.md §R1 | PR-001 |
| FR-004 | research.md §R3; data-model.md §Problem | covered; PR-002 for its interaction with C2 |
| FR-005 | research.md §R3 | covered; PR-003 for the trigger |
| FR-006 | research.md §R3, §R5 | covered; PR-006 for the lines |
| FR-007 | research.md §R2, §R3 | PR-001, PR-003 |
| FR-008 | plan.md §Summary; contracts/pre-open-output.md | covered |
| FR-009 | research.md §R4 | covered; PR-004 for its test |
| FR-010 | plan.md §Project Structure (`pre-open/SKILL.md`) | covered |
| FR-011 | plan.md §Technical Context, §Structure Decision | covered; PR-005 for its test |
| FR-012 | plan.md §Technical Context, Constraints | covered |
| SC-001 | test-plan.md C1 | covered |
| SC-002 | test-plan.md C2, C3 | PR-002 |
| SC-003 | test-plan.md C5, C6, C15 | PR-001, PR-003 |
| SC-004 | plan.md §Technical Context, Performance Goals | PR-008 |

## Assumptions challenged

- R1: `cat-file -e` exits 1 silently on a missing path. Tested and false (PR-001).
- The fixture branch that adds one baseline line passes the rule check. Tested
  and false (PR-002).
- The shared constant respects the Context Map. Verified: `_review_notes.py` is
  placed in `evidence` by `check_imports.baseline`, so its import of
  `wfctl.evidence` matches rule 2 of `violations` (same package), and a lazy
  export keeps the guard path light.
- The new module can stay standard-library-only at its top level. Verified as
  feasible: `_record_gate` already imports `Problem` lazily inside functions,
  and `GitSession` exposes `root` for the script's working directory, so the
  check needs nothing heavier at load time. The plan should keep `Problem`
  imported inside the functions, since `_pre_open.py` imports the new module
  before its own `CHECKS` exist.
- Only the two tests in R6 change. Verified: `tests/conftest.py` and
  `wfctl/_contract.py` build `checks` from `CHECKS`, `test_record_gate.py`
  pins the guard's own refusal text, which FR-008 doesn't touch, and the
  `repos` fixture in `tests/test_review_gate.py` carries no script.
- `trunk_refs` returns full ref names such as `refs/remotes/origin/main`, and
  the script accepts them for `--base`. Verified with `refs/heads/main` on the
  scratch fixture. Tests that put the script on the fixture's `main` have to
  push it, since the first ref returned is `origin`'s.
- The trunk's copy is as trustworthy as the local trunk ref, which the agent
  can move when there is no `origin`. Explicit in
  `pre-open-runs-trunk-import-check.md §Consequences` as advisory, with the
  `review` job as the enforcement.
- A second-pass exit 1 is read as a widening, though it can also be a git
  failure reading notes. Not stated. The additions are real by then, so the
  cost is one question.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The two-pass approval run separates a git failure from a widening without
  touching the trusted script, and the level-3 record weighs the text-matching
  and new-flag alternatives honestly.
- Running the trunk's copy with `python -I` from a temporary file mirrors
  `run_approve_imports` and CI, so pre-open and the `review` job read one
  source.
- Errors reuse `run_checks`' existing path, so no partial problem list can
  read as everything the checks found.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
