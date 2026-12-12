# Research: The pre-open step runs the import check

## R1. How a check reads the trunk's script

- Decision: `git ls-tree <trunk> -- .github/scripts/check_imports.py`
  through the step's `_Git` session. Empty output means the trunk has no
  script, and the check finds nothing. Any git failure raises, and
  `run_checks` records it as an error. With output, `git show
  <trunk>:<path>` reads the bytes, and a failure there raises too.
- Rationale: `_Git.run` raises on every non-zero exit. `git show` and `git
  cat-file -e` both exit 128 for a missing path and for a broken repository
  (git 2.43, found in the plan review, PR-001), so neither can tell the two
  apart. `ls-tree` exits 0 with no output for a missing path, which is how
  the script's own `_tree` reads a commit. A missing trunk ref never reaches
  this call, since `trunk_refs` raises first and the error carries no check
  name, as it does today.
- Alternatives considered: parsing `git show`'s stderr for "does not exist",
  which ties the check to git's wording. `git cat-file -e`, which the first
  draft of this plan named and which exits 128 in both cases.

## R2. How the script runs

- Decision: write the bytes to `check_imports.py` in a
  `tempfile.TemporaryDirectory`, and run `[sys.executable, "-I", copy, ...]`
  with `cwd=repo_root`, `capture_output=True`, `text=True`, and
  `timeout=60`, the same command `run_approve_imports` builds.
- Rationale: `-I` keeps the branch's tree off `sys.path`, so a module the
  branch adds can't shadow one the script imports. The script reads the tree
  from its working directory (`test_the_tree_comes_from_the_current_directory_not_the_scripts_path`).
- Alternatives considered: running the script from the branch's own path,
  which is the branch's copy and is ruled out by
  `pre-open-runs-trunk-import-check.md`.

## R3. What each outcome produces

| Run | Exit | Result |
| --- | --- | --- |
| rule check | 0 | nothing found |
| rule check | 1 | one `fix` problem, subject `import-rules`, lines: a header line and the script's stdout lines, indented |
| rule check | other, or timeout | raise, so `run_checks` records an error |
| `--approvals --json` | 0, `additions` empty | nothing found |
| `--approvals --json` | 0, `additions` non-empty | run the plain approval mode |
| `--approvals --json` | non-zero, timeout, or unreadable JSON | raise |
| `--approvals` | 0 | nothing found, since a person approved the additions |
| `--approvals` | 1 | one `person` problem, subject `approve-imports` |
| `--approvals` | other, or timeout | raise |

- Rationale: raising reuses `run_checks`' existing path, where any exception
  from a check becomes the result's `error` and the result lists no
  problems. The message names the check, so the user sees which mode failed.

## R4. The shared path constant

- Decision: `IMPORT_CHECK_SCRIPT = ".github/scripts/check_imports.py"` in
  `wfctl/evidence/_import_check.py`, exported lazily from `wfctl.evidence`.
  `_review_notes.run_approve_imports` imports it from the package inside the
  function, and `_CHECK` is deleted.
- Rationale: `contexts-are-packages` routes every import through the package.
  A lazy export costs nothing on the guard's path.
- Alternatives considered: keeping the constant in `_review_notes.py` and
  importing it into the new module, which would make the guard's import of
  `_pre_open.py` load `_review_notes.py` and its `_review` import.

## R5. The lines of the `import-approval` problem

- Decision: the header from the design, then each addition exactly as the
  `--json` pass lists it, with non-printing characters escaped and indented
  two spaces within the problem's lines, then the two lines saying how to
  keep and drop them:

  ```
  approve-imports: this branch adds 1 line the import check reads, and nobody has approved it
    _new.py evidence
  To keep it, the user runs `wfctl arch approve-imports` in their own terminal.
  To drop it, revert it and make the change another way.
  ```

  The command indents every problem line two more spaces when it prints.
  The count and its noun agree: "1 line ... it", "2 lines ... them". No
  `baseline` or `map` label prints, since that label is the script's own
  `_label`, and copying it would tie pre-open to the script's categories.
- Rationale: the additions come from the `--json` pass, so the text doesn't
  depend on the script's wording. The escape is the script's `_shown`,
  copied as a short function, since the branch writes the names an addition
  carries and a control code could redraw the terminal (PR-007). "In their own terminal" is safe in every
  permission mode, and the agent can still run the command when the user
  asks (`prompt-approves-person-commands`).

## R6. Tests that change

- `test_a_proposed_record_under_auto_approve_goes_in_the_pr_body` asserts
  `result["checks"] == ["record-contradiction", "record-unaccepted"]`. It
  becomes the four names.
- `test_one_run_lists_a_contradiction_and_an_unaccepted_record` pins the
  trailer "ask the user to accept or reject each one", which becomes "ask
  the user about each one".
- The fixture's `main` has no script, so every other existing pre-open test
  sees the two new checks find nothing, which is FR-003.
