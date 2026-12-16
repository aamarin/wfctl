# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | ce9e658866686df8b279d3810f48a6e108c6425b | technical strategy |
| plan-review.plan.md | 0919957b8bb66286c8a530f5780bfdbcbe44dd89 | plan copy, base |
| spec.md | a56d443a4d525dab2263baaafd9195bf8419892c | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | b8920c0744a4480ade5300cf10b6ad04777295e2 | design-record index |
| research.md | ef5448641071b883809c70fc267cfb2b5a8e0842 | planning evidence |
| data-model.md | f39f6f20d1f8b20486fe3e7916ca336d62c0f8bb | planning evidence |
| quickstart.md | 42478db3478c21636ea15295a15646810366e521 | planning evidence |
| contracts/arch-context-index.md | 9f9abd95580892b7ea072d333482f0722a76109a | planning evidence |
| test-plan.md | eb7c9235ca1068800d9aa99c9ff16cd84d693a14 | test plan |
| testing-review.md | d041b4e4aa6894ce5eea8cdec9a815c46799cc09 | testing review |
| docs/architecture/session-start-loads-record-index.md | 614790a091c35bac9baaeb5aa4179e8a6a648693 | design record (level 2) |
| docs/architecture/branch-contexts-select-records.md | 06dd5c4d9c75c78add625ea1a7ec738b5b37c17c | design record (level 2, binds `select`) |

## Review scope

- Re-review. An earlier report and a plan copy exist, and the copy's identity
  (0919957b...) equals the `plan.md` identity the earlier report recorded.
- The diff of the copy against `plan.md` adds two paragraphs to `## Structure
  Decision`: where the command reads the name list, and how entries and the
  second lead line print. Both were read together with the parts that refer to
  them: `data-model.md` (`binds_every_change`, `names` None), `contracts/arch-context-index.md`
  (lead lines), `spec.md` FR-006 and FR-008, and the `--all` path in
  `wfctl/cli.py`.
- Inputs whose identity differs from the earlier report: `test-plan.md` and
  `testing-review.md`. Both were re-read in full and `plan.md` was reviewed
  against them. `spec.md`, `design.md`, the planning artifacts, and both
  records match.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification.
- Conditional lenses: security and reliability did not apply. The feature reads
  local record files and prints text, and crosses no trust boundary, adds no
  gate, and writes no state.
- Constitution: `.specify/memory/constitution.md` is absent.
- Design records: `design.md` lists no level-3 records. The level-2 record is
  `session-start-loads-record-index.md`; `branch-contexts-select-records.md` is
  read because the plan changes the predicate it governs.
- Testing review: each open `TR` finding in `testing-review.md` is carried
  below at the priority the testing reviewer gave it. A carried finding whose
  `TR` finding is now fixed is marked fixed.
- Reviewers: the lenses above, run in sequence by one agent.

## Summary

BLOCKER: 0
MAJOR: 6
MINOR: 3

Three earlier findings are now fixed: PR-001 (its `TR-001` is fixed by O17 and
C13), PR-009 and PR-011 (the two new `plan.md` paragraphs). One new finding,
PR-012, is carried from TR-009, which the testing review raised against those
same two paragraphs: the test plan has no case for the escaping or the
one-line lead line the plan now states. No BLOCKER findings identified in this
review. The open themes are test-plan gaps (order, exact entry shape, the
empty-set edge case, mixed `governs`, the SC-001 threshold, escaping), plus the
SC-001 measurement basis.

## Findings

### PR-001: No case exercises the installed `start-session` step 2

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-001 is `fixed`: `test-plan.md` now has O17 and C13, which runs `uv run wfctl install-skills --agent claude`, reads step 2 of the installed skill, and runs the command it names
  - `test-plan.md` P11 cites C13 and the completion criteria name C10 - C13
- Finding: Carried from TR-001, now fixed.
- Why it matters: the testing policy's required exercise for a change under `wfctl/agents/` has a case to record.
- Suggested response: None.
- Corroborated by: testing review

### PR-002: Order of entries within each group has no obligation or case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md § Clarifications` and `FR-004`: entries print in the order the default form prints them
  - `test-plan.md § Cases` C3 compares slugs as sets
  - `testing-review.md` TR-002
- Finding: Carried from TR-002. No case asserts the slug sequence.
- Why it matters: an index that sorts or groups differently passes every case while the order the clarification fixed is lost.
- Suggested response: Add an obligation for order within each group, and a case that asserts the slug sequence with at least two records in each group.
- Corroborated by: testing review

### PR-003: O2 and C1 don't pin the entry's exact shape

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/arch-context-index.md § Output with --index` and `spec.md FR-004`: `<slug> (<context>, <context>)` with the title on the next line, indented
  - `test-plan.md` O2 says only "its slug, its contexts, and its title"
  - `testing-review.md` TR-003
- Finding: Carried from TR-003.
- Why it matters: a substring check passes a title on the same line or contexts without parentheses.
- Suggested response: State the exact entry text in O2's outcome and have C1 assert it, with a record governing two contexts.
- Corroborated by: testing review

### PR-004: The "no accepted records" edge case has no case for `--index`

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md § Edge Cases`: `--index` prints today's `no accepted decisions` text
  - `test-plan.md` C7 runs the default form only
  - `testing-review.md` TR-004
- Finding: Carried from TR-004.
- Why it matters: `--index` could crash or print a lead line over an empty set with no case failing.
- Suggested response: Add an obligation and a case that runs `--index` on an empty root and on a root where the branch's contexts leave no records.
- Corroborated by: testing review

### PR-005: A mixed or empty `governs` field has no case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md FR-003`: a record binds every change when its `governs` names something not on the domain page
  - `test-plan.md` C2 covers a record naming one unknown context only
  - `testing-review.md` TR-005
- Finding: Carried from TR-005.
- Why it matters: a predicate that tests "any name is listed" instead of "every name is listed" passes C1 and C2 and hides a record behind an entry.
- Suggested response: Extend C2, or add a case, with a mixed `governs` field and an empty one, each with its expected group stated in O3.
- Corroborated by: testing review

### PR-006: O13 states no threshold from SC-001

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md SC-001`: "about 14,000 or fewer" from "about 28,500"
  - `test-plan.md` O13 and the completion criteria say the walkthrough "ran"
  - `testing-review.md` TR-006
- Finding: Carried from TR-006.
- Why it matters: the saving the issue asks for could be missed and the walkthrough would still count as done.
- Suggested response: State SC-001's threshold in O13's outcome and in the completion criteria.
- Corroborated by: testing review

### PR-007: P1 says no other check matches text, but C5 and C1 do

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Failure families` P1; cases C1 and C5
  - `testing-review.md` TR-007
- Finding: Carried from TR-007.
- Why it matters: a reader skips the question of whether C5 and C1 accept alternate wordings.
- Suggested response: Name C5 and say whether it matches the lead lines exactly or by the command name.
- Corroborated by: testing review

### PR-008: A `# ` line inside a fence has no case

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Assumptions` and C6
  - `plan.md § Structure Decision`: the title reads the body with `_unfenced`
  - `testing-review.md` TR-008
- Finding: Carried from TR-008.
- Why it matters: a `# ` line in a code block would print as a title with no case failing.
- Suggested response: Add a record to C6 whose only `# ` line sits inside a fence, expecting the no-title entry.
- Corroborated by: testing review

### PR-009: The plan doesn't say where the CLI gets the name list

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Structure Decision`, "Where the command reads the name list": `arch_context_cmd` calls `_arch.names(root)` itself and passes the result to `binds_every_change`, not taking names from the selection, since `--all` selects with no names and `Selection` doesn't carry them
  - This matches `wfctl/cli.py arch_context_cmd` (`_arch.select(None, None, ...)` under `--all`) and `data-model.md` (`names` None)
- Finding: The earlier gap is closed. The new paragraph names the call and the reason, and agrees with `design.md § --index --all`, so `--index --all` splits every accepted record.
- Why it matters: the implementer no longer has to guess the source.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-010: The SC-001 target leaves 250 characters of margin and omits the lead lines

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md § Measurements`: 13,744 characters with `--index` and no `design.md`, "record entries only"
  - `plan.md § Technical Context` Performance Goals and `spec.md SC-001`: 14,000 or fewer; both unchanged since the earlier review
  - `contracts/arch-context-index.md`: two lead lines, about 220 characters, print in addition
- Finding: The measurement comes from a prototype that excludes the lead lines, and the target doesn't say whether it counts them or the header and `Views` block. With the lead lines added, the figure sits within a few dozen characters of the limit.
- Why it matters: the measurement walkthrough can fail the target on a formatting difference, and nothing says which count the target means.
- Suggested response: State in `spec.md SC-001` and `plan.md` what the 14,000 counts, or measure the real output and set the target from it.
- Corroborated by: single reviewer

### PR-011: The plan doesn't fix the lead line's wrapping or markup escaping

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Structure Decision`, "How the entries print": every record value (slug, contexts, title) goes through `escape`, and the second lead line prints with `soft_wrap=True` as one line, so the text stays as the spec's Clarifications give it
  - `wfctl/cli.py arch_context_cmd` already escapes the slug and prints footer lines the same way
- Finding: The earlier gap is closed. The contract's three-line layout of the second lead line is a display of one sentence, which the plan now says.
- Why it matters: a bracketed title or context can no longer be read as markup by the plan's own account.
- Suggested response: None. Its test coverage is PR-012.
- Corroborated by: single reviewer

### PR-012: No case for escaping or the one-line second lead line

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md § Structure Decision`, "How the entries print"
  - `test-plan.md`: C1, C5 and C6 use plain values, and P10 names only a missing title and `split_list`
  - `testing-review.md` TR-009
- Finding: Carried from TR-009. An implementation that escapes only the slug, or lets rich wrap the lead line, passes every case.
- Why it matters: a title such as `[draft] rules` would print with its brackets read as markup and dropped.
- Suggested response: Add an obligation and a case with a record whose title and context contain square brackets, expecting them printed literally, and one that asserts the second lead line prints as one line at a narrow terminal width. Pin `NO_COLOR`.
- Corroborated by: testing review

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md § Summary, § Source Code (cli.py) | covered |
| FR-002 | plan.md § Summary; § Structure Decision, name list | covered |
| FR-003 | plan.md § Structure Decision (predicate) | covered; PR-005 for test cases |
| FR-004 | plan.md § Summary (title function); contract | covered; PR-002, PR-003 |
| FR-005 | plan.md § Constitution Check (predicate replaces the inline test) | covered; test C8 |
| FR-006 | contract § Output with --index; plan.md § Structure Decision, entry printing | covered; PR-012 for test cases |
| FR-007 | plan.md § Structure Decision (rendering stays in the command) | covered |
| FR-008 | research.md, data-model.md; plan.md § Structure Decision, name list | covered |
| FR-009 | plan.md § Constraints | covered |
| FR-010 | plan.md § Source Code (SKILL.md step 2, rationale.md) | covered; test-plan O17 and C13 |
| FR-011 | plan.md § Source Code (docs/reference.md) | covered |
| SC-001 | plan.md § Performance Goals | PR-006, PR-010 |
| SC-002 | test-plan C3 | covered |
| SC-003 | test-plan C10 | covered |

## Assumptions challenged

- The title is the first `# ` heading outside a fence on every record. Stated in
  `spec.md § Assumptions` and checked only by C6 (PR-008).
- The two-line entry is enough for an agent to tell whether a record applies.
  `design.md` marks it unvalidated, and C10 is the walkthrough that tests it.
- Reading the domain page twice (once in `select`, once in the command) gives
  the same name list. The plan accepts one extra small file read, and nothing
  writes the page between the two reads inside one command run.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The default form stays byte-identical (FR-009), so the 20 files that read
  decisions from it need no edit and a missed one can't fail silently.
- One predicate function replaces the inline test in `select`, so the CLI's
  split and `select`'s choice can't drift. This follows
  `branch-contexts-select-records.md`'s rule that wfctl prints when it can't tell.
- The plan keeps `start-session` edits to step 2 and leaves the report,
  end-session, `code-review`, and `testing-review` to #434, #354, and #1167.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
