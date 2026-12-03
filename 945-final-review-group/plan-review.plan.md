# Implementation Plan: A first review group runs once, before the others

**Branch**: `945-final-review-group` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/945-final-review-group/spec.md`

## Summary

A review group in `wfctl.json` can carry `"when": "first"`. The group gets a `first` flag, and only the trunk's copy can set it. The group moves to the front of the run order. The unreviewed-commit check leaves it out once it has reviewed a commit on the branch, or once a person has signed off on one. `wfctl review start` refuses every other group until then. `wfctl check config` reports a second first group, any other `when` value, and `when` on `security` or `code`.

If the first group can't run, a person signs off on it alone with `wfctl review sign-off --group <name>`. That counts as the first group's one review and covers no other group, so security and code still review every commit (R-009). The command refuses any group but the trunk's first. Since `security` and `code` can't be first, it can never skip either one. The `review start` refusal and both review skills tell the agent to ask the user for this sign-off when the first group can't run.

Every caller already asks the same check which commits are unreviewed, so the guard, `wfctl status`, and the `review` job pick up the rule with no change of their own. `wfctl review sign-off` needs one change. After the check, it also adds the commits CI would count as reviewed that no run of a group listed (`_review_notes.unlisted`). For the first group, that would list every fix commit after its review, so sign-off skips that step for a first group the check left out (R-007).

A second first group is a `check config` finding in every copy of `wfctl.json`, the branch's and the working tree's included. That catches a branch that adds a second first group to its own copy before it merges. It doesn't catch two branches that each look valid alone, such as an older branch marking a group first after the trunk gained a different one, since each copy is checked separately and the `review` job checks out the PR head rather than the merge result. That case shows up as a `check config` failure on the trunk after the merge (R-008).

The level-2 decision is `docs/architecture/first-review-group-sign-off.md`, proposed. It supersedes `first-review-group-runs-once.md`, accepted earlier on this branch, and adds the sign-off for the first group alone, from the plan walkthrough.

Design records:

- `docs/architecture/design/945-first-group-rule-in-unreviewed.md`: read, proposed. The rule lives in `unreviewed`, with a `first` flag on `Group` that only the trunk sets, rather than a filter in each caller.

## Technical Context

**Language/Version**: Python 3.11+.
**Primary Dependencies**: None new. `typer` and `rich`, as today.
**Storage**: One new state file, `reviews/first-sign-off.json`, and one new note line, `signed off for <group> by a person`. The existing files and lines keep their format. An older wfctl reading the notes ignores the new line (R-009).
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`. Then `uv run wfctl install-skills --agent claude` and `uv run wfctl doctor`, since the review skill changes. The exercise in `quickstart.md` covers the order the skill follows, which a test can't.
**Target Platform**: Any repository using wfctl.
**Project Type**: CLI with shipped agent skills.
**Performance Goals**: None. The rule adds at most one `merge-base --is-ancestor` call per first group to each check.
**Constraints**: The first flag comes from the trunk only (FR-003). The rule lives in one function (FR-005). No new line in `.github/scripts/check_imports.baseline`, since every change is inside the evidence context or `cli.py`. A repository with no first group sees no change (FR-010). Minimal-complexity bias.
**Scale/Scope**: One field on `Group`, one config key with three checks, one rule in `unreviewed`, one refusal in `review start`, one skip and one `--group` option in `review sign-off`, a third coverage value from both readers, a run-order change, the `fanning-out-code-review` and `opening-a-change` skills, `AGENTS.md`, and a release note.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` and the accepted records, as Complexity Tracking records.

- [x] Validation plan exists: the three repository commands, `install-skills` plus `doctor`, a test for each item in the record's "Must keep catching" and "Must let through" lists, and the exercise in `quickstart.md`.
- [x] Complexity is justified: no new abstraction or dependency. `Group` gains one boolean field with a default, `unreviewed` gains one condition (R-001), and the coverage readers gain one value for the first-group sign-off (R-009).
- [x] Ownership is stated: wfctl decides whether the first group still has to review a branch, from the trunk's `wfctl.json`, the review coverage, and the sign-offs. The user decides whether to skip the first group. The agent shouldn't decide either, since skipping a review is always cheaper for it. The level-2 record's Owns truth section has the argument.
- [x] `change-carries-release-note`: `changes/945.addition.md`.
- [x] `security-change-needs-threat-model`: the change loosens the check that blocks a PR with unreviewed commits. The level-2 record carries the threat model. It's proposed, and the user accepts it, since it has a threat model and supersedes another record.
- [x] `review-commands-from-trunk` and `review-round-cap`: `when` is read from the trunk's copy, like `review.commands` and `review.rounds` (R-002).
- [x] `review-covers-unreviewed-commits` and `review-record-in-git-notes`: the existing coverage and note lines keep their format. The first-group sign-off adds a line to the same notes ref, which wfctl writes and pushes the way it does an ordinary sign-off.
- [x] `prompt-approves-person-commands`: `--group` is an option on `wfctl review sign-off`, so the existing `ask` rule (`Bash(wfctl review sign-off:*)`) and the guard's plain-spelling check cover it. A test confirms the guard lets `--group` through.
- [x] `testing-policy`: each behavior change commits a failing test before the code that makes it pass.

## Project Structure

### Documentation (this feature)

```text
specs/945-final-review-group/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/
│   └── review-config.md # The `when` key, the refusal, and the run order
└── tasks.md             # Phase 2 output (/speckit.tasks)
```

### Source Code (repository root)

```text
wfctl/
├── _review_config.py    # `when` in _GROUP_KEYS, Group.first, the three checks,
│                        # first-in-order in _resolve, first cleared in required();
│                        # module docstring names the new order
├── _review.py           # unreviewed() leaves out a reviewed or signed-off first group;
│                        # coverage_from_state returns the first-group sign-off;
│                        # first_sign_off() writes reviews/first-sign-off.json;
│                        # start() refuses other groups while unreviewed() lists the first
├── _review_notes.py     # coverage_from_notes reads `signed off for <group> by a person`
│                        # for the trunk's first group only
└── cli.py               # _review_groups_or_exit keeps the trunk's flag;
                         # review_sign_off_cmd: --group, accepted only for the
                         # trunk's first group, through the same --head check,
                         # with a note repair when nothing is owed; skips unlisted() for a first
                         # group the check left out; passes the third coverage
                         # value through, as does check_reviews_cmd;
                         # review groups docstring names the new order

wfctl/agents/skills/fanning-out-code-review/SKILL.md   # run order and the first group
wfctl/agents/skills/opening-a-change/SKILL.md          # Step 1: the first group runs once,
                                                       # outside the per-round loop
AGENTS.md                                              # Declaring reviewers: `when`, and
                                                       # the --group sign-off when the first can't run
docs/reference.md                                      # :306 run order and `when`;
                                                       # :404 sign-off row names --group
changes/945.addition.md

tests/
├── test_review_config.py   # parsing, the checks in every copy, run order, required()
├── test_review.py          # unreviewed() and start(), with the first-group sign-off
├── test_review_notes.py    # the first-group sign-off line, and one naming another group
├── test_review_cli.py      # review start refusal text, review groups order,
│                           # sign-off after the first group's review, --group
│                           # accepted for the first group and refused for others,
│                           # --group with a wrong --head, --group with nothing
│                           # owed, and its note repair
└── test_review_gate.py     # the guard and CI read the same rule; the guard lets
                            # --group through
```

**Structure Decision**: Every change sits in the three modules that hold the review config, the review check, and its commands today, and the tests go in the files that already cover them.

### Order of work

1. `Group.first` and the `when` key, with the three `check config` findings, checked in every copy `parse` reads (FR-001, FR-002, R-008).
2. `required` clears `first` on head-only groups, and `_review_groups_or_exit` keeps the trunk's flag on groups the working tree also lists (FR-003, R-002).
3. `_resolve` puts the first group at the front of the run order (FR-012).
4. `unreviewed` leaves out a first group that has reviewed or is covered by a sign-off on a branch commit (FR-004, FR-005, FR-009).
5. Both coverage readers return the first-group sign-off as a third value, and every caller passes it to `unreviewed` (FR-004, FR-006a, R-009).
6. `review sign-off --group` writes the first-group sign-off and refuses any other group. It runs the same `named_head_refusal` as the ordinary form before writing anything. When the first group owes nothing, it says so and writes nothing, unless `reviews/first-sign-off.json` is at the head, where it writes the note again (R-009). `review sign-off` also skips `unlisted` for a first group the check left out, so it lists the same commits as the guard (FR-005, FR-006a, SC-004, R-007).
7. `review start` refuses other groups while `unreviewed` lists the first group, rather than applying its own copy of the rule (R-004). `start()` takes the full group list from its caller, finds the first group there, and refuses before `_tally_round`, so a refused start spends no round. The refusal's second line names the `--group` sign-off. One test puts the first group's recorded commit on the trunk and checks that `start` still refuses (FR-006, FR-007).
8. Both skills, `AGENTS.md`, `docs/reference.md`, the `_review_config.py` docstring, and the release note (FR-011, FR-012). `opening-a-change` Step 1 says the first group runs once, before security and code, and isn't part of the loop that repeats each round. Without that change, an agent following the skill would run the first group every round, which is the cost SC-001 removes. Both skills and `AGENTS.md` also say that when the first group can't run, the agent asks the user for `wfctl review sign-off --group <name>`, never an ordinary sign-off, since that one also skips security and code.

The US3 tests for scenarios 1 and 2 use a trunk with no first group, since a branch that adds a second first group to a trunk that already has one fails `check config` under R-008.

The PR body names `first-review-group-sign-off` as the record that supersedes `first-review-group-runs-once`.

Each step commits its failing test first.

The PR's Before / After section shows `docs/architecture/drawings/945-first-group-run-order.svg`, linked through its `?raw=true` URL on the branch.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution file; gates taken from `AGENTS.md` and accepted records | The template asks for project gates | Gates borrowed from another project would be false |
