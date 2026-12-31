# Testing review: Light verify runs the whole suite when `tests/__init__.py` changes

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 56acdc8ba402aa014f27c76f8a345cd7ade7061e | test plan |
| agreed-scope.md | 03910ec7098376bc8c10e5ae3f43e9016bb8df4a | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/light-verify-between-review-rounds.md | f2306063e3703162636bdb6a71e999dc146e9f67 | accepted record |
| exceptions/spec.md | 812f1a180eb5378e5630966f43277cc6fb2bac0a | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O7 and AC1 - AC7; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · MINOR · open

- About: C1, C2, C4, C5
- Evidence: test-plan.md § Cases separates "modifying `tests/__init__.py`"
  (C1, C4, C5) from "adding `tests/__init__.py`" (C2), and doesn't say which
  of them start from a `main` that holds the file. The `scratch` fixture in
  tests/test_changed_tests.py doesn't create `tests/__init__.py`, and its
  `_change` helper creates a file that's missing. agreed-scope.md AC3 asks for
  "a case for each" of adding, modifying, and deleting.
- Why it matters: with the fixture and helper as they are, C1, C4, and C5
  would add the file, so C1 would repeat C2 and still pass. If the fixture
  gains the file instead, C2 has to remove it on `main` before the branch
  starts, or it modifies the file rather than adding it.
- Response: say in the plan that C1, C3, C4, and C5 start from a `main` that
  holds `tests/__init__.py`, and that C2 starts from one that doesn't.

### TR-002 · MINOR · open

- About: C7
- Evidence: test-plan.md § Cases C7 says to run the script with `--dry-run`
  in a scratch clone, and names no base. The script defaults to `origin/main`,
  which in a clone of this local repository is the local `main`, at 96676003
  and behind the branch. The commits between them change `tests/conftest.py`,
  `pyproject.toml`, and `uv.lock`. In such a clone at 69602266, with only
  `tests/__init__.py` changed, the script from before the fix printed `whole
  suite` with the default base, and `no tests match the change` with `--base
  HEAD~1`.
- Why it matters: the run after the fix would read `whole suite` with or
  without the fix. C7's run of the older script would expose that, since it
  wouldn't print the line the plan expects, so the walkthrough would stall
  rather than pass wrongly.
- Response: name the base in C7, such as `--base HEAD~1`, so the comparison
  holds only the commit to `tests/__init__.py`.

## Disagreements

None.
