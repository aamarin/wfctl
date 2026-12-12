# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 4572e213ab1e453a700edd43f3e3f33d6b4437d6 | technical strategy |
| spec.md | c88dc1293f189067bfc6a66a3ad4f50809806a3f | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | ae6e944d80e8365aff7325ef00623f6f82fe65ab | design-record index |
| docs/architecture/design/1057-issue-guidance-loads-by-type.md | d60ac5c4c92ea3bedd9dace39d948312d7bdd152 | design record |
| docs/architecture/design/1057-drawing-choice-shared-reference.md | 5febd936db194a27ef3b7ed4a6ceb3930afbbc7d | design record |
| docs/architecture/backend-tracker-searches-issues.md | bc754e02a485b47620c5c1a44f88d003bab9f03d | level-2 record (proposed) |
| docs/architecture/security-findings-filing-opt-in.md | fd23d85599a163db221089ea9bc233d888a12a6d | level-2 record (proposed) |
| docs/architecture/drawings/security-findings-filing-opt-in-data-flow.svg | 7dd9527254149fd2b7388b74732e24b8bebaa423 | the security record's drawing |
| research.md | f564b768de353ad82556753bc32db7e82dab0355 | planning evidence |
| data-model.md | a6199b114b5390ed2a2879675e824baaee889ed7 | planning evidence |
| quickstart.md | 91dd13085000b07bf52cccf7523621ff999e8eda | planning evidence |
| contracts/cli.md | 8fcbcee5d64ecd9c38753e2e7670c062e590d07e | contract |
| contracts/tracker-search-verb.md | d1138bfbed3e018ec57ae7806e2abb0a95646fdb | contract |
| contracts/skill-files.md | 01d22cf23d3ec939846ec9d398865feb9743826d | contract |
| test-plan.md | 1ae8e55cb17fbbebdace97d6f9909169e2935282 | test plan |
| scans/clarify.md | afd1a85f040ef5ff4adbbe680c9cd8ab6b647980 | clarify scan |
| exceptions/evidence-and-derivation/boundary.md | 56740ffd76748e19f449aed73640e4ea7977ea0b | boundary answer |
| plan-review.plan.md | 4572e213ab1e453a700edd43f3e3f33d6b4437d6 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row, so the review diffed the copy against `plan.md`. The diff is empty.
- Inputs that no longer match the earlier report, each re-read in full with
  the whole of `plan.md` reviewed against it: `research.md` (§R8 now puts
  every reason in the `Closes With` cell, adds a fourth row form for an
  existing issue that's already claimed, and adds the two reads Step 7 runs
  before writing an existing key) and `test-plan.md` (O59, C12, C46, C47).
  The invoking command named the same two.
- Unchanged since the earlier report: `spec.md`, `design.md`,
  `data-model.md`, `quickstart.md`, the three contracts, `scans/clarify.md`,
  the boundary answer, the two design records, both level-2 records, and the
  security record's drawing.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (with the verification, risk,
  dependency, and scope lenses reported under these).
- Conditional lenses: security and reliability applied, since the feature
  gates the publishing of security findings on a setting read across a trust
  boundary (the trunk against the agent's branch), and decompose can write an
  existing issue's key into a delivery plan unattended, which changes which
  spec folder another branch resolves to.
- Pipeline conventions: no `[NEEDS CLARIFICATION` marker stands in `spec.md`.
  The constitution is absent, so its row reads `absent` and the review went on.
- Test plan: every row of its `Inputs` table that names a reviewed file
  matches that file now, and so do its rows for
  `docs/architecture/tracker-reads-report-failure.md` and
  `docs/architecture/testing-policy.md`. The issue #1057 row was not
  recomputed.
- Existing code inspected, to check the claims research §R8 makes:
  `wfctl/core/_paths.py` `delivery_issue_keys` (reads the first cell only, a
  leading key with an optional `#`, then `#<key>` anywhere in that cell),
  `resolve_spec_dir` (an exact folder, then a `{key}[-_]*` glob, then a sole
  map claimant), and `claim_conflicts`; `wfctl/_evidence.py`
  `_unkeyed_issues` (the `Issue` cell only, `#` stripped, key matched from
  the front); `delivery-plan-template.md` (the `Issue` cell leads with `#251`
  on GitHub); and every reader of `Closes With` under `wfctl/`. Rechecked for
  the carried findings: `_REQUIRED`, `_check_section`, `_resolve_verb`, and
  `_run_verb` in `wfctl/tracker/_tracker.py`,
  `.github/pull_request_template.md:64`, the "Choosing a drawing" lines of
  `opening-a-change/SKILL.md`, and the security record's `governs` line.
- Reviewers: the lenses above, run in sequence by one agent with a fresh
  context.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 8

No BLOCKER findings identified in this review. Two earlier findings are
fixed: PR-018 and PR-019. Research §R8 now puts the reason in the
`Closes With` cell, which neither `delivery_issue_keys` nor `_unkeyed_issues`
reads, and C47 checks that a held or declined row claims no key. Step 7 now
checks whether an existing key is already claimed and holds the row when it
is, and C46 runs the case where another feature's delivery plan names the
key.

The six earlier MINOR findings PR-005, PR-006, PR-007, PR-009, PR-010, and
PR-011 still stand, since nothing they cite changed. Two new MINOR findings
come from Step 7's first read: it matches a folder named `<key>-*`, while
`resolve_spec_dir` also matches `<key>_*`, and no case exercises the read at
all.

## Findings

### PR-001: A security finding with a matching issue is commented on with no gate

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-017` and `§FR-014`, `data-model.md §Filing outcome`,
    `contracts/cli.md §wfctl issue create|comment|edit --security`, the
    security record's I5, and `test-plan.md` O53, C32, and C39.
- Finding: Fixed in an earlier round, and nothing since reopened it.
- Why it matters: The comment path doesn't skip the control.
- Suggested response: None.
- Corroborated by: requirements and traceability, security and reliability

### PR-002: Decompose's attended flow is defined three different ways

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R8`, the `speckit-delivery-plan/SKILL.md` row of
    `contracts/skill-files.md`, `design.md §What the user sees` state 4, and
    `test-plan.md` O59, C12, and C44 agree on one reading.
- Finding: Fixed in an earlier round.
- Why it matters: An implementer doesn't have to pick.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-003: FR-024's body update has no home in the skill and nothing that loads it

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/skill-files.md §New files` and `test-plan.md` O54, O55, C40,
    and C41.
- Finding: Fixed in an earlier round.
- Why it matters: The comment-triggered half of FR-024 has a path and a case.
- Suggested response: None.
- Corroborated by: requirements and traceability, verification

### PR-004: The filing commands don't grant the reads the skill adds

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md §R9` table, `contracts/skill-files.md` check 6, and
    `test-plan.md` O60 and C45.
- Finding: Fixed in an earlier round.
- Why it matters: An unattended analyze or decompose doesn't stop on the first
  search.
- Suggested response: None.
- Corroborated by: dependency and feasibility, adversarial implementation

### PR-005: The security gate lands in a context its record and boundary answer don't name

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence:
  - `plan.md §Structure Decision` and `research.md §R5`:
    `trunk_security_findings` goes in `wfctl/_review.py`, which the import
    baseline places in evidence.
  - `docs/architecture/security-findings-filing-opt-in.md` front matter still
    reads `governs: trackers, install-and-drift`.
  - `exceptions/evidence-and-derivation/boundary.md` still says "Only the text
    that cites the drawing guidance changes", and `design.md §Boundaries and
    Ownership` repeats it.
- Finding: Unchanged since the earlier review. The gate covers three verbs and
  runs through the evidence context, which neither the record nor the
  boundary answer says.
- Why it matters: The PR body copies that answer as its reason, and
  `arch context` for evidence-and-derivation won't show the gate.
- Suggested response: Add evidence-and-derivation to the record's `governs`,
  or reword the boundary answer to name the trunk reader and why it sits in
  `_review.py`.
- Corroborated by: architecture and boundaries

### PR-006: The plan doesn't say where search enforces `{query}` at run time

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md §R3`, unchanged in this round: `_resolve_read` "covers
    `no-tracker`, `bad-config`, and `unsupported`", and `_REQUIRED` gains the
    `search` entry. Neither says that `_resolve_read` runs `_check_section`.
  - `wfctl/tracker/_tracker.py`: `_REQUIRED` (line 89) is read by
    `_check_section` (line 119), which the dispatch path `_resolve_verb`
    calls (line 348) and the reading path `_run_verb` (line 459) doesn't.
- Finding: Unchanged since the earlier review.
- Why it matters: The test plan's C5 forces the behavior, so the cost is one
  wrong first attempt. Applying the check to every read verb would change the
  `bad-config` text O47 says stays the same.
- Suggested response: Say in `research.md §R3` or `plan.md` that the search
  path checks its template with `_check_section`, and whether the other read
  verbs do too.
- Corroborated by: adversarial implementation

### PR-007: Three small departures from the spec's wording aren't labeled

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §FR-003` says wfctl prints each line as the backend gave it, and
    `research.md §R3` rule 5 and `data-model.md §Search outcome` keep the first
    `limit` lines and drop blank ones.
  - `spec.md §FR-001` refuses any placeholder but `{query}` and `{limit}`, and
    `contracts/cli.md §wfctl tracker-check` allows `{me}`.
  - `spec.md §FR-001` says the command "may use" `{query}`, and
    `research.md §R3` requires it.
- Finding: Unchanged since the earlier review.
- Why it matters: A test written from the spec's text fails against the
  contract, or the reverse.
- Suggested response: Note the three in `plan.md` as deliberate refinements of
  FR-001 and FR-003, or bring the spec's wording in line.
- Corroborated by: requirements and traceability

### PR-008: The install test the plan extends would pass without the change

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C6.
- Finding: Fixed in an earlier round.
- Why it matters: FR-008's copy has a test that fails before its code.
- Suggested response: None.
- Corroborated by: verification

### PR-009: More places point at "Choosing a drawing" than the five the plan counts

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Implementation order` step 5 still says "the five citations and
    two tests", and `design.md`'s level-3 table still counts five.
  - `.github/pull_request_template.md:64`, this repository's own template,
    and `wfctl/agents/skills/opening-a-change/SKILL.md:293`, `:308`, `:522`,
    and `:756` cite "Choosing a drawing" for content that moves.
- Finding: Unchanged since the earlier review.
- Why it matters: After the move, these lines describe the old home of the
  rules.
- Suggested response: Add the repository's own PR template and the internal
  lines to step 5.
- Corroborated by: architecture and boundaries

### PR-010: The refusal for a narrow-fetch clone names the wrong fix

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `wfctl/_review.py` `review_trunk`: returns `source=None` when
    `origin/HEAD` is missing and also when `origin` doesn't fetch every
    branch.
  - `research.md §R5` item 2 still reads `source is None` as no default branch
    on `origin`, and `contracts/cli.md` line 50, unchanged, still prints
    `run git remote set-head origin --auto` for it, for all three verbs.
- Finding: Unchanged since the earlier review.
- Why it matters: The refusal is correct, but its remedy doesn't work in a
  `--single-branch` clone.
- Suggested response: Give the narrow-fetch case its own row and remedy in
  `contracts/cli.md`.
- Corroborated by: security and reliability

### PR-011: The GitHub script strips repository qualifiers but not state or type qualifiers

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `spec.md §FR-009`: open and closed issues in the current repository only.
  - `research.md §R2` item 2 and `contracts/tracker-search-verb.md` step 2,
    both unchanged, drop `repo:`, `org:`, and `user:` words only.
- Finding: Unchanged since the earlier review. `is:pr`, `is:open`, or
  `state:closed` in the words still narrows the search, and `is:pr` beside
  `is:issue` reads as `none`.
- Why it matters: The record moves the search into a script so that which
  states are searched doesn't depend on the agent's words.
- Suggested response: Drop or refuse `is:`, `state:`, and `type:` words too,
  or say in research why they stay.
- Corroborated by: security and reliability

### PR-012: Three requirements have no observation in the test plan

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O56 and C42, O57 and C24, O58 and C43.
- Finding: Fixed in an earlier round.
- Why it matters: A regression in any of them fails a case.
- Suggested response: None.
- Corroborated by: verification

### PR-013: Nothing says what decompose writes in a row the skill didn't file

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R8` now lists four row forms, and `test-plan.md` O59, C12,
    C46, and C47 cover them.
- Finding: Fixed in an earlier round, and this round's changes keep it fixed.
- Why it matters: An unattended decompose doesn't stall on a row nobody
  explains.
- Suggested response: None.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-014: The comment section marks the edit as a security finding but not the comment

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/skill-files.md §New files`, unchanged.
- Finding: Fixed in an earlier round.
- Why it matters: A comment from outside the filing flow can't publish the
  finding before the edit is refused.
- Suggested response: None.
- Corroborated by: security and reliability

### PR-015: Create-only wording survives in the record and the plan after the gate widened

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - The security record's §Direct baseline and I4, its drawing, and
    `plan.md §Project Structure`, all unchanged.
- Finding: Fixed in an earlier round.
- Why it matters: The record's sections agree about what the control covers.
- Suggested response: None.
- Corroborated by: architecture and boundaries

### PR-016: No case lets a `comment` or `edit` with `--security` through when the trunk allows it

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C32, unchanged in this round, runs L2 for `create`,
    `comment`, and `edit`.
- Finding: Fixed in an earlier round.
- Why it matters: An opted-in repository's duplicate comment and FR-024 edit
  are covered.
- Suggested response: None.
- Corroborated by: verification

### PR-017: The review follow-up row reads as filing a security finding where the round cap never does

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/skill-files.md`, the `fanning-out-code-review/SKILL.md` row,
    unchanged.
- Finding: Fixed in an earlier round.
- Why it matters: The two skills behave alike on a security finding.
- Suggested response: None.
- Corroborated by: security and reliability, requirements and traceability

### PR-018: A reason written after the placeholder can claim an issue for this feature

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R8` items 2 to 4: the `Issue` cell reads `_(TBD)_ held` or
    `_(TBD)_ declined`, and the reason goes in the `Closes With` cell. The
    paragraph after the list says why: wfctl reads a `#<key>` anywhere in the
    `Issue` cell as a claim.
  - Checked against the code: `delivery_issue_keys` reads only the first
    cell, and neither its leading match nor its `#<key>` search matches
    `_(TBD)_ held` or `_(TBD)_ declined`. `_unkeyed_issues` reads only the
    `Issue` cell, so both still read as unkeyed. No reader under `wfctl/`
    parses `Closes With` beyond the template and a test fixture.
  - `test-plan.md` C47: a held or declined row whose `Closes With` cell says
    "covered by #812" reads `decompose` unfinished, and `delivery_issue_keys`
    doesn't count #812 as claimed. C12 checks that Step 7 puts each reason in
    `Closes With`.
- Finding: The reason can no longer claim an issue, and a unit case fails if
  it does.
- Why it matters: A declined reason that mentions an issue no longer moves
  another branch's spec folder.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-019: An `(existing)` key another feature already claims breaks that feature's branch, and nobody is told

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R8` case 1 now applies only when no other feature claims
    the issue, case 4 holds the row with a `Closes With` cell naming the
    issue and the claiming folder, and Step 7 runs two reads under the spec
    root before writing an existing key: a folder named `<key>-*`, and
    another feature's `delivery.md` containing the key.
  - Checked against the code: read 2 matches `#812` anywhere in a
    `delivery.md`, and the template has the `Issue` cell lead with `#251` on
    GitHub, so every row `delivery_issue_keys` reads in the template's form
    is caught. A row that leads with a bare `812` would be missed, but the
    template rules that form out. The spec root is the parent of every folder
    `resolve_spec_dir` returns for a branch name without a `/`.
  - `test-plan.md` C46's second half runs read 2's case and checks that the
    row is held and the other feature's branch still resolves.
- Finding: A claimed key is now checked before it's written, held when
  claimed, and the hold keeps `decompose` unfinished, so the user learns of it
  from `status`. Read 1's narrower match and missing case are PR-020 and
  PR-021.
- Why it matters: An unattended decompose no longer breaks another feature's
  in-flight branch through its delivery plan.
- Suggested response: None.
- Corroborated by: adversarial implementation, security and reliability

### PR-020: Step 7's folder check matches `<key>-*`, and resolution also matches `<key>_*`

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md §R8`, the first of the two reads: "A folder whose name
    starts with the key and a hyphen, such as `812-*`".
  - `wfctl/core/_paths.py` `resolve_spec_dir`, `match`: a branch with no
    exact folder takes the first folder matching `{key}[-_]*`, before any
    delivery plan is read.
  - `research.md §R8`, the paragraph after the reads: the check "errs toward
    holding", since a missed match breaks a branch.
- Finding: A spec folder named `812_rounding` passes read 1, so Step 7 writes
  `#812 (existing)`. A branch for #812 then resolves to `812_rounding`, and
  this slice's tasks are reached by no branch while `decompose` reads
  finished. This is the first failure §R8 names, reached through the one
  folder form the read leaves out. Read 1 errs toward writing the key here,
  not toward holding.
- Why it matters: The cost is the silent one §R8 calls out: a slice that
  drops out with no unfinished step to show it. Folders made by `workmux add
  <issue>-<slug>` use a hyphen, so it needs a branch named with an
  underscore, which keeps it rare.
- Suggested response: Have read 1 match what `resolve_spec_dir` matches, a
  folder named `<key>-*` or `<key>_*`, or say in §R8 why the underscore form
  can't occur.
- Corroborated by: adversarial implementation

### PR-021: No case exercises Step 7's check for an issue that has its own spec folder

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `research.md §R8` names two claims Step 7 checks: the issue's own spec
    folder (read 1) and another feature's delivery plan (read 2), and gives
    each a distinct failure.
  - `test-plan.md` O59: Step 7 writes the existing key "if no other feature
    claims it". C12 checks only that Step 7 names the two reads. C46's
    second half sets up a second feature whose `delivery.md` names the
    issue, which is read 2. No case sets up a folder named for the existing
    issue's key, which is read 1. C47 is about the held and declined cells.
- Finding: An implementation that runs read 2 and skips read 1 passes every
  case. Read 1 guards the quieter failure, where `decompose` reads finished
  and the slice is reached by no branch.
- Why it matters: The text check in C12 shows the instruction is there, not
  that the agent acts on it.
- Suggested response: Add a third pass to C46 where the spec root holds a
  folder named for the existing issue's key, and read that the row is held
  with a `Closes With` cell naming that folder. If PR-020 widens the read,
  use an underscore-named folder so the case shows the widening too.
- Corroborated by: verification

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | research.md §R3, contracts/cli.md §tracker-check | PR-007 |
| FR-002 | research.md §R4, contracts/cli.md §issue search | covered |
| FR-003 | research.md §R3, §R4 | PR-007 |
| FR-004 | research.md §R3 rule 4 | covered |
| FR-005 | research.md §R3 rules 2 and 5 | covered |
| FR-006 | research.md §R3 rule 1 | PR-006 |
| FR-007 | research.md §R3 | covered |
| FR-008 | plan.md §Implementation order step 3, test-plan C6 | covered |
| FR-009 | research.md §R1, §R2, contracts/tracker-search-verb.md | PR-011 |
| FR-010 | contracts/skill-files.md | covered |
| FR-011 | plan.md step 6, contracts/skill-files.md | covered |
| FR-012, FR-013 | data-model.md §Filing outcome | covered |
| FR-014 | data-model.md §Filing outcome, contracts/cli.md §--security, research.md §R8 | covered |
| FR-015 | research.md §R8 | covered (PR-018, PR-019 fixed); PR-020, PR-021 |
| FR-016 | data-model.md §Filing outcome | covered |
| FR-017 | research.md §R5, contracts/cli.md §--security, contracts/skill-files.md §New files, security record | covered; PR-010 |
| FR-018 | research.md §R7, data-model.md §Issue draft, test-plan C42 | covered |
| FR-019 | contracts/skill-files.md, design record 1057-issue-guidance-loads-by-type, test-plan C24 | covered |
| FR-020 to FR-023 | contracts/skill-files.md (type files) | covered |
| FR-024 | contracts/skill-files.md §New files | covered |
| FR-025 | contracts/skill-files.md §Changed files, research.md §R9 | covered |
| FR-026 | contracts/skill-files.md, research.md §R8 | covered |
| FR-027, FR-028 | plan.md step 5, design record 1057-drawing-choice-shared-reference | PR-009 |
| FR-029 | research.md §R6, contracts/cli.md §install-skills | covered |
| FR-030 | research.md §R5, contracts/cli.md §check config | covered |
| SC-001 | plan.md §Risks 1, test-plan C29 | covered |
| SC-002 | contracts/cli.md §issue search, test-plan C43 | covered |
| SC-003, SC-004 | test-plan C20 to C22 | covered |
| SC-005 | data-model.md §Filing outcome, test-plan C39 | covered |
| SC-006 | spec.md §Assumptions (#1055) | outside this plan, as the spec says |

## Assumptions challenged

- `research.md §R8`: "Nothing parses the `Closes With` cell." Checked: under
  `wfctl/`, the column appears in the delivery plan template, a test fixture
  in `_contract.py`, and a docstring in `_evidence.py` that explains why
  `_unkeyed_issues` avoids it. No code reads it.
- `research.md §R8`: `#812 (existing)` reads as keyed. Verified:
  `_unkeyed_issues` strips the leading `#` and matches the key from the front
  of the cell.
- `research.md §R8`: read 2's match "is looser than wfctl's own reading of
  the `Issue` cell". True for every row in the template's form, since a
  substring `#812` also matches `#8120` and text outside the map. Not true
  for a cell leading with a bare `812`, which `delivery_issue_keys` claims
  and read 2 misses. The template rules that form out on GitHub, so the
  review records it here rather than as a finding.
- `research.md §R8`: read 1 is a folder `<key>-*`. Narrower than
  `resolve_spec_dir`'s `{key}[-_]*` glob (PR-020).
- `research.md §R8`: the spec root is "the parent of `FEATURE_DIR` that
  `wfctl feature-paths` prints". Holds for every folder `resolve_spec_dir`
  returns for a branch name without a `/`, which is every branch `workmux
  add <issue>-<slug>` makes.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `research.md §R8` explains why the reason goes in `Closes With` and names
  the code behavior that forces it, so a later edit to the row forms has the
  constraint in front of it.
- `research.md §R8` picks the direction of error for the claim check and
  says why: a false match costs a held row a person resolves, a missed one
  breaks a branch.
- `research.md §R8` case 2 leaves `decompose` unfinished under auto-approve
  on purpose, since only a person can decide where a held security finding
  goes.
- `research.md §R8` keeps `report-block` for host refusals only, so the
  block ledger keeps one meaning.
- `data-model.md §Filing outcome` puts the security decision above the search
  outcome, so every branch below it inherits the flag.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
