---
status: accepted
diagram: data-flow
---

# Every wfctl change passes verify and tests behavior first

## Decision

Every change passes the five commands `wfctl verify` runs and the six checks
`main` requires before it merges. A change that alters behavior commits a
failing test before the code that makes it pass, whether it goes through the
spec pipeline or the design passes. A change with no runtime or agent-facing
effect, such as a README edit, needs no additional behavioral test, as long as
the code review group confirms that it has no such effect and the maintainer
confirms it at the PR.

## Boundary

```
change ──▶ agent classifies it ──▶ code review group validates ──▶ maintainer confirms at the PR
                │                              │                            │
                │ claims an exemption          │ rejects it                 │ rejects it
                ▼                              ▼                            ▼
         no runtime or agent-facing     every rule in ## Rules applies ◀────┘
         effect
                │
                └──▶ every existing check still runs

exception to a rule ──▶ maintainer authorizes it, in an accepted record
```

The agent can claim an exemption, but it shouldn't decide on its own that the
claim holds, since it would be grading its own work. The code review group
checks the claim first. The code review group is made of agents too, so the
maintainer confirms the claim at the PR before an exempt change merges.

## Rules

- Every change passes the five commands in `wfctl.json`'s `verify` list: the
  test suite, `ruff`, `mypy`, the release note check, and the import check.
  `AGENTS.md` names these as the definition of done, and wfctl records the
  result itself rather than taking the agent's word for it
  (`wfctl-runs-the-verification.md`).
- Every change passes the six checks `main` requires before a merge:
  `test (3.11)`, `test (3.13)`, `wheel`, `lint`, `release-note`, and `review`
  (`.github/rulesets/main.json`).
- A change that alters behavior commits a failing test before the code that
  makes it pass. For a bug, the test reproduces the bug. This applies to
  changes on the spec pipeline as well as changes that run the design passes
  (`.agents/skills/design-passes`, step 4).
- If a change edits anything under `wfctl/agents/`, the author also runs
  `uv run wfctl install-skills` and exercises what changed, since the test
  suite checks only that skills ship and cross-reference correctly
  (`AGENTS.md`).
- If a change edits this repository's `wfctl.json`, the author also runs
  `uv run wfctl check config`, since `wfctl doctor` doesn't read a repository's
  own configuration (`AGENTS.md`).
- No change has to meet a coverage or mutation threshold. Coverage is
  reported so a drop is visible, but it doesn't block a merge.

## Exemptions

- A change with no runtime or agent-facing effect needs no additional
  behavioral test. Examples are an edit to the README, `docs/`, an
  architecture record, a code comment, or a release note. A change under
  `wfctl/agents/` is agent-facing and never qualifies. The agent classifies
  the change and states the claim in the commit message and in the section
  of the PR body that reports validation or testing. The code review group
  validates the classification, and the maintainer confirms it at the PR
  before the change merges. If either one rejects the claim, every rule
  above applies. Either way, every existing check still runs.

## Open decisions

None.

## Context

`AGENTS.md` defines done as `uv run pytest -q`, `uv run ruff check`, and
`uv run mypy` all green, plus a committed release note. `wfctl.json` adds the
import check to that list, and `wfctl verify` runs all five. CI runs the same
commands on Python 3.11 and 3.13 (`.github/workflows/ci.yml`). It also builds
the wheel and checks what it installs into a scratch repository, which a local
`wfctl verify` doesn't do.

The tests live in `tests/`, run with `pytest`, and include one snapshot file,
`pipeline_payload_snapshot.json`. `tests/conftest.py` sets `NO_COLOR` and
removes `FORCE_COLOR` for every run, so output assertions don't depend on the
terminal. `pyproject.toml` registers markers for the tests that step around a
conftest stub or shell out to `mypy` or a wheel build.

The design passes already require a failing test first, but only for changes
that skip Spec Kit (`.agents/skills/design-passes`, step 4). The same step
lets a copy edit or another change with nothing to run skip the test, without
saying who checks that claim. The PR template asks for the tests that back
each claim, and for a negative case checked by hand
(`.github/pull_request_template.md`).

One accepted record sets a testing rule for one piece of wfctl: a test
compares the required `spec.md` and `plan.md` sections against the templates
the wheel ships (`required-sections-are-wfctls.md`).

## Direct baseline

Without this record, the testing rules are prose in `AGENTS.md`, step 4 of
the design passes, and the PR template. Nothing records that the maintainer
approved them. The failing-test rule covers only changes that skip Spec Kit,
and the exemption for a change with nothing to run names nobody who checks
the claim.

## Owns truth

The maintainer decides what the policy requires, which exemptions it permits,
and which inherited rules an area policy relaxes. The policy says what a PR
body has to disclose, and the `opening-a-change` skill and the PR template
decide which heading holds it and how it reads. That way, renaming a section
in the template doesn't require amending this policy. wfctl decides which
accepted policies apply to a branch, using each record's `governs` field.

## Considered

- A failing test first only for changes that skip Spec Kit, as the design
  passes have it today. We didn't choose it because a behavior change on the
  spec pipeline deserves the same proof as a bug fix.
- A test for every behavior change, without checking that it was committed
  before the code. We didn't choose it because a test written after the code
  can pass without ever having failed, so it proves less.
- The code review group validating each exemption claim on its own. We didn't
  choose it because the group is made of agents, so no person would see an
  exempt change before it merges.
- The maintainer validating each exemption claim at the PR on their own. We
  didn't choose it because the code review group already runs on every
  change, so it can reject a wrong claim before the maintainer reads it.
- A coverage floor that CI enforces. We didn't choose it because a percentage
  measures which lines ran, not what the tests prove. Reporting coverage
  without a threshold still shows a drop.
- Making the test-writing conventions in `AGENTS.md` policy rules, such as
  test names written as sentences and docstrings that say why the test
  exists. We didn't choose it because they describe how to write a test, not
  what a change must carry, and `knowledge-placement.md` keeps guidance for
  the worker in `AGENTS.md`. `NO_COLOR` gains nothing as a rule either, since
  `tests/conftest.py` sets it for every test.

## Consequences

A change that alters behavior, on either route, now carries a failing test
committed before its fix. A change with no runtime or agent-facing effect
carries no new test, once the code review group and the maintainer both
confirm the claim. The maintainer reads one claim in the PR body for each
exempt change. Every change still runs every existing check.

CI doesn't measure coverage today. Reporting it needs `pytest-cov` as a dev
dependency and a step in the test job, which a follow-up issue adds. Until
that lands, the coverage rule has nothing to report.

## Log

- 2026-11-28  proposed    — drafted by /testing-strategy
- 2026-11-28  accepted    — approved at the permission prompt
- 2026-12-09  amended     — #1109: an exemption claim goes in the PR body's validation or testing section instead of a section named Test Details, and Owns truth says the policy sets what is disclosed while the skill and the template set where
- 2026-12-09  accepted    — approved at the permission prompt
