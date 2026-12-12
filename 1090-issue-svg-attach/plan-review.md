# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 3768dfce145b47eb7cc9870e7a0125b8ca493e20 | technical strategy |
| spec.md | 917f1eb50fd5225e71893360f8d3b95308d544ca | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | fc231461e544e69999394f8d886356338e12c7b9 | design-record index |
| docs/architecture/backend-tracker-attaches-drawings.md | 5f0976bf74762fbf455af524fc56f9a7464b5ea9 | design record (level 2) |
| docs/architecture/design/1090-attach-after-write.md | 20caad057e03d84360a0676633fb7061597a82ec | design record (level 3) |
| research.md | 9ab22a9c2cc9f6937d9d9358d036afaa3f35d4b9 | planning evidence |
| data-model.md | d8fba8169ae4160e63aa29c215ba9cd39c9b0241 | planning evidence |
| quickstart.md | a9b156cb39db2918016fba460c48516aa4d9d7a4 | planning evidence |
| contracts/cli.md | cf6524eb63206f26dc15bf2c8bac8ad8a25732ad | CLI contract |
| test-plan.md | 86e68b1725e0444664ddddf83990d50dd60411a3 | test plan |
| testing-review.md | af9da66a04d930031f237bbec55f7bb1efef888d | testing review |
| plan-review.plan.md | d72893cf4820d5411539e7bdf876c1fd9f2f1fe1 | base of this re-review |

## Review scope

- Re-review. The plan copy's identity equals the earlier report's `plan.md` row, so the copy served as the base. `plan.md` changed in the `__init__.py` export line, the `_tracker.py` line (the `_RECORDED_VERBS` entry is gone), and Implementation note 6, which now names the body file in the retry line.
- Changed since the earlier report, each re-read in full with the whole plan reviewed against it: `spec.md`, `design.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `test-plan.md`, and `testing-review.md`. `quickstart.md` and both design records did not change.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, testing adequacy (carried from the testing review), security and reliability.
- Conditional lenses: security and reliability applied in part. The feature uploads a local file to a tracker that can be public and rewrites issue bodies, but adds no authorization or secret handling.
- Existing code was not re-read. This run checked the plan's claims against the artifacts only.
- Reviewers: the lenses above, run in sequence by one agent. `testing-review.md` has TR-001 to TR-012 fixed and TR-013 open. PR-001 to PR-009 and PR-020 to PR-022 carried TR-001 to TR-012 and are now fixed. TR-013 is carried as PR-030.
- `.specify/memory/constitution.md` is absent, so the review went on without one.
- Design records read per `reading-design-records`: 2 listed in `design.md`, both found.
- Fixed since the earlier report: 9 of the 11 findings that were open (PR-014, PR-017, PR-020, PR-021, PR-022, PR-023, PR-024, PR-026, PR-027).

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 5

No BLOCKER findings identified in this review. The earlier MAJOR findings are fixed: the retry line now carries `--body-file` when the first run had one (PR-023), and a `content` output with no blank line is `failed` with a case (PR-024). The five open findings are bounded: a research export list (PR-025), the first-line item on a non-zero write (PR-028), the shape `content` must print (PR-029), a missing `edit --attach` failure case (PR-030), and an ordering conflict for `attach` with no body file (PR-031).

## Findings

### PR-001: A backend with `attach` but no `content` has no obligation (carries TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O23`, `§Cases C25`; `testing-review.md` TR-001 (fixed)
- Finding: O23 and C25 cover the outcome, with the maintainer's E1 answer as source.
- Why it matters: code that uploads a drawing it can't read back fails C25.
- Suggested response: Fixed by O23 and C25.
- Corroborated by: testing review

### PR-002: The skill case doesn't show that no fallback form remains (carries TR-002)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C3`; `testing-review.md` TR-002 (fixed)
- Finding: C3 asserts that the drawing rule names no table, mermaid, or ASCII fallback for a new SVG.
- Why it matters: SC-004 is observable.
- Suggested response: Fixed by the C3 change.
- Corroborated by: testing review

### PR-003: P1 cites target forms that C7 and C8 don't carry (carries TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C7`, `§Failure families P1`; `testing-review.md` TR-003 (fixed)
- Finding: C7 runs the three target forms, a dropped alt text, and a URL ending in `drawing.svg`.
- Why it matters: both the literal-target and the lookalike-URL implementations fail.
- Suggested response: Fixed by the C7 change.
- Corroborated by: testing review

### PR-004: Drawing rule boundaries have no cases (carries TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C4, C5, C24`; `testing-review.md` TR-004 (fixed)
- Finding: C24 covers the 10 MB boundary, alt text rules, `#`, zero and two references, valid image types, and the relative reference. C4 runs over the four commands.
- Why it matters: each boundary in `data-model.md §Drawing` has a case.
- Suggested response: Fixed by C4, C5, and C24.
- Corroborated by: testing review

### PR-005: `--body-file` on `create` and `edit` and the usage errors have no obligation (carries TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O24`, `§Cases C26`; `spec.md §FR-014, §FR-015`; `testing-review.md` TR-005 (fixed)
- Finding: O24 and C26 cover `--body-file` and each exit 2 usage error.
- Why it matters: a usage error that runs a backend verb or exits 1 fails C26.
- Suggested response: Fixed by O24 and C26.
- Corroborated by: testing review

### PR-006: A timeout or failed read-back after the write has no case (carries TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O25`, `§Cases C27`; `testing-review.md` TR-006 (fixed)
- Finding: C27 covers an `attach` timeout and a `content` that exits 1 or sleeps, each asserting the item, the code, and the `retry:` line.
- Why it matters: a dropped issue id or retry line fails a case.
- Suggested response: Fixed by O25 and C27.
- Corroborated by: testing review

### PR-007: C11 doesn't assert `issue-create` is still logged (carries TR-007)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C11`; `testing-review.md` TR-007 (fixed)
- Finding: C11 asserts `issue-create` and no attach action after a failed attach.
- Why it matters: suppressing the `issue-create` log fails C11.
- Suggested response: Fixed by the C11 change.
- Corroborated by: testing review

### PR-008: O22 is not cross-referenced from C6 and C7 (carries TR-008)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C6, C7`; `testing-review.md` TR-008 (fixed)
- Finding: C6 and C7 show O22.
- Why it matters: the references agree both ways.
- Suggested response: Fixed by the `Shows` cells.
- Corroborated by: testing review

### PR-009: A `#` in the file path or alt text has no stated outcome (carries TR-009)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `spec.md §FR-016`, `§Assumptions`; `data-model.md §Drawing`; `test-plan.md §Cases C24`; `testing-review.md` TR-009 (fixed)
- Finding: FR-016 states the refusal as `invalid`, and C24 covers both the path and the alt text.
- Why it matters: the outcome has a source and a case.
- Suggested response: Fixed by FR-016 and C24.
- Corroborated by: testing review

### PR-010: `attach` without `--body-file` writes the title into the body

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `research.md R8`; `plan.md §Implementation notes` 3; `data-model.md §Order of a create --attach`; `contracts/cli.md §What attach relies on` rule 2; `test-plan.md §Cases C21`, `O27`
- Finding: The plan splits `content`'s output at the first blank line and uses only the body. C21 asserts the title is never written into the body.
- Why it matters: the retry path no longer prepends the title.
- Suggested response: Fixed by R8, note 3, and C21.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-011: A `create` that exits non-zero after filing skips the attach and the retry line

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `research.md R9`; `data-model.md §Order of a create --attach` step 3; `plan.md §Implementation notes` 4; `test-plan.md §Obligations O26`, `§Cases C28`
- Finding: A non-zero `create` that printed a first line reports `failed` with that line as the item and prints the retry command, and runs no `attach`.
- Why it matters: the agent no longer reads a failed command and files again.
- Suggested response: Fixed by R9, note 4, and C28. A narrower question is PR-028.
- Corroborated by: adversarial implementation

### PR-012: No planned function checks the verbs before `create` runs

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `plan.md §Implementation notes` 2 (`preflight`); `data-model.md §Order of a create --attach` step 1; `spec.md §FR-005`
- Finding: Note 2 names `preflight`, which runs with `check_drawing` before `create` or `edit`.
- Why it matters: SC-002 has a mechanism.
- Suggested response: Fixed by note 2. A related ordering gap is PR-031.
- Corroborated by: requirements and traceability

### PR-013: `create`'s first output line becomes a backend contract with no record or skill update

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence: `plan.md §Implementation notes` 8; `spec.md §FR-013`; `contracts/cli.md §What attach relies on`; `1090-attach-after-write.md §Consequences`
- Finding: FR-013 and note 8 put the `create` rule into the `scaffold-tracker` skill, and the level-3 record's Consequences names it.
- Why it matters: a custom backend author has a durable statement.
- Suggested response: Fixed. The `content` shape is PR-029.
- Corroborated by: architecture and boundaries

### PR-014: Where a successful attach is recorded is ambiguous

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `plan.md §Source Code`, `§Implementation notes` 5; `data-model.md §Where the actions are recorded`
- Finding: The `_RECORDED_VERBS` entry is gone from `§Source Code`, and `_tracker.py` says recording is in `_attach.py`. Note 5 and the data model agree that `attach` calls `wrote("attach")` once, on `shown`.
- Why it matters: an implementer can no longer log a `not-shown` attach as done.
- Suggested response: Fixed by the plan change.
- Corroborated by: single reviewer

### PR-015: `--security` and the temporary body file are unaddressed

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `research.md R11`; `plan.md §Implementation notes` 3 and 7; `test-plan.md §Cases C29`
- Finding: The temporary file is created with mode 0600 and removed in a `finally`, and `--security` with `--attach` refuses before anything runs.
- Why it matters: the body that may hold unfiled text is not readable by other users.
- Suggested response: Fixed by R11, notes 3 and 7, and C29.
- Corroborated by: security and reliability

### PR-016: The SVG start check refuses common valid files

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence: `research.md R10`; `data-model.md §Drawing`; `test-plan.md §Cases C24`
- Finding: The check skips whitespace, an XML declaration, comments, and a `DOCTYPE` in the first 4 KB, and C24 covers a leading comment and a `DOCTYPE`.
- Why it matters: editor-exported files are not refused.
- Suggested response: Fixed by R10.
- Corroborated by: single reviewer

### PR-017: Rules in the data model have no spec requirement

- Priority: MINOR
- Category: Scope Expansion
- Status: fixed
- Evidence: `spec.md §FR-003`; `data-model.md §Drawing`
- Finding: FR-003 now lists the alt text with no newline or `]`, exactly one reference to the file, and a non-empty alt text.
- Why it matters: each refusal the data model makes has a requirement.
- Suggested response: Fixed by the FR-003 change.
- Corroborated by: requirements and traceability

### PR-018: The plan's case count and file mapping disagree with the test plan

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `plan.md §Source Code`; `test-plan.md §Cases` (C1 to C31)
- Finding: The mapping sends every unit and integration case to `test_tracker_attach.py` except C3, C13, and C14, and names no count.
- Why it matters: C22 to C31 have a file.
- Suggested response: Fixed by the plan change.
- Corroborated by: single reviewer

### PR-019: The PR side of the rewrite is unverified, and `design.md` contradicts `research.md R2`

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence: `design.md §Behavior` consequence 1, `§Key Assumptions to Validate`; `research.md R2`; `test-plan.md §Cases C16`
- Finding: `design.md` says the body goes to a temporary file with the absolute path, matching R2, and C16 checks the PR rewrite on this branch's PR.
- Why it matters: the two sources agree and the unverified step has a named check.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-020: No case gives a non-empty `.svg` whose text isn't SVG (carries TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C5`; `testing-review.md` TR-010 (fixed)
- Finding: C5 now includes a non-empty `.svg` holding plain text, refused as `invalid`.
- Why it matters: a suffix-and-size check for SVG fails C5.
- Suggested response: Fixed by the C5 change.
- Corroborated by: testing review

### PR-021: O13 and C14 omit the `content` row and the first-line statement (carries TR-011)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O13`, `§Cases C14`; `spec.md §FR-013`; `testing-review.md` TR-011 (fixed)
- Finding: O13 and C14 state `attach` for both sections, `content` for PRs, and the first-line statement.
- Why it matters: a skill that omits either fails C14.
- Suggested response: Fixed by the O13 and C14 change.
- Corroborated by: testing review

### PR-022: O12 and C13 omit GitHub's `changes.content` mapping (carries TR-012)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O12`, `§Cases C13`; `testing-review.md` TR-012 (fixed)
- Finding: O12 and C13 now include `changes.content`.
- Why it matters: a `github.json` with no `changes.content` fails C13.
- Suggested response: Fixed by the O12 and C13 change.
- Corroborated by: testing review

### PR-023: The retry line can't resolve a relative reference when the body file sat in another folder

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `contracts/cli.md §Output`; `plan.md §Implementation notes` 6; `design.md §Behavior` closing note; `test-plan.md §Obligations O28`, `§Cases C30`
- Finding: The retry line now carries the absolute `--body-file` when the command was given one, so the reference resolves against the same folder. The contract says which form governs, and `design.md` defers to it. C30 checks both forms.
- Why it matters: the recovery path for SC-003 can succeed from another folder.
- Suggested response: Fixed by the contract, note 6, and C30. A `create --body` text run still retries against the current folder, which the contract states.
- Corroborated by: adversarial implementation

### PR-024: A `content` output with no blank line has no defined handling

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence: `research.md R8`; `data-model.md §Order of a create --attach`; `test-plan.md §Obligations O29`, `§Cases C31`
- Finding: Output with no blank line is `failed` with "content printed no body", and an `attach` with no `--body-file` uploads nothing. C31 covers it.
- Why it matters: a retry can't overwrite the body with a truncated one on that input.
- Suggested response: Fixed by R8, the data model, and C31. The wider shape question is PR-029.
- Corroborated by: adversarial implementation

### PR-025: `research.md R7` omits `preflight` from the package exports

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence: `plan.md §Source Code` (`tracker/__init__.py` re-exports `attach, preflight, check_drawing, AttachResult`); `research.md R7` (re-exports `attach`, `check_drawing`, and `AttachResult`); `AGENTS.md §Imports and the Context Map`
- Finding: The plan now lists `preflight`, and R7 still does. The import check requires `cli.py` to import `tracker` through its package.
- Why it matters: an implementer who follows R7 imports `preflight` from `_attach`, or adds a baseline line that waits for a person.
- Suggested response: add `preflight` to R7.
- Corroborated by: architecture and boundaries

### PR-026: The temporary file's mode, its removal, and `--security --attach` have no case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O30`, `§Cases C29`
- Finding: C29 records the body file's mode and path, checks removal after `shown`, `failed`, and `timeout`, and covers `create --security --attach`.
- Why it matters: a left-behind or readable file fails C29.
- Suggested response: Fixed by O30 and C29.
- Corroborated by: security and reliability

### PR-027: The behavior sketch in `design.md` differs from the contract's output

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `design.md §Behavior` closing note; `contracts/cli.md §Output`
- Finding: `design.md` now says the exact `attach:` and `retry:` lines are in the contract, which supersedes the sketch.
- Why it matters: the two sources no longer compete.
- Suggested response: Fixed by the `design.md` note.
- Corroborated by: single reviewer

### PR-028: A failed write's first output line is treated as the item for any backend

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence: `research.md R4, R9`; `data-model.md §Order of a create --attach` step 3 and the closing `edit --attach` line
- Finding: A backend that prints an error on stdout before filing anything gets a retry command naming that text. The data model now says the output "may have been filed", which accepts part of the risk. For `edit --attach`, the data model says only "the same steps", and step 3 is written for `create`, so it doesn't say what a non-zero `edit` prints.
- Why it matters: an agent could retry against an item that doesn't exist, or find no retry line after a partial `edit`.
- Suggested response: say what a non-zero `edit` prints, and state in R9 that a first line that isn't a reference is a known risk.
- Corroborated by: single reviewer

### PR-029: The `content` shape is a backend contract that FR-013 and the level-3 record don't state

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence: `contracts/cli.md §What attach relies on` rule 2; `spec.md §FR-013`; `1090-attach-after-write.md §Consequences`; `research.md R8`
- Finding: The contract says `content` prints the title, one blank line, and the body. FR-013 and the record name only `create`'s first line. A backend whose `content` prints the body alone, with a blank line in its first paragraph, has that paragraph read as the title, and no check catches it.
- Why it matters: a custom backend author reads the skill and the records, and can build a `content` that makes an `attach` send a truncated body.
- Suggested response: add the `content` shape to FR-013 and to the level-3 record's Consequences, and to C14.
- Corroborated by: adversarial implementation

### PR-030: No case gives `edit --attach` a failing `attach` (carries TR-013)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md §FR-008`; `data-model.md` closing `edit --attach` line; `test-plan.md §Cases C15, C27`; `testing-review.md` TR-013
- Finding: TR-013. C15 covers only the success order of `edit` then `attach`, and C27 starts after a successful `create`.
- Why it matters: an implementation that prints the id and the `retry:` line only on the `create` path passes every planned case.
- Suggested response: add an `edit --attach` run whose `attach` exits 1 to C15 or C27, asserting `failed`, the given id, and the `retry:` line.
- Corroborated by: testing review

### PR-031: `issue attach` with no `--body-file` can't run its drawing check before a backend call

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence: `spec.md §FR-003`; `plan.md §Implementation notes` 1 and 2; `data-model.md §Order of a create --attach` (the `issue attach` paragraph); `test-plan.md §Cases C21`
- Finding: FR-003 and note 2 run `check_drawing` before any backend call, and `check_drawing` needs the body to count references. With no `--body-file`, the body comes from `content`, so one backend call runs first. The artifacts don't say that this read is allowed before the check, or that `preflight` still runs first.
- Why it matters: it is a read, so nothing is written, but an implementer has to guess the order, and a test for "no backend call" would fail on this path.
- Suggested response: state that `preflight` runs first, then `content`, then `check_drawing`, and that FR-003's "any backend call" means any write.
- Corroborated by: adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | `_tracker.py` changes | covered |
| FR-002 | `cli.py`, `_attach.py`, notes 3, 6 | covered; PR-031 on order |
| FR-003 | note 1, `check_drawing` | covered; PR-031 |
| FR-004 | note 2, `preflight` | covered; PR-025 on R7 |
| FR-005 | notes 1, 2 | covered |
| FR-006 | note 3, data-model | covered; C31 |
| FR-007 | note 3 | covered; C27 |
| FR-008 | notes 4, 6 | covered; PR-028, PR-030 |
| FR-009 | `cli.py` | covered; C20 |
| FR-010 | note 5 | covered |
| FR-011 | `github.json` | covered; C13 |
| FR-012 | skills | covered; C3 |
| FR-013 | note 8, `scaffold-tracker` | PR-029 |
| FR-014 | `cli.py`, contract rule 1 | covered; C26 |
| FR-015 | `cli.py`, contract rules 2 to 4 | covered; C26 |
| FR-016 | `check_drawing` | covered; C24 |
| SC-001 to SC-004 | test plan C1, C6, C2, C3 | covered |

## Assumptions challenged

- Every backend's `content` prints a blank line between the title and the body. Only the GitHub config is known to (PR-029).
- A failed write's first stdout line is a reference. Only the GitHub script is known to print one there (PR-028).
- `check_drawing` runs before every backend call. It can't on the path that reads the body through `content` (PR-031).

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The plan runs every drawing check and the verb preflight before any write, and names `unsupported` as a refusal where other missing verbs give a notice and exit 0.
- `research.md` R2, R3, and R8 to R11 each record what was observed or why a choice was made, and cite the earlier finding they answer.
- The retry line carries the item's id and the body file, so a second `create` isn't needed after an attach failure.
- The temporary body file is written with mode 0600, removed in a `finally`, and checked by C29.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
