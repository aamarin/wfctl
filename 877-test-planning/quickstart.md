# Quickstart: walk the skill through three cases

This walkthrough is how the change is exercised after install, as `AGENTS.md`
asks for a change under `wfctl/agents/`. Each case's plan becomes one of the
skill's examples.

## Setup

```bash
uv run wfctl install-skills
uv run wfctl doctor
```

`doctor` reports no drift once the installed tree matches the working tree.

## Case 1: non-behavioral edit (#735)

1. Run `/test-planning` for #735's change, which edited `README.md` and
   `docs/reference.md` only.
2. Read the plan. The depth is `exemption claim`, `Policy` names the rule in
   `testing-policy.md`'s Exemptions section and lists the checks that still
   run, and `Obligations` reads "None."
3. Change one input path to a file under `wfctl/agents/` and rerun. The plan no
   longer claims the exemption (FR-008).

## Case 2: localized bug (#699, `3d967c6f`)

1. Run `/test-planning` for the shell-quote fix in `wfctl/_session_report.py`.
2. Read the plan. The depth is `light`, with one to three obligations sourced
   from the issue, one regression case marked as failing before the fix, the
   existing tests it reuses as `path::name`, and P1 to P4 and P7 considered
   first.
3. `Assessment` reads as pending.

## Case 3: cross-boundary feature (#877)

1. Run `/test-planning` on this branch.
2. Read the plan. The depth is `full`, every FR traces to an obligation, at
   least one case shows two or more obligations and is listed once, and every
   family has a row.
3. Confirm `Escalations` holds at least one gap no source states, with who
   decides it, and that no obligation states an outcome for it.

## Input mismatch

1. With Case 3's plan written, edit one line of `spec.md`.
2. Recompute: `cat spec.md | git hash-object --stdin` prints an id that differs
   from the plan's `Inputs` row.
3. Run `/speckit.analyze`. It reports exactly one HIGH mismatch finding.
4. Revert the edit and confirm the ids match again.

## Checks

```bash
uv run pytest -q
uv run ruff check wfctl/ tests/
uv run mypy
uv run wfctl doctor
```
