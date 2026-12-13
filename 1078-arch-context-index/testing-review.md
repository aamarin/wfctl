# Testing review: Test plan: Session start prints an index of the records

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 37cea87d4e45796370b65b41411dbb039fe32b46 | test plan |
| design.md | b8920c0744a4480ade5300cf10b6ad04777295e2 | design |
| spec.md | a56d443a4d525dab2263baaafd9195bf8419892c | requirements |
| plan.md | ce9e658866686df8b279d3810f48a6e108c6425b | plan |
| research.md | ef5448641071b883809c70fc267cfb2b5a8e0842 | research |
| data-model.md | f39f6f20d1f8b20486fe3e7916ca336d62c0f8bb | data model |
| quickstart.md | 42478db3478c21636ea15295a15646810366e521 | quickstart |
| contracts/arch-context-index.md | 9f9abd95580892b7ea072d333482f0722a76109a | contract |
| issue #1078 | b76500b0ebf82c7c0e3cfcde6d62c74e02f0d1ad | issue |
| docs/architecture/session-start-loads-record-index.md | 614790a091c35bac9baaeb5aa4179e8a6a648693 | record |
| docs/architecture/branch-contexts-select-records.md | 06dd5c4d9c75c78add625ea1a7ec738b5b37c17c | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity in the plan's `Inputs` table matches the file on disk.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of ae659a4a223c9a9fff08e7a63d490c914080bc4c
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: Test levels, policy rule for `wfctl/agents/`; P11
- Evidence: the earlier run found no case that was the `install-skills` walkthrough of `start-session` step 2. test-plan.md now has O17 (FR-010 and the testing policy) and C13, which runs `uv run wfctl install-skills --agent claude`, reads step 2 of the installed skill, runs the command it names, and checks each line the step says about the output. P11 cites C13, and `Completion criteria` names C10 - C13.
- Why it matters: the policy's required exercise now has a case to record under `Implementation`.
- Response: fixed by O17 and C13. The cross-references for the pair agree in both directions.

### TR-002 · MAJOR · open

- About: O6, O4; the spec's Clarifications
- Evidence: spec.md Clarifications say entries print "in the order the default form prints them", and FR-004 repeats it. test-plan.md § Cases C3 compares "the slugs", as sets, and no obligation covers order.
- Why it matters: an index that groups or sorts entries differently passes every case while the agent reads records in an order the clarification ruled out.
- Response: add an obligation for order within each group, and make a case assert the slug sequence, with at least two records in each group.

### TR-003 · MAJOR · open

- About: O2, C1
- Evidence: contract arch-context-index.md and FR-004 fix the entry as `<slug> (<context>, <context>)` with the title on the next line, indented. test-plan.md O2 says only that the entry has "its slug, its contexts, and its title", and C1 names no exact shape.
- Why it matters: a test that checks for the substrings passes a different layout, such as a title on the same line or contexts without parentheses.
- Response: state the exact entry text in O2's outcome and have C1 assert it, including a record governing two contexts.

### TR-004 · MAJOR · open

- About: spec edge case "no accepted records"
- Evidence: spec.md Edge Cases: "If there are no accepted records, `--index` prints today's `no accepted decisions` text." No obligation or case in test-plan.md mentions it. C7's `test_arch_context_empty_root_is_not_an_error` runs the default form only.
- Why it matters: `--index` could crash or print an empty lead line on an empty record set without any case failing.
- Response: add an obligation and a case that runs `--index` on an empty root and on a root where the branch's contexts leave no records.

### TR-005 · MAJOR · open

- About: O3, C2, FR-003
- Evidence: FR-003 says a record binds every change when its `governs` "names something that isn't on the domain page". test-plan.md C2 covers a record naming an unknown context. No case has a `governs` field naming one listed context and one unknown, or an empty `governs:` value.
- Why it matters: an implementation that tests "any name is listed" rather than "every name is listed" passes C1 and C2, and would hide a record behind an index entry.
- Response: extend C2, or add a case, with a mixed `governs` field and an empty one, each with its expected group stated in O3.

### TR-006 · MAJOR · open

- About: O13, C11
- Evidence: spec.md SC-001 sets "about 14,000 or fewer" characters from "about 28,500". test-plan.md O13 says only that output "is measured before and after", and the completion criteria ask only that the walkthrough "ran".
- Why it matters: the saving the issue asks for could be missed and the walkthrough would still count as done.
- Response: state SC-001's threshold in O13's outcome and in the completion criteria, so the recorded measurement is compared against it.

### TR-007 · MINOR · open

- About: P1
- Evidence: test-plan.md § Failure families P1 says "No other check here matches text", yet C5 matches the lead line text and C1 matches entry text.
- Why it matters: a reader would skip the question of whether those checks accept alternate wordings, such as the second lead line's reference to the command that prints a decision.
- Response: name C5 and say how it matches the lead lines, exact text or the command name.

### TR-008 · MINOR · open

- About: O7, C6, Assumptions
- Evidence: test-plan.md § Assumptions say the title is the first `# ` heading "outside a fence". C6 covers a record with no heading only.
- Why it matters: a `# ` line inside a code block would be printed as a title without any case failing.
- Response: add a record to C6 whose only `# ` line sits inside a fence, expecting the no-title entry.

### TR-009 · MAJOR · open

- About: plan.md § How the entries print; P10
- Evidence: plan.md now says "every value from a record, its slug, contexts, and title, goes through rich's `escape`" and that the second lead line "prints with `soft_wrap=True` as one line". test-plan.md has no obligation or case for either. C1, C5 and C6 use plain values, and P10 names only a missing title and `split_list`.
- Why it matters: an implementation that escapes only the slug, or lets rich wrap the lead line, passes every case, and a title such as `[draft] rules` would print with its brackets read as markup and dropped.
- Response: add an obligation and a case with a record whose title and context contain square brackets, expecting them printed literally, and one that asserts the second lead line prints as one line at a narrow terminal width. Pin `NO_COLOR`.

## Disagreements

None.
