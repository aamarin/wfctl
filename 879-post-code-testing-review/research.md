# Research: Post-code testing review in the review panel

Each entry gives the decision, why it was chosen, and what else was weighed.
The design records hold the decisions argued at brainstorm, and this file
doesn't repeat them:

- `docs/architecture/post-code-testing-review-group.md` (level 2, accepted)
- `docs/architecture/design/879-testing-report-shape.md` (level 3, proposed)
- `docs/architecture/design/879-testing-findings-reconciliation.md` (level 3, proposed)

## R1: Where the post-code section and its references go

Decision: the post-code material goes into the `testing-review` skill that #878
creates, in four places:

1. `SKILL.md`'s `## Post-code mode` placeholder becomes the section. It names the inputs, the
   steps, the four statuses, and what the reviewer may not do. It also has a
   `### Reconciling post-code findings` subsection for the agent running the
   panel.
2. `references/post-code-rubric.md` holds the checks for each of the four
   dimensions.
3. `references/post-code-report.md` holds the report contract.
4. `examples/post-code-*.md` holds four example reports: the seeded defects, a
   clean review, a missing plan, and a review whose only standing item is a
   `WARNING`.

Rationale: #623 asks for concise core instructions with progressive
references. The reconciliation subsection stays in `SKILL.md`, because the
panel skill points at a heading, and a heading in `SKILL.md` is the one
`fanning-out-code-review` can name without a path that #878 might change
(`879-testing-findings-reconciliation.md`).

Alternatives: everything inline in `SKILL.md`, which makes the reviewer read
the whole rubric before the steps. A separate skill for post-code, which #623
rules out by naming one skill with two modes, and which the review group would
have to name instead of `testing-review`.

#878 merged this layout on 2026-12-08: `SKILL.md` with `## Both modes`, a
`## Post-code mode` placeholder, `references/`, and `examples/`. The shared
parts live in `## Both modes`, so the post-code section links to that section
rather than repeating it.

## R2: The reviewer runs nothing in the shared tree

Decision: the reviewer runs no tests or coverage tools. It judges the
`Implementation` section's evidence against the commits with `git show`, and
reads whether the suite passes at HEAD from the `definition of done` fact in
`wfctl status --json` (clarification Q1).

Rationale: verified in this session. `wfctl status --json` carries a `facts`
list whose `definition of done` entry reads `met` or `unmet` with a detail such
as `light pass needed at 3de0fbf`. That's the record `wfctl verify` writes,
which the reviewer may read but not produce.

The fact has five forms, and the reviewer reads each one this way
(`wfctl/_evidence.py`, `fact_definition_of_done`). The `Verification` line in
the report gives the value in parentheses:

1. `met` with "passed at <sha>", in a repository with no light list: the
   whole suite passed at the head (`full pass at <head>`).
2. `met` with a full pass at HEAD, in a repository with a light list: the
   same (`full pass at <head>`).
3. `met` with a light pass at HEAD and no full pass: only the light list ran,
   which in this repository means the tests whose names match changed files.
   The reviewer says so in its evidence and relies on each case's own `passes
   at` row for the rest (`light pass at <head>`).
4. `n/a`, "no definition of done declared": the repository runs no
   verification, so there is nothing to wait for. The reviewer reports no
   `WARNING` and judges each obligation on its recorded evidence (`none
   declared`).
5. `unmet`: no verification is recorded at the head (`none recorded at
   <head>`). The reviewer reports one
   `WARNING` and judges each obligation on its recorded evidence, without
   changing any status for it. The panel's own order already runs `wfctl
   verify --light` after each fix commit and before the groups (`pre-open`
   skill, step 3), so this form means a step was skipped, and the full run
   the `full-verify` pass requires before the PR still applies.

Every failing-commit claim is "not replayed", since the reviewer runs nothing.
A not-replayed claim still supports `verified` when the failure line is an
assertion about the expected behavior and `git show` on the commit agrees with
the claim's form (FR-005). For a case that came after its code, the commit
holds the code and the test comes from the branch, as the plan contract's
rule 2 says, so the reviewer checks the code is in the commit and the test is
at the head. The accepted record
`implementation-evidence-below-planned-part.md`, which replaced
`implementation-evidence-in-test-plan.md`, says the reviewer "reruns the failing
commit". It doesn't say where, and #880's isolated execution is where that
rerun happens. Until it exists, the claim is judged without a replay, and the
two test-planning references that describe a replay in the shared tree change
to say so (FR-021).

Alternatives: running the named tests at HEAD, and an isolated copy. See
`scans/clarify.md` for why each lost.

## R3: The plan's identity

Decision: the `Plan` line carries `cat <FEATURE_DIR>/test-plan.md | git
hash-object --stdin`, run from the repository root.

Rationale: `test-planning/references/plan-contract.md` computes each input's
identity with the same command, and `/plan-review` uses it for its inputs. One
command means a later check (#873) can compare the report's line against the
plan without a second way to compute it.

Alternatives: the file's modification time, which a restore of the spec folder
resets for every file. A hash of the obligation table only, which would miss a
change to the `Implementation` section the reviewer judged.

## R4: How the tests check that an example report counts

Decision: the tests call `judge(text, head)` from `wfctl/_review.py`, the
function `wfctl review check` calls on each report. It returns `None` when the
report counts.

Rationale: verified in `wfctl/_review.py:1263`. Calling the same function keeps
the test from approving a report the real check refuses (failure family P1).
`tests/test_review.py` already imports from `wfctl._review`, so the import
adds no new crossing for the import check.

Alternatives: a regex in the test, which can disagree with the counter.

## R5: The documented group snippet parses

Decision: a test finds the one JSON block in `docs/reference.md` that
contains `"testing-review"`, writes it unchanged as a scratch repository's
`wfctl.json` (the block is a whole `wfctl.json` with a top-level `review` key,
as `contracts/testing-group-config.md` shows), and calls `load(repo_root)` from
`wfctl/_review_config.py`, the function `wfctl check config` uses for the
`review` key. It asserts exactly one such block, no problems, the group order,
and ids `t1` to `t3`.

Rationale: `tests/test_review_config.py` uses `load` the same way, with a
`_write` helper. A snippet copied into the test would pass while the docs
drift.

Alternatives: running `wfctl check config` as a subprocess, which is slower
and checks the same function.

## R6: Attempt limits (#867)

Decision: the testing group adds no counter. `review.rounds` caps it like every
group, and the sign-off window resets it.

Rationale: #879 asks to assess #867 before duplicating attempt-limit logic.
#867 is an open investigation into whether wfctl counts attempts in more than
one place, and the review groups already count rounds per group
(`review-round-cap.md`, `review-round-window.md`). A testing group needs no
count of its own.

## R7: Mutation and exploration evidence (#880)

Decision: the defect-detection dimension reads mutation or exploration evidence
only where the plan's `Implementation` section cites it. Until #880 defines the
format, the section reads "No mutation or exploration evidence was recorded",
and that counts as neither a pass nor a failure. O17 stays escalated as E1.

Rationale: #879 says to consume #880's evidence and not design it. Inventing a
format here would preempt #880.

## R8: Checking an accepted-risk row

Decision: the reviewer checks that an `accepted risk` row names a person, not
an agent, and a place, such as an issue comment. A row naming an agent, or no
place, reads `unresolved` with a finding. When the place is an issue's or a
PR's body, the reviewer reads it with `wfctl issue content <n>` and reports
when the acceptance isn't there. A place it can't read, an issue comment
included, is written "location not checked" in the evidence, and the status
stays `accepted risk`.

Rationale: deferred from clarify. Only a person accepts a risk, so a row
naming an agent is the invisible exemption #623 rules out. Verified in this
session: the GitHub tracker's verbs are `list`, `view`, `close`, `comment`,
`create`, `label`, `edit`, `labels`, `fields`, `content`, `state`, `start`,
`stop`, and `parent`, and none of them prints a comment's text. `view` prints
the comment count. Reaching for `gh` directly would bypass the tracker
abstraction and fail on another tracker. The maintainer confirms the risk at
the PR either way, so an unchecked location is a gap in the reviewer's check,
not a gap in who decides.

## R10: What the rubric checks under each dimension

Decision: `references/post-code-rubric.md` holds these checks, and every scope
item in #879 maps to one:

1. Requirements and risk coverage:
   1. Traceability: every requirement, acceptance scenario, and record the
      plan's sources state has an obligation, and the reviewer names any that
      doesn't.
   2. Missing scenarios: each technique and failure family the plan marks as
      applying has a case, and a family marked `no` has a reason that holds
      for this change.
2. Plan fulfillment:
   1. Each obligation's status, by the mapping in `data-model.md`.
   2. Assertions: the test's assertion checks the obligation's expected
      outcome, not a stand-in such as an exit code or a file's presence.
   3. Changed, removed, and skipped tests (FR-019): `git show` on each commit
      in the run lists tests removed, skipped, or whose expectation changed,
      and each one needs an obligation that accounts for it.
   4. Residual risk: the section ends by listing every obligation that is
      exempted, accepted risk, or unresolved, which is what the maintainer
      decides on.
3. Structural coverage:
   1. The `Coverage` line names what was read, and every decision in the
      changed lines that the diff shows appears in `Gaps` or is covered by a
      case.
   2. Justified exclusions: a `no test` reason must hold under the policy.
      A reason the policy doesn't support is a finding (FR-011).
   3. No percentage threshold unless an accepted policy sets one.
4. Defect detection:
   1. Regression protection: a regression case's failure line reproduces the
      defect, and its commit holds the test before the fix, or holds the fix
      when the row says the case came after the code.
   2. Each case marked `Fails before` has a failure line that asserts the
      behavior, judged without a replay (research R2).
   3. Mutation and exploration evidence the plan cites, when there is some
      (research R7).

The 2026-12-08 refinement adds these checks to the outline:

1. Requirements and risk coverage gains three. An open `BLOCKER` or `MAJOR`
   pre-code finding in `testing-review.md` whose `About` names an obligation
   keeps that obligation unresolved, and every other open pre-code finding
   is listed with no status change (FR-022). A `Reviewed: test-plan.md
   (planned part)` identity in `Assessment` that differs from the planned
   part at the head is a `WARNING` (FR-023). Unchanged code that reads or calls what
   the change modifies needs an obligation or a reason (FR-026).
2. Plan fulfillment's assertion check points at
   `clean-code/references/tests.md` (FR-028).
3. Defect detection gains the survivor rule (FR-024), #961's recorded result
   for a failing-commit claim (FR-027), and the #1046 note.

The second 2026-12-08 refinement, after the first testing review, adds these:

1. Requirements and risk coverage: an open pre-code finding with `Decides`
   stays with the person it names whatever its priority, carried as an open
   finding with the same `Decides` (FR-022).
2. Plan fulfillment: a supplemental case is found in its `Case evidence` row,
   since it has no row in `Cases`, and a `Case evidence` row that names who
   decides becomes an open finding with the same `Decides`
   (`implementation-evidence-below-planned-part.md`).
3. Structural coverage: an `escalated:` `Gaps` row stays open until the person
   its `Decides` names answers it, and isn't a justified exclusion.
4. The verdict: `Request changes` while any row reads unresolved or any
   `BLOCKER` or `WARNING` stands, including a `WARNING` alone (FR-008).

Rationale: PR-006 of the first plan review found the rubric's content
unstated and three scope items tracing nowhere. This outline is the plan for
the file. The wording in the file is the implementer's.

## R11: How an escalation reaches the plan and the PR

Decision: an escalated testing finding takes three steps:

1. The coordinator gives the finding the disposition `escalated` in the
   panel's table. The paragraph added to `fanning-out-code-review` Step 5
   names it as a fourth disposition for testing findings only.
2. The coordinator runs `/test-planning` with the finding. That skill sets the
   obligation's disposition to `escalated` and adds the `Escalations` entry,
   since the plan contract gives `Obligations` and `Escalations` to the
   planning skill. `test-planning/SKILL.md` gains a fifth trigger for this
   run, and a clause in step 2 saying the run changes only the named
   obligation's disposition and adds its entry. It doesn't withdraw the
   obligation, rewrite its expected outcome, or recompute the rest of the plan.
3. `opening-a-change` has the PR body name each `escalated` obligation with
   its `Escalations` entry, and each `withdrawn` obligation with its reason.
   They go in the section the template gives to testing, which is Test
   Details in wfctl's own template, or under Additional Context, or the
   template's last section, when there is no testing section.

The run in step 2 is limited because it happens after the testing run and
before any new commit, so the testing group stays current and no reviewer
reads the edit. Without the limit, a withdrawal or a narrowed expected outcome
would remove the finding's ground, which is the invisible exemption the
level-2 record rules out. A withdrawal made at any time reaches the
maintainer through the PR body. A rewritten expected outcome made in an
ordinary refinement doesn't, and #873's check of the plan identity closes that
gap.

Rationale: PR-005 of the first plan review. The panel's table stays in the
conversation, as `opening-a-change` requires, and the PR body carries the
plan's escalation, which is a different thing: an open decision for the
maintainer, written in the plan before the PR opened.

Alternatives: letting the implementing agent edit `Obligations` directly,
which the plan contract assigns to the planning skill. Putting the panel row
in the PR body, which `opening-a-change` rules out because a description that
gains a row each round grows past use.

## R9: Which wfctl.json reviews read

Decision: no change. The testing group is a branch-independent setting of the
trunk's `wfctl.json`, as every group is, and this branch doesn't add it to
wfctl's own file.

Rationale: the docs' `## Review groups` section says CI requires the groups
the trunk lists. Adding the group here would require a testing review on every
later PR, which is the pilot's decision (#881).

## R12: What the related issues own

Decision: this branch builds none of the checks below. The reviewer reads each
one's output once it exists, and until then does the matching check itself or
notes the gap:

| Issue | Owns | What the post-code reviewer does |
| --- | --- | --- |
| #878 | the pre-code review, `testing-review.md`, `Assessment` | reads both, and keeps an obligation unresolved while an open `BLOCKER` or `MAJOR` pre-code finding names it (FR-022) |
| #880 | isolated execution, mutation and exploration evidence | reads the evidence when the plan cites it, and judges survivors by FR-024 |
| #912 | a stale `Assessment` | compares `Assessment`'s identity with the planned part at the head, and reports a difference (FR-023) |
| #961 | a check of recorded failing commits | uses its recorded result instead of `not replayed` (FR-027) |
| #986 | the planner's list of unchanged code a change affects | looks for such code itself until the list exists, then checks the list (FR-026) |
| #987 | the four attributes of a valuable test in `clean-code/references/tests.md` | points at that reference for assertion quality (FR-028) |
| #1046 | whether a supplemental case for added behavior is a late case | notes such a case for the maintainer, with no finding |
| #1059 | a check that refuses `agent-sign-off` while a testing question is open | keeps statuses and the ` · Decides: <who>` suffix in a fixed form, and the reconciliation section asks the user to sign off at the cap instead of running `agent-sign-off` (FR-025) |

Rationale: the methodology audit on 2026-12-08 found the plan read none of
#878's output and said nothing about survivors or unattended sign-off. Each
issue above already owns its check, so building one here would be a second
mechanism for the same rule.

Alternatives: waiting for each issue to land before writing the rubric. We
didn't choose this because the reviewer can do most of these checks by
reading, and the rubric only has to switch to the recorded result later.
