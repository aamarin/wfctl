# Implementation Plan: Shared method for resolving engineering findings

**Branch**: `1167-shared-correction-method` | **Date**: 2026-12-13 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder, with `design.md`, the two level-2 records, and `docs/architecture/design/1167-correction-method-layout.md`.

## Summary

wfctl ships one skill, `resolving-engineering-findings`, that every caller
reads by path when it acts on a finding. The skill states five dispositions,
materiality, M1 to M4, and the fix-commit trailers that make the second
correction to a rule countable across sessions. Its reassessment lives in a
reference file it loads at the trigger. The two review skills copied from
obra/superpowers stop shipping, and `fanning-out-code-review` takes over the
hand-off rules. The change is skill text, one entry in the Claude mirror set,
tests, an evaluation scan, and a snapshot procedure. It adds no command, gate,
or store.

## Technical Context

**Language/Version**: Python 3.11+ for the tests and the one `cli.py` entry; Markdown for the skills
**Primary Dependencies**: none added. Tests use `pytest` and `git` on PATH, as `tests/test_install_skills.py` already does
**Storage**: git commit trailers on the branch; no wfctl storage
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl doctor`, and the walkthroughs in `test-plan.md`
**Target Platform**: every agent layer wfctl installs: base, claude, codex, bob, copilot
**Project Type**: CLI with a bundled skills tree
**Performance Goals**: the core `SKILL.md` stays under about 150 lines, so a coordinator reads it whole per review (layout record, Assumed)
**Constraints**: no gate, step, review group, store, or reviewer-count change (FR-021); no edit to start-session or end-session; no edit to Spec Kit-derived skills; minimal-complexity bias
**Scale/Scope**: 1 new skill with 2 references; 6 caller files; 2 skills and 2 command wrappers retired; 1 mirror-set entry; 1 record amendment; about 6 test files

## Constitution Check

The repo has no `.specify/memory/constitution.md`. The gates below come from
`AGENTS.md`'s definition of done and its conventions, which is the substitution
the template asks for.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, the release note, `uv run wfctl install-skills --agent claude` plus exercising the skill, and `uv run wfctl doctor` are named, and `test-plan.md` lists every case.
- [x] Complexity is justified: one new skill replaces two copied ones, and the trailer convention needs no code. The layout record names the baseline it beat.
- [x] Ownership is stated: `findings-resolved-by-shared-method.md` (the method) and `fix-commit-names-corrected-rule.md` (the rule name) each name which side decides and why the other can't.
- [x] Derived skills are layered, not edited: `speckit-implement` gets its pointer through `commands/speckit.implement.md`.
- [x] A change under `wfctl/agents/` is exercised after `install-skills`, as `AGENTS.md` and `testing-policy.md` require.
- [x] Every change commits a release note: `changes/1167.change.md`, since users see `/requesting-code-review` and `/receiving-code-review` disappear.
- [x] Imports: no new import between contexts. `cli.py` changes one string in the mirror set.

Post-design re-check: unchanged. Phase 1 added a contract file and no code.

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
├── contracts/fix-commit-trailers.md
├── test-plan.md
├── snapshot.md          # adoption entries, written at the snapshot step
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/agents/skills/
├── resolving-engineering-findings/      # new
│   ├── SKILL.md
│   └── references/
│       ├── reassessment.md
│       └── sources.md
├── fanning-out-code-review/SKILL.md     # Steps 2, 4, 5, the "does not own" table, the example table
├── code-review/SKILL.md                 # description and Step 6
├── opening-a-change/SKILL.md            # Step 1 round-cap stop for material findings
├── testing-review/SKILL.md              # "Reconciling post-code findings" points at the core
├── NOTICES.md                           # obra/superpowers line drops two skills
├── requesting-code-review/              # deleted
└── receiving-code-review/               # deleted
wfctl/agents/commands/
├── plan-review.md                       # revise mode, one pointer
├── speckit.implement.md                 # one pointer
├── requesting-code-review.md            # deleted
└── receiving-code-review.md             # deleted
wfctl/cli.py                             # _MIRRORED_SKILLS: receiving-code-review → resolving-engineering-findings
docs/architecture/
├── vendor-upstream-skills.md            # two rows removed, amended Log line; the user accepts
└── scans/1167-evaluation.md             # new: research comparison, replay, method version 1.0
changes/1167.change.md                   # new
tests/
├── test_resolving_findings_skill.py     # new
├── test_review_fanout_skill.py
├── test_skill_cross_references.py
├── test_install_skills.py
└── test_testing_review_skill.py
```

**Structure Decision**: one new skill folder beside the others in
`wfctl/agents/skills/`, laid out as `1167-correction-method-layout.md` decides.

## Design notes for implementation

1. **The core's order** follows what an agent does with one finding: read it
   whole, check it against the code, decide materiality, count the rule, fix
   or dispose, verify the obligations, report. Authority limits come right
   after materiality, since that's where an agent decides whether it may defer.
2. **What carries over from `receiving-code-review`** is R5 in `research.md`,
   rewritten in wfctl's voice with a citation in `references/sources.md`. The
   new skill carries no "Derived from" line, so `test_skill_attribution.py`
   treats it as wfctl's own.
3. **`fanning-out-code-review` Step 5** points at the core for the five
   dispositions and keeps one sentence naming them, so the table format reads
   in place. C20 checks the two lists agree.
4. **The example table's rejected row** changes from row 4's argument to a
   named test and its result, which is #951's third criterion.
5. **The trailer count** in the core is the three commands in
   `contracts/fix-commit-trailers.md`, copied byte for byte, so C4 and C26 run
   what the agent runs. They are plain `git` commands, so
   `speckit.implement.md`'s existing `git log` and `git merge-base` grants cover
   them and no grant is added. A deferral during implement isn't filed there:
   the finding is listed and filed at review, so `wfctl issue create` isn't
   granted either.
9. **`fanning-out-code-review`** also has its description rewritten, since it
   names both retired skills, and Step 4 gains the check of each fix commit's
   `Corrects` name against its finding.
15. **Round-cap steps** in `fanning-out-code-review` Step 1 and
    `opening-a-change` Step 1 add the material-finding stop (FR-029). They add
    a stop beside the existing ones, so `agent-signs-off-at-round-cap` isn't
    amended.
10. **`code-review` Step 6** loses the "defer a WARNING with written
    justification" rule, replaced by the core's materiality rule.
11. **`reviewing-security`** gets no edit. It's a rubric reviewers read, and the
    accepted method record keeps disposition rules away from reviewers.
12. **The reassessment reference** says a redesign that moves a boundary,
    changes an accepted record, or changes a threat model goes through
    `design-levels` and the records route before any fix commit.
13. **Revise mode's pointer** covers checking before editing. A BLOCKER the
    check doesn't bear out is reported to the user; #1039 owns the rest.
14. **The core** defines `accepted` as agreed and fixed for a different reason,
    never a risk taken, and keeps the practices in `research.md` R5.
16. **The cap refusal line** in `wfctl/cli.py`
    (`_cap_line_under_auto_approve`) gains the material-finding stop, and both
    round-cap step lists file the nonmaterial findings the agent didn't fix.
    This is the second `cli.py` edit, beside the mirror set, with its case in
    `tests/test_review_agent_sign_off.py`.
17. **The count's third command** ends `^<base>`, and `speckit.implement.md`
    grants `Bash(wfctl state-dir*)` for the escalation write. That grant
    replaces the "no grant is added" in note 5.
6. **`vendor-upstream-skills.md`** gets an `amended` Log line. It was accepted
   on the trunk, so `wfctl arch agent-accept` refuses it, and the user accepts
   it with `wfctl arch accept vendor-upstream-skills` before the PR opens.
7. **The follow-up issue** for a check on a third `Corrects` with no
   reassessment is filed with `wfctl issue create` once the core lands, and
   the PR body names it.
8. **Order of work**: tests first for every `yes` case, then the new skill,
   then callers, then retirement and the mirror swap, then the record and
   notices, then the release note. The snapshot is cut after `uv run pytest`
   passes on the commit, and the evaluation scan after the replays.

## Complexity Tracking

No violations.
