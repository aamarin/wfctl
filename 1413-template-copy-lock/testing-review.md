# Testing review: Keep Git from tidying a repository while a test copies it

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 5c37b106449511a3f3c8f81d87fb0ca580cc9699 | test plan |
| agreed-scope.md | 235c800bba9008cf7160265dd80245d431a6fd06 | issue #1413, agreed scope |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | 7ffeff3fc869071e2eeb498512e72f078e978c12 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of 422987b1db012b60d42a5a898fc291698361b351 after the refinement
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O5, with the `answered:` line for Q1; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria. The two reused tests, C2 and C3, were opened to confirm they exist and what they assert.

## Findings

### TR-001 · MAJOR · open

- About: O4, C2
- Evidence: test-plan.md § Obligations O4 says "The copy still holds the same
  files as the template" and gives C2 and C3 as reused. C2,
  `test_a_change_to_one_copy_never_reaches_the_next`, sets
  `built = _files(first)` after `make(first)` and asserts
  `_files(second) == built`, so it compares one copy with another. It never
  compares a copy with the template. C3 asserts only where the worktree and
  remote paths lead.
- Why it matters: a copy that leaves out the same files every time, such as one
  that ignores `*.lock`, which agreed-scope.md warns "could still copy a
  half-tidied repository", would pass both cases.
- Response: word O4 as what C2 and C3 show, that every copy holds the same files
  as the first and a change to one never reaches the next, or add a case that
  compares a copy with its template.

### TR-002 · MINOR · open

- About: O1, C1
- Evidence: agreed-scope.md § Scope says "In: every repository `from_template`
  builds or copies", and test-plan.md § Cases C1 runs "for each repository in
  `_REPOSITORIES`". The plan doesn't say that this list holds every builder
  passed to `from_template`.
- Why it matters: a reader can't tell from the plan whether C1 covers the whole
  scope. A builder outside the list would have no case.
- Response: state in C1 or under Assumptions that `_REPOSITORIES` holds every
  `from_template` builder, or add the missing builders to the case.

### TR-003 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria names only C1, C4, C2, and C3.
  testing-policy.md § Rules says "Every change passes the five commands in
  `wfctl.json`'s `verify` list".
- Why it matters: the criteria could all be met while a required check, such as
  the full suite over the other users of the templates, fails.
- Response: add that `wfctl verify` passes.

### TR-004 · MAJOR · open

- About: O5, C4, P2
- Evidence: test-plan.md § Cases C4 says "commit and push to the state
  repository `make_env` makes, with `GIT_TRACE` on, and find no
  `git maintenance` or `git gc` in the trace". It asks for nothing the trace
  has to contain. test-plan.md § Failure families, P2, guards C1 only: "an
  empty trace would pass, so the test first asserts the trace shows
  `git init`". techniques-and-families.md defines P2 as "Silence, a skipped
  step, or a missing file is read as success".
- Why it matters: the failing run before the fix shows the trace is written
  today. If a later change to the test or to `make_env` left the trace empty,
  or kept the push from reaching the bare repository, C4 would still pass and
  show nothing about O5.
- Response: have C4 first assert that the trace shows the push reaching the
  bare repository, such as its `git receive-pack`, and name C4 in the P2 row.

## Disagreements

O2 rewords the second acceptance criterion, "A copy succeeds when the
template's Git maintenance would otherwise have run", as a copy "made with no
Git maintenance started". This isn't a gap, since C1 builds and copies through
`from_template`, so a copy that raised would fail it.

agreed-scope.md § Scope says "In: every repository `from_template` builds or
copies", and O5 covers a repository `make_env` makes. This isn't a gap in the
plan, since O5 cites the maintainer's answer to Q1, which widens the branch.
