# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | e7d71b26e8f2a5f503aea8615d51cdac796f4d63 | technical strategy |
| plan-review.plan.md | f69378eded148eef34300f984d7a4f46f7234118 | plan copy (base) |
| spec.md | bf2dde25d753803c3bf47dbe8de7a6ef7dbffef3 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | b4422d6ca23bdce8d813ade563d74cfacd250881 | design-record index |
| docs/architecture/template-marks-optional-sections.md | b137b13f4ce4558e090352aa158d19cfdf504b90 | design record |
| docs/architecture/doctor-flags-stock-pr-template.md | 67d5ab165625eaee7d82f5225028e13795661486 | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | design record (testing policy) |
| research.md | 22354a5f9c9196fe6148991bdc00e4ce7deff1b5 | planning evidence |
| data-model.md | 98c7c0eeb180a863d6f35d5fc3f1eb0b141fa473 | planning artifact |
| quickstart.md | ed4f40a106717233a100b7add840daa4f775be8b | planning artifact |
| contracts/check-body-visibility.md | f1acc0ea48781b59318d92e400650d2e3371042b | contract |
| contracts/doctor-template-line.md | e32914f5bdbe80fc89ff2a6bfba0d1bda50a1f8e | contract |
| contracts/template-sections.md | 5ac97bef48cf8e952b8f09cad09609222bfb3c43 | contract |
| test-plan.md | 8569fcce5a01a7ec7d2a90c45b9455bb4ed821ea | test plan |
| testing-review.md | 24dd757ab6e8373a31ae37b0c9b771ae7ba4a66d | testing review |

## Review scope

- Re-review. The earlier report exists, and the plan copy's identity
  (`f69378ed…`) equals the `plan.md` identity that report recorded.
- Plan diff (`git diff --no-index plan-review.plan.md plan.md`): one added
  bullet under `## Notes carried from clarify`, saying the three example
  bodies stay in the spec folder under `examples/` and aren't committed as
  skill examples. The parts that refer to it were reviewed with it:
  `quickstart.md` step 5, `test-plan.md § Cases C21`, `design.md § Open
  Questions`, and `spec.md SC-005`.
- Inputs changed since the earlier review, each re-read in full with the whole
  of `plan.md` reviewed against it: `spec.md` (FR-008 now has Summary name each
  unmet success criterion), `research.md`, `data-model.md`, `quickstart.md`,
  `contracts/check-body-visibility.md`, `contracts/doctor-template-line.md`,
  `test-plan.md`, and `testing-review.md`. `design.md`,
  `contracts/template-sections.md`, the three records, and the constitution
  (still absent) match the earlier report's rows.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, with the rubric's verification,
  risk, dependency, and scope lenses folded in.
- Conditional lenses: security and reliability applied, for the same reasons
  as the earlier review. `check-body` keeps an agent's unattended decisions in
  front of the maintainer, and this feature changes what it counts as
  disclosed. `doctor` starts printing a command that overwrites a committed
  file (`install-config github --force`).
- Testing review findings: TR-001 to TR-011 are fixed in `testing-review.md`,
  so PR-001 to PR-011 are marked fixed. TR-012 to TR-018 are open and MINOR,
  carried as PR-019 to PR-025.
- Existing code inspected, to check a claim the plan makes:
  `wfctl/_sections.py` (`_COMMENT` at line 42, `_section` at 109-137,
  `body_findings` at 159-183) and `wfctl/cli.py` `_section_findings`
  (~10153-10171).
- Reviewers: one agent, running the lenses in sequence. The testing review ran
  separately, before this one.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 9

No BLOCKER findings identified in this review. All 18 earlier findings are
fixed. FR-008's new Summary sentence settles PR-012, and the planning
artifacts now agree on `stock_release(repo_root)`, the `_runner` program in the
doctor line, the `CURRENT` label rule, where the example bodies live, fence
handling, `<summary>` text, and the link-reference limit.

Seven of the nine open findings are carried from the testing review. The two
this review raises are small: `_section` still strips comments over fences,
so the sixth finder doesn't follow the contract's fenced-`<!--` row (PR-026),
and the skill's contract doesn't carry FR-008's new Summary sentence
(PR-027).

## Findings

### PR-001: TR-001, the omit-marker obligation contradicts FR-004 for this repo's Engineering details

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O3` now gives each template's marker
  set, with Engineering details carrying none in this repo's template; `§ Cases
  C3` is parametrized over both templates; `O4` and `C4` check the enclosing
  section.
- Fixed by: the O3, C3, O4, and C4 edits, as `testing-review.md` TR-001 records.

### PR-002: TR-002, no case shows the shipped Type of Change carries an omit marker

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O3` lists Type of Change for the shipped
  template, and `§ Cases C3` includes it.
- Fixed by: as TR-002 records.

### PR-003: TR-003, panel output is checked in the shipped template only

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O16` covers both templates and every
  body; `C28` and `C21` add the checks.
- Fixed by: as TR-003 records.

### PR-004: TR-004, no case covers `<DETAILS>`, another attribute, or an unclosed `<!--`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C25` covers an unclosed `<!--`,
  `<details open>`, and `<DETAILS class="x">`; `C27` adds a fenced unclosed
  `<!--`.
- Fixed by: as TR-004 records.

### PR-005: TR-005, the hash list's eight older entries aren't checked against the tags

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C14` pins `SHIPPED` to the literal table in
  `research.md R2`. The narrower gap left is TR-013, carried as PR-020.
- Fixed by: as TR-005 records.

### PR-006: TR-006, C18 leaves out the test-planning examples

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C18` names `cross-boundary-feature.md` and
  `non-behavioral-edit.md`.
- Fixed by: as TR-006 records.

### PR-007: TR-007, no obligation states User Story 1 scenario 3's outcome

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O27`; `§ Cases C21` checks the
  evaluation's effort and collapsed tables.
- Fixed by: as TR-007 records.

### PR-008: TR-008, O21 lists C18, and C18 doesn't show O21

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C18` Shows reads "O17, O21".
- Fixed by: as TR-008 records.

### PR-009: TR-009, C13 doesn't show the edited template's bytes are unchanged

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C13` checks the bytes afterwards.
- Fixed by: as TR-009 records.

### PR-010: TR-010, C1 doesn't say it checks the exact heading list

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C1` checks the exact list in order.
- Fixed by: as TR-010 records.

### PR-011: TR-011, nothing shows the drawing rule unchanged inside `<details>`

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O28` and `§ Cases C30`.
- Fixed by: as TR-011 records.

### PR-012: SC-002's "first two sections" can't hold for #1085's body in FR-001's order

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `spec.md FR-008` now has Summary name each unmet success criterion
  in one line, "so the shortfall reaches the first section even when
  Capabilities delivered comes between Summary and Limitations and decisions
  (SC-002)". `test-plan.md § Obligations O19`, `O21`, `§ Cases C21`, `C31`, and
  `quickstart.md` step 5 check the stronger reading: named in Summary, detailed
  under Limitations and decisions.
- Fixed by: the FR-008 sentence and the aligned checks. `spec.md User Story 1,
  Independent Test` still reads "in Summary or Limitations and decisions",
  which is weaker than FR-008, but every check the plan runs follows FR-008,
  so the gap this finding named no longer reaches the plan. PR-027 covers the
  one planning artifact that hasn't picked up the sentence.

### PR-013: `stock_release` takes a path in research.md and a repo root in data-model.md

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `research.md R2` and `data-model.md § Shipped-hash list` both give
  `stock_release(repo_root) -> str | None`, and R3 says the reporter reads only
  `<repo_root>/.github/pull_request_template.md`.
- Fixed by: the one signature in both artifacts, which leaves the path with
  the install module.

### PR-014: The doctor update line hardcodes `wfctl`, where doctor's repair lines name the running program

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `research.md R3` gives `update: <runner> install-config github
  --force` with `<runner>` as `_runner(repo_root)`;
  `contracts/doctor-template-line.md` says the line names `_runner`'s program;
  `test-plan.md § Obligations O29` and `§ Cases C12` check it.
- Fixed by: the R3 and contract edits.

### PR-015: The release label for `CURRENT`, and what the next template edit does with it, are unstated

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `data-model.md § Shipped-hash list` keeps `CURRENT` apart from
  `SHIPPED` with no release label; `research.md R2` says the module's
  docstring tells the next edit to move the old `CURRENT` into `SHIPPED` under
  the range that shipped it, and that C14 fails until it does.
- Fixed by: the R2 and data-model edits.

### PR-016: Where the three example bodies live is still open

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `plan.md § Notes carried from clarify`, the new bullet: the bodies
  stay in the spec folder under `examples/` and aren't committed as skill
  examples. `quickstart.md` step 5 and `test-plan.md § Cases C21` agree.
- Fixed by: the plan.md bullet, which answers `design.md § Open Questions`.

### PR-017: The visible-text helper hides text GitHub shows

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `research.md R1` now strips comments only outside fences through
  `core.walk_markdown`, and keeps a `<summary>` element's text;
  `contracts/check-body-visibility.md` has a row for each; `data-model.md §
  Visible text` agrees; `test-plan.md § Cases C27` and `C29` check them.
- Fixed by: the R1, contract, and data-model edits. The same fence problem
  survives in one finder through a different path, filed as PR-026.

### PR-018: The rule covers comments and `<details>`, while other markdown also renders nothing

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence: `contracts/check-body-visibility.md` "Known limit" and `research.md
  R1` "Not covered" name link reference definitions as outside the rule.
- Fixed by: stating the scope as a known limit, the first of the two responses
  the earlier review offered.

### PR-019: TR-012, O16 is `reused` while two of its cases are new

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `test-plan.md § Obligations O16` disposition `reused`, Cases "C16,
  C17, C21, C28"; `§ Cases C21` is a walkthrough and `C28` is "new".
- Finding: the disposition says every case exists, and the two that don't are
  the ones TR-003 added.
- Why it matters: a task list built from dispositions could skip writing C28.
- Suggested response: as TR-012 says, mark O16 `planned`.
- Corroborated by: testing review (TR-012)

### PR-020: TR-013, nothing records that C14's literal hash table was checked against the tags

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `test-plan.md § Cases C14` leaves the tag check to "a reviewer";
  `research.md R2` gives 12-character prefixes and no command; `§ Completion
  criteria` doesn't name the check; `spec.md SC-004`.
- Finding: a full hash mistyped in the test passes unless someone compares it
  against the tag.
- Why it matters: doctor could stay silent for one release with every test
  green.
- Suggested response: as TR-013 says, give the recompute command and add its
  run to Completion criteria, or add a test that skips without tags.
- Corroborated by: testing review (TR-013)

### PR-021: TR-014, no obligation shows FR-009's rule that no skill treats a heading as the policy's requirement

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md FR-009`, second sentence; `test-plan.md § Obligations O17`
  and `§ Cases C18` check only fallback order; `research.md R6`.
- Finding: skill text saying the policy requires a named section passes C18.
- Why it matters: it would reintroduce the coupling the amended testing policy
  removed.
- Suggested response: as TR-014 says, add the rule to O17 and C18.
- Corroborated by: testing review (TR-014)

### PR-022: TR-015, C21 doesn't check the bug-fix body reports no unrun evidence

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md User Story 1, scenario 4`; `test-plan.md § Cases C7`,
  `C8`, `C21`.
- Finding: the walkthrough can pass a bug-fix body that reports a benchmark
  nobody ran.
- Why it matters: FR-007's "only the evidence the change's own methods
  produced" is checked as skill text, never as output.
- Suggested response: as TR-015 says, add the check to C21.
- Corroborated by: testing review (TR-015)

### PR-023: TR-016, C12 doesn't check that doctor's line names the release range

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `contracts/doctor-template-line.md` line text names `0.28.0 -
  0.31.0`; `test-plan.md § Cases C12` checks the `update:` program and the
  exit code.
- Finding: a line with the wrong range, or none, passes C12.
- Why it matters: the range is the part of the line that tells the user which
  release they're on.
- Suggested response: as TR-016 says, have C12 check `0.28.0 - 0.31.0`.
- Corroborated by: testing review (TR-016)

### PR-024: TR-017, no obligation shows FR-010's rule to collapse only supporting detail

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md FR-010`, second clause; `contracts/template-sections.md`
  item 5; `test-plan.md § Obligations O21` and `§ Cases C23` cover only keeping
  disclosures outside collapsed blocks.
- Finding: skill text that leaves out the collapse rule passes C23.
- Why it matters: without it the skill can collapse the value statement
  itself, which User Story 1 exists to prevent.
- Suggested response: as TR-017 says, add the rule to O21 and C23.
- Corroborated by: testing review (TR-017)

### PR-025: TR-018, no case names the sixth finder with a heading only in a comment

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md SC-003` counts 6 finders; `test-plan.md § Obligations O9`
  and `§ Cases C10` cover "the five raw-body finders";
  `tests/test_sections.py::test_a_commented_out_heading_does_not_count`, per
  TR-018.
- Finding: the plan doesn't show where SC-003's sixth comment case is covered.
- Why it matters: SC-003 is counted against six.
- Suggested response: as TR-018 says, add that test as a `reused` case under
  O9.
- Corroborated by: testing review (TR-018)

### PR-026: `_section` still strips comments over fences, so the `change_sections` finder breaks the contract's fenced-`<!--` row

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/check-body-visibility.md`: "inside a fenced code block that
    quotes `<details>` or `<!--`" gives no finding, and the contract "Applies
    to" `change_sections` headings
  - `research.md R1`: the new helper strips comments only outside fences, and
    "`_section` keeps its own behavior"; `check_body_cmd` passes the visible
    text to `_section_findings`
  - `wfctl/_sections.py:42,124`: `_section` runs `_COMMENT.sub("", body)`,
    with `_COMMENT` as `<!--.*?(?:-->|\Z)`, over the whole body before
    `core.walk_markdown`, so an unclosed `<!--` inside a fence still removes
    everything after it
  - `test-plan.md § Cases C27` checks the fence rule with an agent-accepted
    slug only
- Finding: the helper leaves a fenced unclosed `<!--` in the visible text, and
  `_section` then strips from it to the end of the body. A required heading
  after such a fence reads as missing, against the contract's row. Five
  finders follow the row, and this one doesn't.
- Why it matters: it fails safe, a false "is missing" rather than a hidden
  disclosure, but the body most likely to quote `<!--` in a fence is one
  quoting the template, and it gets a finding it can only clear by removing
  the quote. C27 as written can't see it.
- Suggested response: either say in R1 that `_section` drops its own comment
  strip when it receives visible text, or limit the contract's fenced-`<!--`
  row to the five raw-body finders. Then extend C27 to a `change_sections`
  heading after the fence.
- Corroborated by: adversarial implementation, security and reliability

### PR-027: The skill's contract doesn't carry FR-008's Summary sentence

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md FR-008`: Summary names each unmet success criterion in one line
  - `contracts/template-sections.md § opening-a-change` item 3 routes unmet
    criteria to the section for limitations and decisions only; the file is
    unchanged since the earlier review
  - `research.md R4` and `plan.md § Summary` item 2 don't mention it either
  - `test-plan.md § Obligations O21` and `§ Cases C31` do
- Finding: the one artifact that lists what `opening-a-change` does leaves out
  a requirement the test plan checks.
- Why it matters: an implementer working from the contract writes Step 4
  without the Summary line and meets it only when C31 fails. It also has to
  name Summary by purpose rather than heading, since FR-018 forbids quoting
  headings and R4 says how the skill names the other sections, and nothing
  says how it names this one.
- Suggested response: add the Summary sentence to item 3 of the contract, and
  say in R4 how the skill refers to the first section.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md § Summary 1; contracts/template-sections.md | covered |
| FR-002 | plan.md § Summary 1; data-model.md § PR template | covered |
| FR-003 | contracts/template-sections.md | covered |
| FR-004 | plan.md § Summary 1; contracts/template-sections.md | covered |
| FR-005 | research.md R5; data-model.md § PR template | covered |
| FR-006 | plan.md § Summary 2; research.md R4 | covered |
| FR-007 | plan.md § Summary 2; contracts/template-sections.md 2 | covered; PR-022 |
| FR-008 | research.md R4; contracts/template-sections.md 3 | covered; PR-027 |
| FR-009 | plan.md § Summary 2, § Project Structure | covered; PR-021 |
| FR-010 | contracts/template-sections.md 5 | covered; PR-024 |
| FR-011 | contracts/template-sections.md 6 | covered |
| FR-012 | plan.md § Summary 3; research.md R1; contracts/check-body-visibility.md | covered; PR-025, PR-026 |
| FR-013 | plan.md § Technical Context; research.md R5 | covered |
| FR-014 | plan.md § Summary 4; research.md R3; contracts/doctor-template-line.md | covered; PR-023 |
| FR-015 | research.md R3; contracts/doctor-template-line.md | covered |
| FR-016 | research.md R2; data-model.md § Shipped-hash list | covered; PR-020 |
| FR-017 | contracts/doctor-template-line.md | covered |
| FR-018 | plan.md § Technical Context; research.md R4 | covered |
| FR-019 | plan.md § Project Structure (`test_panel_stays_out_of_the_body.py`) | covered; PR-019 |
| SC-001 | design.md bug-fix body; test-plan C5, C7 | covered |
| SC-002 | spec.md FR-008; quickstart.md step 5; test-plan C21, C31 | covered |
| SC-003 | research.md R1; test-plan C9, C10 | covered; PR-025 |
| SC-004 | research.md R2; test-plan C12, C14 | covered; PR-020 |
| SC-005 | plan.md § Notes carried from clarify; test-plan C21 | covered |

## Assumptions challenged

- A stock template differs from a shipped one only when the project edited it.
  Explicit in the record and clarify, and a CRLF checkout reads as edited by
  decision. Not a finding.
- `install-config github --force` overwrites only the template. True today,
  since the `github` config ships one file. Unchanged by this feature, so noted
  rather than filed.
- The skill's default shape (FR-011) is not a second copy of the template's
  section list in the sense `template-marks-optional-sections` forbids, since
  it is read only when no template exists.
- Keeping the example bodies in the spec folder means they reach durable
  storage through `wfctl store specs` on `specs-trunk`, not through the PR.
  The maintainer reads them there for SC-005. Not a finding.

## Reviewer disagreement

- None between this review and the testing review. The testing review again
  counts `test-plan.md § Failure families P5` as no gap, and this review's
  security lens agrees, since `check-body` gates nothing.

## Strengths worth preserving

- One helper and one call site carry the visibility rule, and the contract now
  states its edges, fences, `<summary>`, and link reference definitions, in
  rows a test can follow.
- The hash list was measured from the release tags, and the module's
  docstring now tells the next template edit what to do with `CURRENT`.
- The doctor reporter sits outside the exit code and before the install gate,
  and its repair line follows doctor's `_runner` convention.
- FR-008's Summary sentence makes SC-002 hold by construction for every
  change that keeps Capabilities delivered.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
