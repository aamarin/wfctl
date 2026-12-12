# Design: turning an approved test plan into tests

Contexts: design-method

## Problem statement

An agent that reaches implement with an approved test plan writes each case at the level the plan gives, has seen every new test fail for the reason the plan names, and commits it before the code that makes it pass. It reuses the tests the plan names, looks at what the changed code leaves uncovered, and records what it did beside the plan, so the post-code testing reviewer (#879) and the maintainer can check it without trusting the agent's word.

Currently, the plan stops at implementation. `speckit.implement.md` says "Dedicated test-writing guidance is tracked in #872, and until it ships, the obligation's row and cases are the whole of what the task hands on." The testing policy requires a failing test committed before its fix, but neither route says how to show that it was. In #947, a code reviewer found the tests and the code in one commit, and splitting the commit afterward would only have shown a test failing on a missing module, which proves nothing about the behavior.

## Who it's for

1. The implementing agent, on both routes: `/speckit.implement` on the spec route and step 4 of `design-passes` on the no-spec route. It needs one place that says how to write the plan's cases.
2. The post-code testing reviewer (#879), which needs evidence it can check: which test shows each case, the commit that shows it failing, and how each coverage gap was handled.
3. The maintainer, who reads the PR and decides any accepted risk.
4. Every consuming repository, since the guidance ships in wfctl's skills. Nothing in it may assume Python, pytest, or wfctl's own test layout.

## Settled before this branch

These come from the issue's dated working agreements, the methodology accepted on #623 (2026-11-27), and the handoff, and this design does not reopen them:

1. No new pipeline step, no new wfctl check, and no new skill. #623 says to reuse `clean-code` and the existing test-first guidance rather than add a fourth overlapping skill.
2. No coverage percentage. Numeric thresholds are repository policy, and `testing-policy.md` sets none for wfctl. #892 reports coverage in CI without a threshold.
3. Lowest sufficient test level; real dependencies unless they're impractical or the test needs a controlled failure; observable assertions derived from the sources, never from the implementation.
4. The three-round review limit is wfctl workflow, not testing methodology.
5. Mutation selection and isolated execution belong to #880, and parallel test runs to #942. This branch names both as consumers and takes on neither.
6. The policy record format stays as it is, since #890 checks it.

## Level 1: behavior

The behavior is what the implementing agent does and writes. Each state below is a state of one plan case during implementation, with what the agent records for it. Read in its state, each line has to be true.

```
new case, behavior absent before the change
  C3  tests/test_status.py::test_stale_plan_stops_implement
      fails before: a1b2c3d  AssertionError: 'stale' not in output
      passes at:    HEAD

new case, failed only on a missing name (import error, undefined function)
  C3  tests/test_status.py::test_stale_plan_stops_implement
      fails before: none — failed on a missing module, not on the behavior
      ✗ not evidence. Add a stub that exists and is wrong, rerun, commit again.

reused case
  C5  tests/test_plan.py::test_inputs_rehash  (reused, unchanged)
      passes at:    HEAD

reused case the change had to edit
  C6  tests/test_plan.py::test_inputs_rehash  (reused, changed: expected 'ok' → 'stale', O4)

case the change can't fail before (new code path, no prior behavior to break)
  C7  tests/test_cli.py::test_new_flag_prints_help
      fails before: n/a — the command didn't exist; the case fails on the stub's wrong output at e4f5a6b

coverage gap in the changed lines
  G1  wfctl/_plan.py:88  the branch where the issue lookup times out
      supplemental: C9 (new)
  G2  wfctl/_plan.py:120 defensive `else` that no input reaches
      no test: unreachable — the caller validates the route first (wfctl/_plan.py:40)
  G3  wfctl/_plan.py:140 what to print when the policy names an unknown family
      escalated: E3 — no source states the outcome. Decides: maintainer.
```

Two states would lie if left as they read today:

1. A case marked "fails before" whose only failure was an `ImportError`. It reads as a regression test and proves nothing, which is the #947 finding. That's why the guidance requires the failure to come from an assertion about the behavior, and says how to get one: add the missing name as a stub that returns the wrong answer first.
2. A green suite with every case passing and no gap analysis. It reads as complete while the changed code may carry an untested branch. That's why the record lists each uncovered decision in the changed lines with how it was handled, and an empty list says the analysis ran and found nothing, not that it was skipped.

Level-3 consequences:

1. The evidence needs a home that both routes have, that the post-code reviewer reads, and that survives a squash merge in a consuming repository. A commit order alone doesn't survive a squash, so the evidence names the commit and the failure line.
2. The guidance has to reach both routes from one source, since `design-passes` step 4 and the implement wrapper would otherwise drift apart.
3. Coverage tooling differs by language and repository. The guidance says what to look for and where to record it, and defers the command to the repository's own instructions. A repository without a coverage tool records the gap analysis as done by reading the diff, and says so.

## Level 2: architecture

The decision is who records the implementation evidence and where it lives. Three parties are involved, and the drawing says which side writes and which side judges:

```
implementing agent            │  test-plan.md (spec folder)        │  testing reviewer (#879) / maintainer
──────────────────────────────┼────────────────────────────────────┼──────────────────────────────────────
before code                   │                                    │
                              │  Obligations, Cases   ◄── planner  │
implement                     │                                    │
  writes test, sees it fail   │                                    │
  commits test, then fix ─────┼─► Implementation:                  │
  runs coverage on the diff ──┼─►   case → test, failing commit,   │
                              │     gaps and how each was handled  │
review                        │                                    │
                              │    ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┼─►  checks out the failing commit,
                              │                                    │    reruns, judges each gap
  "accepted risk" ────────────┼──✗ never written by the agent      │    maintainer accepts a risk
  "adequate"      ────────────┼──✗ never written by the agent      │
```

The method is `architecture-design`, since the contested thing is ownership of evidence with simple rules, not a domain concept doing two jobs. The drivers, in rank order:

1. The evidence must be checkable by someone other than the agent that wrote the code, since a self-report is the thing the reviewer is there to check.
2. It must survive a squash merge in a consuming repository and a session restart.
3. It must add no new file or step the pipeline has to learn about (#623, #877's record).

The approaches compared, against the baseline of no structure (the PR's `Test Details` section only):

1. Baseline: the PR body's `Test Details`. Written after the code, read by the maintainer, and fine for a summary. It loses driver 1, because it holds prose rather than commit ids and the post-code reviewer runs before the PR body exists.
2. A new section, `Implementation`, in `test-plan.md`, written only by the implementing agent (chosen). It sits beside the cases it reports on, the plan is already in the spec folder on both routes, and `wfctl store specs` saves it to `specs-trunk`, so it survives a squash and a restart. The plan already has a section written by someone other than the planner (`Assessment`), so a second one follows an existing pattern.
3. A separate file, `test-evidence.md`. It separates writers cleanly, but a reviewer reads two files to check one case, and #877's record names `test-plan.md` as the one file for a change's testing.
4. Case ids in test names or docstrings. Traceability travels with the test, but it adds plan ids to every consuming repository's test code, and it holds no failing commit or gap disposition.

This lands as one record, `implementation-evidence-in-test-plan`, under the arch root, governing `design-method`.

## Level 3: design

Where the guidance text lives, and how both routes reach it. Two credible structures were weighed, and the choice is a level-3 record, `docs/architecture/design/872-test-guidance-split-by-reason-to-change.md`:

1. Split by reason to change (chosen). Language-agnostic test craft (choosing the level, assertions, test doubles, isolation, determinism, coverage as a diagnostic) goes into `clean-code/references/tests.md`, which already holds that subject and which `code-review` reads. The plan-bound workflow (test-first commit order, failing for the right reason, reuse and changed tests, gap analysis, and the `Implementation` section) goes into a new reference, `test-planning/references/implementing-the-plan.md`, because it changes when the plan contract changes. The implement wrapper and `design-passes` step 4 both point at that reference.
2. Everything in one new reference beside the plan contract. One file to read, but test craft that `code-review` also needs would then sit in a planning skill, and `clean-code/references/tests.md` would hold a second, older copy.
3. Inline in the implement wrapper and in `design-passes`. No new file, but two copies that drift, which is what `design-passes` says it avoids: "Each pass calls the skill that already does that work, so changing a pass means editing one place."

| checked | assumed |
| --- | --- |
| `speckit.implement.md` names #872 as the pending guidance and hands on only the row and cases (lines 57–62). | Agents follow a reference the wrapper names before writing the first test, the same way they follow `plan-contract.md` today. The walkthrough checks this. |
| `design-passes` step 4 requires the failing test committed first and points at `/test-planning`. | A consuming repository's coverage tool can report on a subset of tests. If it can't, the agent reads the diff's branches by hand and says so. |
| `clean-code/references/tests.md` is wfctl's own text, not upstream-derived (`NOTICES.md` lists no `clean-code`), so editing it is safe. | Checking out a failing commit and rerunning one test is cheap enough for the post-code reviewer. #879 decides how much it reruns. |
| The plan contract pins ten sections, and `tests/test_test_planning_skill.py::test_the_contract_lists_the_ten_sections_in_order` pins them too. Adding `Implementation` changes both. | |
| wfctl merges PRs with merge commits only (`.github/rulesets/main.json`), so the branch's commit order reaches `main`. Consuming repositories may squash. | |
| `speckit-implement/SKILL.md` is Spec Kit-derived, so the guidance goes in the wrapper, not there (#364). | |
| CI runs `pytest --cov=wfctl` on 3.13 with no threshold (`ci.yml`), and `pytest-cov` is a dev dependency. | |

## Level 4

The change is Markdown guidance plus tests that read it, in the shape `tests/test_test_planning_skill.py` already uses. No Python code in `wfctl/` changes. `clean-code` applies to the test file.

## Literature

The issue asks for verified editions and passages. The rules in the guidance cite only what was checked from here:

1. Google's *Software Engineering at Google* chapters on unit testing, test doubles, and larger tests are online at abseil.io and get checked during implementation.
2. The "Test Behaviors, Not Methods" post (Google Testing Blog, 2014) is online and gets checked.
3. Khorikov (2020), Myers et al. (3rd ed.), Crispin and Gregory (2009), and Beck (2002) are books. #623 records that the maintainer inspected the cited chapters. Where a passage can't be checked from here, the source map says so rather than quoting from memory.

## Ideas set aside

1. A wfctl check that the failing commit exists and fails. It would fit `a-rule-is-expressed-as-a-check`, since the evidence is in an artifact, but #872 authorizes no new gate. It goes to a follow-up issue.
2. Running mutation or a revert test as evidence. That's #880.
3. A shared fixture or isolation harness for parallel runs. That's #942.

## Software design decisions

- docs/architecture/design/872-test-guidance-split-by-reason-to-change.md — test craft goes in `clean-code`, the plan-bound workflow in a `test-planning` reference both routes read

## Decisions ledger

| # | Level | Decision |
| --- | --- | --- |
| 1 | behavior | A "fails before" case counts only when it fails on an assertion about the behavior, not on a missing name |
| 2 | behavior | Every uncovered decision in the changed lines is listed with a supplemental test, a reason, or an escalation; no percentage |
| 3 | behavior | A reused test the change edits is recorded as changed, with the obligation that justifies the new expectation |
| 4 | architecture | The implementing agent writes an `Implementation` section in `test-plan.md`; the reviewer and maintainer judge it, and the agent never writes accepted risk or adequacy |
| 5 | design | Craft goes in `clean-code/references/tests.md`; the plan-bound workflow goes in `test-planning/references/implementing-the-plan.md` |
| 6 | scope | No new step, check, or skill; follow-up issues for a check and for anything that needs a gate |
