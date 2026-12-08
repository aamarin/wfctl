# Contract: the post-code testing report

The report a testing reviewer writes to `<reports folder>/<id>.md`. Three
readers depend on it:

1. `wfctl review check`, through `judge(text, head)` in `wfctl/_review.py`,
   which reads only the `Reviewed` line and the verdict at the end.
2. The agent running the panel, which reads the statuses and findings at
   `fanning-out-code-review` Step 4 and Step 5.
3. The maintainer, who reads the outcome the coordinator relays and the PR
   body.

## Form

````markdown
## Testing review: <branch>

Reviewed: <head, 7 or more hex digits>
Plan: <git blob id of test-plan.md, or "none: no test-plan.md">
Policy: <comma-separated record paths, or "none">
Verification: <"full pass at <head>", "light pass at <head>", "none declared", or "none recorded at <head>">

| Obligation | Status | Evidence | Finding |
| --- | --- | --- | --- |
| O1 | verified | C1 tests/test_x.py::test_y, failed at a1b2c3d (`AssertionError: …`, not replayed), passes at 9f8e7d6 | |
| O2 | unresolved | C2 asserts the exit code only | 1 |
| O3 | exempted | testing-policy.md, Exemptions: a docs-only change | |
| O4 | accepted risk | maintainer, issue comment on #42, location not checked | |
| O5 | withdrawn | merged into O1 | |
| O6 | verified | C6 tests/test_x.py::test_z, failed before 4c5d6e7 (`AssertionError: …`, not replayed; the case came after its code), passes at 9f8e7d6 | |
| O7 | unresolved | withdrawn as "merged into O12", which isn't in the plan | 2 |

### Requirements and risk coverage

<What was checked: each source the plan names, and any behavior a source
states with no obligation. "Found nothing" is written out.>

### Plan fulfillment

<Each obligation's status, and the reason for each one that isn't verified.
Then the tests the run's commits remove, skip, or change an expectation in,
each with the obligation that accounts for it. It ends with the residual risk:
every obligation that is exempted, accepted risk, or unresolved.>

### Structural coverage

<The plan's `Coverage` line and `Gaps` table, checked against the changed
lines' decisions. A gap whose reason the policy doesn't support is a finding.
No percentage threshold unless an accepted policy sets one.>

### Defect detection

<For each case marked `Fails before`: whether its recorded failure shows the
behavior, with "not replayed" where a checkout would be needed. Then any
mutation or exploration evidence the plan cites, or "No mutation or
exploration evidence was recorded.">

### Findings

BLOCKER  tests/test_x.py:L40 — C2 checks the exit code and not the message O2 expects → assert the message
BLOCKER  test-plan.md — O7 is withdrawn into O12, which the plan doesn't have → restore O7 or name an obligation that covers it
WARNING  tests/test_x.py:L12 — <a test-quality defect tied to no obligation> → <fix>

Verdict: Request changes (2 unresolved obligations)
````

## Rules

1. The `Reviewed` line names the run's head from `run.json`. A report naming
   another commit doesn't count.
2. The verdict is the last non-blank line, or `### Verdict` with the verdict on
   the next line, in a form `judge` accepts.
3. The table has one row per obligation in the plan, in the plan's order. A
   withdrawn obligation's Status cell reads `withdrawn`, a marker outside the
   four statuses.
4. The report has the four dimension sections, under these exact headings,
   whether or not each found anything.
5. Every failing-commit claim in the Evidence column carries `not replayed`.
6. When the `Verification` line reads `none recorded`, the findings include
   one `WARNING` saying so. `none declared` adds no finding.
7. `exempted` and `accepted risk` never appear on a row whose obligation the
   reviewer found unmet by a test. They mean the obligation isn't tested, by a
   rule or a person's decision.
8. A finding that leaves an obligation unresolved is a `BLOCKER`. Its location
   is the test file when a test exists, and `test-plan.md` otherwise.
9. The verdict is `Request changes` while any row reads `unresolved`, or a
   `BLOCKER` or `WARNING` stands. Otherwise it's `Approve`.
10. A missing `test-plan.md` gives a table with no rows, one `BLOCKER` against
    `test-plan.md`, and `Request changes`.
11. A plan whose `Implementation` section reads pending gives every row
    `unresolved`, with one `BLOCKER` naming the section.
12. A plan input whose identity no longer matches its file is a `WARNING`
    against `test-plan.md`, naming the input.
13. The `Structural coverage` section applies no percentage threshold unless
    an accepted policy sets one, and says which it did.
14. A Status cell holds exactly one of `verified`, `exempted`, `accepted
    risk`, `unresolved`, or `withdrawn`, and nothing else. A finding only a
    person can decide ends its line with ` · Decides: <who>`, such as
    `BLOCKER  test-plan.md — O4 claims an exemption the policy doesn't grant
    → ask the maintainer · Decides: maintainer`. Both forms stay fixed so
    #1059's check can read them (FR-025).
15. An obligation named in the `About` field of an open `BLOCKER` or `MAJOR`
    finding in `testing-review.md` reads `unresolved`, and its Evidence cell
    names that finding's ID. Every other open pre-code finding is listed under
    `Requirements and risk coverage` and changes no status (FR-022). An open
    pre-code finding with a `Decides` field, whatever its priority, is also
    carried into `Findings` as an open finding ending ` · Decides: <who>`, with
    the person it names, so it stays with that person (FR-022, FR-025).
16. A missing `testing-review.md`, or an `Assessment` that is pending or
    carries only `Reviewed: plan.md <id>`, is one `WARNING` against
    `test-plan.md` saying no pre-code testing review is recorded. An
    `Assessment` whose `Reviewed: test-plan.md (planned part)` identity
    differs from the planned part at the head is one `WARNING` naming both
    identities (FR-023).
17. A surviving mutant in #880's evidence is a finding unless a later test
    kills it, the reviewer confirms the equivalence from the code, or a
    person accepted it as a risk. The `Defect detection` section says which,
    and an equivalence claim the implementing agent wrote isn't enough
    (FR-024).
18. A supplemental case for behavior the change adds, recorded as unable to
    fail before the change, is a note in `Defect detection` for the
    maintainer, not a finding, until #1046 decides (the spec's last edge
    case).
19. A row in the plan's `Implementation` that names who decides is an open
    finding ending ` · Decides: <who>`, with the person the row names. That
    covers a `Case evidence` row reading `not written: <why>. Decides: <who>`,
    a walkthrough or case that wasn't run, a late case's `escalated: <why>.
    Decides: maintainer`, and an `escalated:` `Gaps` row. A case that wasn't
    written or run leaves its obligation `unresolved` (FR-006), a late case
    keeps the status FR-005 gives it, and an `escalated:` `Gaps` row is never
    read as a justified exclusion
    (`implementation-evidence-below-planned-part.md`).
