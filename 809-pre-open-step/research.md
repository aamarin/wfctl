# Research: Pre-open checks step

## R1. Where the new code lives

- Decision: `wfctl/evidence/_pre_open.py`, inside the existing package.
- Rationale: `.github/scripts/check_imports.py` fails a flat module no baseline
  line places (`unplaced-module`), and a new baseline line waits for a person
  to run `wfctl arch approve-imports`. A module inside a context's package is
  placed by its directory. The record checks, `_verify`, `_evidence`, and
  `_pipeline` are all placed in `evidence` already, so imports among them stay
  inside one context.
- Alternatives considered: a flat `wfctl/_pre_open.py` with a baseline line,
  which works but stops an unattended run for an approval; putting it all in
  `_evidence.py`, which is already over 2,300 lines and is pure inference over
  files, while this module spawns git and writes state, the same split
  `_verify.py`'s docstring gives for living apart from `_pipeline`.

## R2. How the step reads the approval mode

- Decision: `Evidence` gains `auto_approve: bool = False`, which
  `_infer_steps` sets from its own `auto_approve` argument before calling any
  reader. `build_evidence` never reads the mode.
- Rationale: readers take only `Evidence`. Today the mode reaches
  `_infer_steps` as an argument, read once per report by `build_report` and
  `next_cmd`, and their comments rule out a second read. Setting the field
  there keeps that single read. A defaulted field keeps every existing
  `Evidence(...)` call in the tests valid.
- Alternatives considered: special-casing `pre-open` in `_infer_steps`, which
  puts one step's rule in the generic walk.

## R3. Staleness

- Decision: reuse `_verify.code_identity(repo_root)` for HEAD and dirtiness,
  and add a third test: the shipped check names must all appear in the
  result's `checks` list.
- Rationale: one definition of "this tree" for verify and pre-open, so the two
  agree on dirty, untracked files included.
- Alternatives considered: a version number for the check list, rejected in
  clarify because someone has to remember to bump it.

## R4. Exit codes and output

- Decision: per `contracts/pre-open-cli.md`. Exit 1 on a problem to fix, a
  problem that needs a person with auto-approve off, or a check that couldn't
  finish.
- Rationale: matches `wfctl verify`'s "non-zero means not done", so an agent
  host that treats exit 1 as a stop does the right thing in attended mode.

## R5. `check-body` subject matching

- Decision: a plain substring test of each subject against the body.
- Rationale: subjects are record slugs, which are distinctive hyphenated
  strings, and the repo's PR template names no section for them. The
  existing exception finding uses the same kind of test.

## R6. The two record checks and the guard

- Decision: `contradictions()` and `unaccepted()` in `_record_gate.py`, each
  returning `list[Problem]`. `refusal()` runs both and joins the lines. The
  contradiction is still found first in the output.
- Rationale: the guard and the step call the same functions
  (`809-check-returns-every-result.md`), and the guard now names both problems
  in one refusal.

## R7. Declared passes

- Decision: `pre-open` takes no declared passes, the same as `review`
  (`_declared.py:80-86`).
- Rationale: a declared pass is done once its evidence file exists and stays
  done after later commits, which is wrong for a check of the final branch.
  #810 decides whether a repository can add its own check.
