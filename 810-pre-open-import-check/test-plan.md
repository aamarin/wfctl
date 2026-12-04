# Test plan: The pre-open step runs the import check on the final branch

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 50630ccccec293a75dae756608099eb9506f1115 |
| spec.md | 754feb5c440ca5a8abbcea63809c5cd1c239094a |
| plan.md | 09c301a3dcc521470a965b73c731f33bbac88c09 |
| research.md | f7c9ff6a787af2f5cde429db88412558af688998 |
| data-model.md | a3aa56f725407765c82dd5323fef8a507823424a |
| quickstart.md | b1ef2a3d8aed2b1844d59738ffbc2569e6128108 |
| contracts/pre-open-output.md | 12629b7e2121274b98d7a8cd4cdee21821fa9b67 |
| issue #810 | e3a59b2d4a87be703cdadfdfb59996795eb002a9 |
| docs/architecture/pre-open-runs-trunk-import-check.md | 792eb1a3fc79d706bae42530062eaac1e9d1f95c |
| docs/architecture/design/810-import-check-existing-flags.md | c2257b2682014c3271565237e7e396707f4c2643 |
| docs/architecture/pre-open-is-pipeline-step.md | 22bedbe218688f2b2ce2f3662746c6b16421d54e |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what `wfctl
pre-open` reports, so it claims no exemption, and each behavior below gets a
failing test before the code that makes it pass.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-004; US1 AS1, AS2; issue #810 Done when | A branch that imports through a module gets one `import-rules` problem of kind `fix` from `wfctl pre-open`, whose lines are what the trunk's script printed, and the command exits 1 under `✗ to fix` | integration | planned | C1 |
| O2 | FR-006; US2 AS1 | A branch that adds a flat module and the baseline line placing it, which nobody approved, gets one `import-approval` problem of kind `person` with subject `approve-imports`, listing each addition and how to keep or drop it | integration | planned | C2 |
| O3 | FR-006; US2 AS4 | With an approval note on HEAD for the same additions, `import-approval` finds nothing | integration | planned | C3 |
| O4 | FR-001, FR-003; US4 AS1 | If the trunk has no copy of the script, the result records `import-rules` and `import-approval` as run, with no problems, and the command prints the existing `✓ pre-open: nothing found` line | integration | planned | C4 |
| O5 | FR-005; US3 AS1, AS2 | If the `--json` pass fails, the result records an error naming `import-approval` and no problem. A missing trunk ref still fails before any check runs | integration | planned | C5 |
| O6 | FR-007; US3 AS2; Clarifications 2026-12-04 | An exit code other than 0 or 1 from either mode, a run past 60 seconds, and unreadable `--json` output each record an error naming the check, not a problem | unit | planned | C6, C15 |
| O7 | FR-002; US1 AS3; US2 AS5 | If the branch edits its own copy of the script to drop a check, pre-open still runs the trunk's copy, so it reports the forbidden import and lists `changed .github/scripts/check_imports.py` as an addition | integration | planned | C7 |
| O8 | US2 AS2 | Under auto-approve, an `import-approval` problem leaves the step done, the command exits 0, and it prints "auto-approve is on, so this goes in the PR body" | integration | planned | C2 |
| O9 | FR-008 | The "needs a person" trailer reads "ask the user about each one" for every person problem, record problems included | integration | planned | C8 |
| O10 | FR-009 | `wfctl arch approve-imports` and the pre-open step read the script through one shared path constant, and the path's literal appears once in `wfctl/` | unit | planned | C9 |
| O11 | FR-011 | Importing the guard's path still loads only the standard library at the top level of `_pre_open.py` and the new module, so the guard stays free of `typer` and `rich` | unit | planned | C10 |
| O12 | design.md Key Assumptions | This repository's own `check_imports.py` exits 0 with nothing to report, 1 for a rule failure, and 1 for unapproved additions, and `--json` exits 0 with the additions | integration | planned | C1, C2, C3 |
| O13 | FR-010 | The `pre-open` skill says what the agent does with an `import-rules` problem and with an `import-approval` problem | walkthrough | planned | C11 |
| O14 | pre-open-is-pipeline-step | A result written before the two checks shipped reads stale in `wfctl status`, naming the checks that didn't run | unit | reused | C12 |
| O15 | US2 AS3 | `wfctl check-body` asks a PR body to name `approve-imports` when the result holds an `import-approval` problem | integration | planned | C13 |
| O17 | data-model.md Pre-open result; research.md R6 | A run records the four check names in `CHECKS` order, record checks first | integration | planned | C16 |
| O18 | contracts/pre-open-output.md | Each import problem's lines match the contract: the rule problem's header line, and the approval problem's count and noun agreeing ("1 line ... it", "2 lines ... them") | unit | planned | C1, C2, C17 |
| O19 | FR-013 | An addition carrying a control character prints it as an escape | unit | planned | C18 |
| O20 | SC-004 | The two checks add under 2 seconds to `wfctl pre-open` on this repository | walkthrough | planned | C19 |
| O21 | spec Edge Cases | A record problem and an import widening print together under `⚠ needs a person` with one trailer | integration | planned | C20 |
| O16 | FR-012 | The branch leaves `check_imports.py`, `.github/workflows/review.yml`, and what `wfctl arch approve-imports` does unchanged | integration | planned | C14 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the trunk holds the real script and domain page, the branch adds a module that imports through another context's module, and `wfctl pre-open` exits 1 with an `import-rules` problem whose lines match the script's output | O1, O12 | yes |
| C2 | new: the trunk holds the real script and an empty baseline, the branch adds an empty `wfctl/_new.py` and the baseline line `_new.py evidence`; attended, the command exits 1 and lists the addition under `⚠ needs a person`; under auto-approve it exits 0, the step reads done, and the output says it goes in the PR body | O2, O8, O12 | yes |
| C3 | new: the same branch as C2 with an approval note on HEAD for its digest, and `wfctl pre-open` prints the `✓` line | O3, O12 | yes |
| C4 | new: a trunk with no `check_imports.py`, and the result's `checks` list both names with no problems | O4 | yes |
| C5 | new: a stub script on the trunk whose `--json` pass prints `✗ boom` and exits 1; the result's `error` starts with `import-approval: ` and holds no problem. The missing-trunk case stays covered by tests/test_pre_open.py::test_a_check_that_cannot_finish_records_its_error | O5 | yes |
| C6 | new: a stub script on the trunk that exits 2 in each mode, and each run records an error naming the check | O6 | yes |
| C7 | new: the branch deletes the rule check from its own copy of the script and adds a forbidden import; pre-open reports both the `import-rules` problem and the `changed .github/scripts/check_imports.py` addition | O7 | yes |
| C8 | tests/test_pre_open.py::test_one_run_lists_a_contradiction_and_an_unaccepted_record, its expected trailer changed to "ask the user about each one" | O9 | yes |
| C9 | new, in tests/test_pre_open.py: `_review_notes` has no `_CHECK`, and the literal `.github/scripts/check_imports.py` appears in exactly one file under `wfctl/` | O10 | yes |
| C10 | new, in tests/test_guard_entry.py: a fresh interpreter imports `wfctl.evidence._pre_open`, and no `wfctl` module loads beyond the package `__init__` files, `_pre_open`, `_import_check`, and `_record_gate`, and neither `typer` nor `rich` loads | O11 | yes |
| C11 | walkthrough: install the skills with `uv run wfctl install-skills`, read the `pre-open` skill, and check it names both checks and the action for each | O13 | |
| C12 | tests/test_pre_open.py::test_stale_a_check_that_shipped_after_the_run | O14 | |
| C13 | new: a result with an `import-approval` problem and a PR body that doesn't name `approve-imports`, and `check-body` reports it | O15 | yes |
| C14 | tests/test_review_notes.py, every approve-imports test, passing unchanged, and `git diff main -- .github/scripts/check_imports.py .github/workflows/review.yml` printing nothing | O16 | |
| C16 | tests/test_pre_open.py::test_a_proposed_record_under_auto_approve_goes_in_the_pr_body, its `checks` assertion changed to the four names | O17 | yes |
| C17 | new, in tests/test_pre_open.py: the approval problem's lines for two additions say "2 lines" and "them" | O18 | yes |
| C18 | new, in tests/test_pre_open.py: a stub `--json` pass lists an addition containing an escape character, and the problem's line shows it as `\x1b` | O19 | yes |
| C19 | walkthrough: quickstart step 5 | O20 | |
| C20 | new: a proposed record and an unapproved widening on one branch, attended; both print under one `⚠ needs a person` with a single `ask the user about each one` | O21 | yes |
| C15 | new: stub scripts on the trunk, one whose `--json` pass prints text that isn't JSON and one that sleeps past a lowered timeout, and each records an error naming `import-approval` | O6 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: pre-open reads exit codes and the `--json` payload, never the script's wording (`810-import-check-existing-flags.md`) |
| P2 silence reads as success | C4, C5, C6: a missing script records both checks as run, and a failed run records an error rather than nothing found |
| P3 presence stands in for the condition | C3: an approval note reads as approved only when the script's plain run accepts it, not because a note exists |
| P4 two components disagree | C1, C2, C3: the tests run the real script, the same copy CI's `review` job runs, so pre-open and CI read one source |
| P5 gate trusts an input the actor can change | C7 |
| P6 fallback inherits other state | no: there is no fallback. A trunk with no script finds nothing, and nothing else is read in its place |
| P7 shipped step can't be invoked | C11 |
| P8 second host behaves like the first | no: the checks run `sys.executable -I` on a file, with no shell between |
| P9 install leaves state behind | no: the change installs nothing. The skill text change is covered by `install-skills` tests that already run |
| P10 hand-edited value crashes | C6, C18, and the existing `_well_typed` tests for a hand-edited `pre-open.json` |
| P11 skill contradicts the code | C11 |

## Escalations

None.

## Assumptions

- The fixture repository from `tests/test_review_gate.py` can carry the real script, the domain page, and the baseline on `main`, the way `imports_repo` in `tests/test_review_notes.py` does.
- The new tests run the real script in a subprocess, so each costs under a second, as the design measured.
- The approval note C3 writes uses the same helper `tests/test_review_notes.py` uses, so the note matches what `approve-imports` writes.

## Completion criteria

Every `planned` case passes, every reused case still passes, C8's changed assertion fails before the trailer changes, and C11's walkthrough is done on an installed tree.

## Assessment

gaps

- PR-002: C2 and C3 build on a branch that adds only a baseline line, which also fails the rule check as a stale placement, so C2's auto-approve exit 0 and C3's `✓` line can't hold; the branch needs a flat `wfctl/_new.py` too.
- PR-003: C5's state (trunk ref present for `git show`, missing for `--base`) isn't reachable without an unnamed seam, and a missing trunk ref fails in `trunk_refs` before any import check runs.
- PR-004: C9 compares `_review_notes._CHECK`, which research R4 deletes, and string identity doesn't prove one shared constant.
- PR-005: C10 runs the guard on `git status`, which never loads `_pre_open.py`, so it can't observe a breach of FR-011.
- PR-008: SC-004 and the spec edge case of a record problem plus an import widening under one trailer have no obligation or case.

Reviewed: plan.md 09c301a3dcc521470a965b73c731f33bbac88c09 on 2026-12-04T21:08Z

## Open clarifications

None.
