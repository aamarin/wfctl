# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | bfe41cad3381e8992910272a44795b7bb4b43ad2 | technical strategy |
| spec.md | 33ab26159721ff5191e5388144c82f7dd2ae5af7 | requirements |
| design.md | 5b8aada5e262a96b147f28f9e90f787a5c2df543 | design-record index |
| research.md | a9d2521bf4cd80ee5f504f984581dca627a5f618 | planning evidence |
| data-model.md | ff50a0f0b24f9e9a4ee757cdeded3d25f543b3dc | data model |
| contracts/question-hold.md | a00ef59ef6d96dccbd1d3ba9ff76e724484ace85 | contract |
| quickstart.md | 39c14448e675e3bf9af35d56d59e965b9098bf54 | planning evidence |
| test-plan.md | b731515ea3c8cb8c929a52627cf27223b3cc20f8 | test plan |
| testing-review.md | 945c57141096e533ee8bcd1e30f20cce71fe8574 | testing review |
| docs/architecture/question-holds-unattended-run.md | cf1ba309986401ce3320aa9bc4b4a9a20fa150c6 | architecture record |
| docs/architecture/design/1104-prompt-event-marks-replies.md | a8a8510681f69df7999910f5781c960b2516c6b6 | design record |
| docs/architecture/autonomous-run-stop-condition.md | c3e26b2b1e8113f4f515145d37555af833477ce1 | architecture record |
| docs/architecture/stop-hook-continues-autonomous-run.md | 48c5fe64cb6fb4b70e14654fc7a4abd2f655f59f | architecture record |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | bfe41cad3381e8992910272a44795b7bb4b43ad2 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability applied, since the feature writes
  the agent's own text to a terminal and a log, and the hold decides whether an
  unattended run goes on
- Changed since the earlier report: `test-plan.md` (O24, C20, C25, and
  § Assessment) and `testing-review.md`. Both were read in full, and the whole
  plan was reviewed against them. `plan.md` matches the plan copy byte for byte,
  and every other input matches the earlier report
- Existing code inspected: the two installed skills the plan edits, to confirm
  that neither has the phrasing rule today. No other code was read again, since
  the plan's claims about it didn't change
- Checks run: a throwaway copy of the Design 1 code-removal step and markdown-it,
  both on the new C25 messages and on three C7 spans
- Reviewers: the lenses above, run in sequence by one agent. The testing review
  ran first

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 0

No BLOCKER findings identified in this review. PR-001 to PR-023 are fixed, and
this review found nothing new. PR-022 and PR-023 were the last two open findings,
and the revised C20, C25, and O24 fix both.

## Findings

### PR-001: `start-session` is never told to phrase a request as a question

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - Now: `plan.md` § Design 6, items 1 and 2: step 5 of `speckit-orchestrate` opens with the phrasing rule, and the "On every route" list in `start-session` gets the same rule
  - Earlier: `spec.md` FR-014: the `speckit-orchestrate` and `start-session` skills "MUST tell the agent to phrase a request to the user as a question, and to wait while one is open"
  - Earlier: `plan.md` § Design 6, item 2: the `start-session` edit covers only holding an open question
  - Earlier: `plan.md` § Design 6, item 1: the phrasing instruction goes "in the `attention` branch" of `speckit-orchestrate`
  - Earlier: `.agents/skills/speckit-orchestrate/SKILL.md` step 5: the agent reaches that branch only when `attention` is not `null`
  - Earlier: `.agents/skills/start-session/SKILL.md` step 8: tells the agent to ask in several places, and never mentions a question mark
- Finding: The plan gives the phrasing instruction to one of the two skills FR-014 names. In that skill, the agent reads it only after a hold already exists.
- Why it matters: wfctl misses a request with no question mark, and this instruction is the only thing the design has against that. An agent that ends with "Ready for a review slot." has no hold yet, so it never reads the instruction, and the hook sends it on.
- Suggested response: Fixed by the revised Design 6, which puts the rule in both skills, outside the `attention` branch. PR-023 covers the check for it.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-002: An agent that quotes the open question records it as a new one

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - Now: `plan.md` § Design 2, step 2: writes nothing when the new text contains the open question. Run in a throwaway copy of the rule, both quotes from the earlier report now match the open question
  - Earlier: `plan.md` § Design 2, step 2: appends a `question` event when the text "differs from `open_question(state_dir, branch)`"
  - Earlier: `plan.md` § Design 1, step 5: the text starts after `.`, `!`, or `?` followed by a space, or after a blank line, so a colon doesn't start a new sentence
  - Earlier: `plan.md` § Design 6: both skills tell the agent to put the open question to the user again
  - Earlier: `spec.md` FR-006: the hook "MUST show a question at most once, on the stop that records it"
  - Earlier: A throwaway copy of the Design 1 rule, run on "Still holding on the same question: Should I push `7-farewell`?", returned that whole sentence, which differs from the open question. Run on a message quoting the status line, it returned `Status shows waiting for a reply: "Should I push ...`
- Finding: The comparison recognizes a repeat only when the extracted sentence is identical. If the agent adds a few words before the question, or quotes the line `wfctl status` prints, the stop logs a new question and the hook prints it again. The recorded text then holds the earlier text, and a second quote nests it again.
- Why it matters: The plan tells the agent to repeat the question, so this is the expected input after a restart. The user sees the same question again at each stop, which is what #1104 reports. The 200-character limit then starts cutting off the question, since the added words come first.
- Suggested response: Fixed by the revised Design 2. A reworded question updates the log and status, and the hook stays quiet. C28 covers each form.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-003: A second conversation on the branch can open or close the run's question

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - Now: `plan.md` § Risks, item 4: states the limit and why matching by session was not used
  - Earlier: `plan.md` § Design 2: records the question "before the checks for running subagents, the restart threshold, and who started the turn", and so before the check for another conversation
  - Earlier: `wfctl/session/_auto_continue.py`, `_decide`: lets a stop through when `session_holder` is `other`
  - Earlier: `data-model.md` § States: any `prompt` with `reply: true` on the same branch closes the question
  - Earlier: `spec.md` § Edge Cases: covers another agent typing into the pane, and not a second conversation in the same worktree
- Finding: Questions and replies are matched by branch only. A question asked in a side conversation holds the main run, and an ordinary message typed there closes the main run's question.
- Why it matters: After a restart, the new session would see no open question and could go past the decision. It needs two conversations in one worktree, so it should be rare, but none of the artifacts mentions it.
- Suggested response: Fixed by the new risk, which accepts the limit.
- Corroborated by: adversarial implementation, security and reliability

### PR-004: The plan doesn't keep the status line on one line

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - Now: `plan.md` § Design 5, item 1: prints with `soft_wrap=True`. At 80 columns, a long escaped question printed on one line with it and on three without it
  - Earlier: `spec.md` FR-008: the question "MUST be shown on one line of at most 200 characters"
  - Earlier: `plan.md` § Design 5, item 1: prints the detail "on its own line" through `escape`, and doesn't mention wrapping
  - Earlier: `wfctl/cli.py`, the sub-step rows in `status`: pass `soft_wrap=True`, because a wrapped line "reads as a new row"
  - Earlier: Printing a 177-character question through a rich console 80 columns wide gave three lines
- Finding: rich wraps a long line at the console width unless the call turns it off.
- Why it matters: A long question breaks FR-008 in plain `wfctl status`, and a test that looks for the full text fails at 80 columns.
- Suggested response: Fixed by the revised Design 5, and C12, which uses a question longer than 80 characters.
- Corroborated by: requirements and traceability

### PR-005: Cutting a long sentence can remove the question

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - Now: `plan.md` § Design 1, step 6: keeps the last 199 characters and puts an ellipsis first. Run on a long list, the rule returned 200 characters ending in "Which one do you want?"
  - Earlier: `plan.md` § Design 1, step 5: only `.`, `!`, or `?` followed by a space, or a blank line, starts a new sentence
  - Earlier: `plan.md` § Design 1, step 6: cuts a longer text "to 199 and add an ellipsis", which keeps the start
  - Earlier: The same throwaway copy, run on four list items with no full stop and then "Which one do you want?" on the next line, returned 200 characters that don't contain the question
- Finding: A single line break doesn't start a new sentence. If a list or a heading comes right before the question, the text starts there, and the cut removes the end, where the question is.
- Why it matters: The run still stops, but the hook and status show text that asks nothing. After a restart, the new session has only that text to work from.
- Suggested response: Fixed by the revised Design 1, and C10, which covers a long list.
- Corroborated by: adversarial implementation

### PR-006: A question with markup can crash `wfctl log`

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - Now: `plan.md` § Design 5, item 3: `log_cmd` passes the fields through `escape`. § Rollout now names `wfctl log` as the exception
  - Earlier: `wfctl/cli.py`, `log_cmd`: prints every field of every event with `console.print`, and doesn't call `escape`
  - Earlier: `plan.md` § Design 5: escapes the text in `status` only
  - Earlier: `plan.md` § Rollout: says older readers skip the extra lines
  - Earlier: Printing "Close the [/b] tag?" through rich without `escape` raises `MarkupError`
- Finding: The new `question` event puts the agent's own words into a log that another command prints without escaping. `wfctl log` doesn't skip events it doesn't know, so the Rollout claim doesn't hold for it.
- Why it matters: The log is append-only, so one such question stops `wfctl log` partway on that branch from then on.
- Suggested response: Fixed by the revised Design 5 and Rollout, and C30.
- Corroborated by: adversarial implementation, security and reliability

### PR-007: TR-001, No case repeats the open question

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` O27 and C28: the same question, two quotes of it, and a reworded one each print nothing and send nothing on, and only the reworded one adds an event
  - Earlier: test-plan.md § Obligations O2 covers "a later stop that asks nothing". C18 asks two different questions. spec.md FR-006 says the hook "MUST show a question at most once, on the stop that records it", and contracts/question-hold.md says a stop that "repeats the open question, while one is open" writes nothing and prints nothing. Issue #1104 reports that "the agent re-posted the question each time".
  - Earlier: `testing-review.md` TR-001, about O2, C6, C18
- Finding: Carried from TR-001. No case repeats the open question.
- Why it matters: Code that logs and prints every question passes every case in the plan. The user would then see the same question at each stop, which is what the issue reports. plan.md also has `speckit-orchestrate` tell the agent to repeat its question once, so a repeat is an expected input.
- Suggested response: Fixed by C28. TR-001 is fixed.
- Corroborated by: testing review; PR-002 covers a repeat that isn't word for word

### PR-008: TR-002, C9 doesn't show that an ordinary reply alone closes the question

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C9: goes through `wfctl hook user-prompt`, checks that an ordinary message alone closes the question, and checks that a later pipeline turn is sent on
  - Earlier: test-plan.md § Cases C9 says "a user's message, then a pipeline command, clears the question". O6 also promises that "the next pipeline turn is sent on", but C9 is placed in tests/test_status_attention.py and its text checks only that the question clears. C9 doesn't say that its prompts go through the prompt hook, while C19 does. spec.md FR-004 says "An ordinary message or a pipeline command MUST close the question".
  - Earlier: `testing-review.md` TR-002, about O6, C9
- Finding: Carried from TR-002. C9 doesn't show that an ordinary reply alone closes the question.
- Why it matters: The pipeline command closes the question either way, so code that ignores an ordinary message passes the first half of C9. If C9 writes its own `prompt` events, the hook and the reader can also disagree on `reply` or `branch` with every test green. C19 can't catch that, since it expects the question to stay open. A question would then never close.
- Suggested response: Fixed by the revised C9. TR-002 is fixed.
- Corroborated by: testing review

### PR-009: TR-003, C13 and C17 pass when the new code crashes

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C13 and C17: each bad message is sent on, malformed events leave the hold unchanged, and C17 checks that nothing prints
  - Earlier: test-plan.md § Cases C13 checks that bad input exits 0, and C17 checks that the stop is let through. In wfctl/session/_auto_continue.py, `run_hook` already catches every exception from `_decide` and returns "Stopped: the auto-continue hook failed", and `hook_main` always returns 0. spec.md § Edge Cases says a missing or unreadable message is treated "as asking nothing". data-model.md says an event with a wrong `branch`, a `text` that isn't a string, or a `reply` that isn't `true` "changes nothing", and C13 covers only a malformed `question` event.
  - Earlier: `testing-review.md` TR-003, about O12, O16, C13, C17
- Finding: Carried from TR-003. C13 and C17 pass when the new code crashes.
- Why it matters: A `TypeError` on a null message exits 0 and lets the stop through, so both cases pass while the run stops with nobody asked anything.
- Suggested response: Fixed by the revised C13 and C17. TR-003 is fixed.
- Corroborated by: testing review

### PR-010: TR-004, C14 can pass on an empty log

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C14: a question logged under auto-approve is reported, and stops being reported once auto-approve is turned off
  - Earlier: test-plan.md § Cases C14 says "with auto-approve off, nothing is logged and status reports no hold". spec.md FR-011 sets two rules: wfctl must not "record a question or report a hold from one".
  - Earlier: `testing-review.md` TR-004, about O13, C14
- Finding: Carried from TR-004. C14 can pass on an empty log.
- Why it matters: With nothing logged, status has no question to report, so the second check passes whether or not `_approval` reads the question under its `granted` check. A question asked before the user turned auto-approve off would still show as a hold.
- Suggested response: Fixed by the revised C14. TR-004 is fixed.
- Corroborated by: testing review

### PR-011: TR-005, No case covers `wfctl status --session`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` O11 and C12: both name `status --session`
  - Earlier: test-plan.md § Obligations O11 cites SC-005 and covers only "Plain `wfctl status`". SC-005 says the question appears "in the first `wfctl status` the new session runs". The `start-session` skill runs `wfctl status --session` (.agents/skills/start-session/SKILL.md line 60), and contracts/question-hold.md says "The `--session` form prints it too".
  - Earlier: `testing-review.md` TR-005, about O11, C12
- Finding: Carried from TR-005. No case covers `wfctl status --session`.
- Why it matters: The line could be missing from the `--session` output with every case passing. A restarted agent would then miss the open question, which is the failure in User Story 3.
- Suggested response: Fixed by the revised O11 and C12. TR-005 is fixed.
- Corroborated by: testing review

### PR-012: TR-006, No case holds rich markup

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C12: prints a question holding `[bar]` and `[/b]` unchanged
  - Earlier: test-plan.md § Cases C10 and C12 name no question with square brackets. plan.md, Design 5 says "The text goes through `escape`, since an agent's message can hold rich markup".
  - Earlier: `testing-review.md` TR-006, about O11, C12
- Finding: Carried from TR-006. No case holds rich markup.
- Why it matters: Without `escape`, rich prints "Use foo[bar] here?" as "Use foo here?", and "Close the [/b] tag?" raises `MarkupError`. I ran both against the installed rich. Code that leaves out `escape` passes every case, and one such question would crash plain `wfctl status`.
- Suggested response: Fixed by the revised C12. TR-006 is fixed.
- Corroborated by: testing review; both rich results were run again in this review

### PR-013: TR-007, Only one of the two edited skills is exercised

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C20: an agent invokes `speckit-orchestrate` itself with a question open, and an agent that needs something asks with a question mark
  - Earlier: test-plan.md § Obligations O19 says "Both installed skills" tell the agent to phrase a request as a question and to wait. C20 only starts a session with a question open, which exercises `start-session`. testing-policy.md says the author "exercises what changed" for any edit under `wfctl/agents/`.
  - Earlier: `testing-review.md` TR-007, about O19, C20, P11
- Finding: Carried from TR-007. Only one of the two edited skills is exercised.
- Why it matters: Nothing exercises the `speckit-orchestrate` edit, or the instruction to phrase a request as a question. A user who types `/speckit.orchestrate` closes the question, since a pipeline command is a reply. That means the new text applies only when the agent invokes the skill itself, so a simple check would miss it.
- Suggested response: Fixed by the revised C20. TR-007 is fixed, and PR-023 covers the narrower gap that remains.
- Corroborated by: testing review

### PR-014: TR-008, No case covers stray backticks or the other code forms

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `plan.md` § Design 1, step 2: an inline span opens and closes on one line. `test-plan.md` C7 adds the `~~~` fence and double backticks, and C25 adds stray backticks across paragraphs. Run on that message, the rule returned "Should I push?"
  - Earlier: test-plan.md § Failure families P1 cites C5 and C7, which use only a fence, inline code, and a link. C25 adds a URL and an unclosed fence. The P1 test shape asks for alternate forms. plan.md, Design 1 handles a fence that never closes but says nothing about an inline backtick that never closes.
  - Earlier: `testing-review.md` TR-008, about O8, O24, C7, C25, P1
- Finding: Carried from TR-008. No case covers stray backticks or the other code forms.
- Why it matters: A stray backtick in one paragraph can pair with another in a later paragraph, and a question between them is removed as code. This sends the agent past its question, the mistake the record says to avoid: "it stops the run rather than sending the agent past a decision".
- Suggested response: Fixed by the revised Design 1, C7, and C25. TR-008 is fixed, and PR-022 covers an error in the same addition.
- Corroborated by: testing review

### PR-015: TR-009, Nothing covers a compacted conversation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` O3 and C16: check that a question is still open after the conversation is compacted. `plan.md` § Risks, item 5 names the same check
  - Earlier: test-plan.md § Obligations O3 covers only a new session after `/start-session`, and the plan never mentions compaction. spec.md FR-003 requires the question to stay open through "a compacted conversation", and User Story 3, scenario 3 repeats it.
  - Earlier: `testing-review.md` TR-009, about O3
- Finding: Carried from TR-009. Nothing covers a compacted conversation.
- Why it matters: C2 shows part of this, since the question is read from the log within one session. It doesn't show what reaches the prompt hook when a conversation is compacted. Any prompt submitted then, other than the named exceptions, would count as a reply and close the question.
- Suggested response: Fixed by the revised O3 and C16. TR-009 is fixed.
- Corroborated by: testing review

### PR-016: TR-010, C7 is marked as failing first, and it won't

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C7: checks that `asked_question` returns None, which fails until the function exists
  - Earlier: test-plan.md § Cases marks C7 "yes" under `Fails before`. C7 checks that a message with no real question "is sent on", which is what the hook does today. C4 checks the same outcome and is left blank.
  - Earlier: `testing-review.md` TR-010, about C7
- Finding: Carried from TR-010. C7 is marked as failing first, and it won't.
- Why it matters: The completion criterion "each one marked `yes` was seen failing first" can't be met for C7.
- Suggested response: Fixed by the revised C7. TR-010 is fixed.
- Corroborated by: testing review

### PR-017: TR-011, C10 doesn't test the 200-character limit at its edge

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C10: uses questions of 200 and 201 characters
  - Earlier: test-plan.md § Cases C10 uses "a long question". spec.md FR-008 allows at most 200 characters, and plan.md cuts a longer text to 199 and adds an ellipsis.
  - Earlier: `testing-review.md` TR-011, about O9, C10
- Finding: Carried from TR-011. C10 doesn't test the 200-character limit at its edge.
- Why it matters: An off-by-one error, such as cutting a question of exactly 200 characters, would pass.
- Suggested response: Fixed by the revised C10. TR-011 is fixed.
- Corroborated by: testing review

### PR-018: TR-012, C16 leaves out two checks the plan relies on

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C16: names the step that asks nothing and the length comparison with the transcript
  - Earlier: test-plan.md § Assumptions says C16 checks that `last_assistant_message` holds the whole message, and O15 says a step that asks nothing is sent on. C16's text mentions neither. plan.md, Risks 3 says "The live check compares its length with the transcript".
  - Earlier: `testing-review.md` TR-012, about C16, Assumptions
- Finding: Carried from TR-012. C16 leaves out two checks the plan relies on.
- Why it matters: The person running the live check could follow C16 as written and skip both.
- Suggested response: Fixed by the revised C16. TR-012 is fixed.
- Corroborated by: testing review

### PR-019: TR-013, The P9 row cites a case that doesn't cover it

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` P9: cites C3 and C13, and C13 includes a `prompt` event with no `reply`
  - Earlier: test-plan.md § Failure families P9 says C13 covers "`prompt` events from an older wfctl have no `reply` field". C13 lists only messages and a malformed `question` event. The committed C3 does write a `prompt` event with no `reply`.
  - Earlier: `testing-review.md` TR-013, about P9, C13
- Finding: Carried from TR-013. The P9 row cites a case that doesn't cover it.
- Why it matters: The row points at a case that doesn't guard against the failure, and a later edit to C3 could remove the only one that does.
- Suggested response: Fixed by the revised P9 row and C13. TR-013 is fixed.
- Corroborated by: testing review

### PR-020: TR-014, No case ranks the question below the other approvals

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` O14 and C29: a review-cap approval is reported when a question is open too
  - Earlier: test-plan.md § Obligations O14 covers only a block. contracts/question-hold.md gives the order as "a host refusal, the step's own approval, a record the agent can't accept, an outstanding clarify row, the open question".
  - Earlier: `testing-review.md` TR-014, about O14, C15
- Finding: Carried from TR-014. No case ranks the question below the other approvals.
- Why it matters: Code that reads the question before the other approvals would pass, and the question would hide a sign-off the user also owes.
- Suggested response: Fixed by the new C29. TR-014 is fixed.
- Corroborated by: testing review

### PR-021: TR-015, The test plan's `Inputs` table leaves out two records

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` § Inputs: lists both records, and both identities match the files
  - Earlier: test-plan.md § Inputs doesn't list docs/architecture/design/1104-prompt-event-marks-replies.md, and O5 cites its Decision. That record is still `proposed`. The table also leaves out docs/architecture/question-holds-unattended-run.md, which defines a question and a reply.
  - Earlier: `testing-review.md` TR-015, about Inputs, O5
- Finding: Carried from TR-015. The test plan's `Inputs` table leaves out two records.
- Why it matters: If either record changes, the plan's identities still match, so nothing shows that the plan is out of date.
- Suggested response: Fixed by the revised table. TR-015 is fixed.
- Corroborated by: testing review

### PR-022: TR-016, C25 expects a question inside inline code to count

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C25: uses "a question on a line with one unpaired backtick" and "a question between two paragraphs that each hold a stray backtick". O24 names the stray backtick
  - Now: `plan.md` § Design 1, step 2: keeps all the text on a line with an unpaired run of backticks. The throwaway copy of that step kept the question mark in both messages, and markdown-it parsed both as plain text
  - Now: `test-plan.md` C7: still expects None for a single or double backtick span, and the throwaway copy removed the question mark in each
  - Earlier: `test-plan.md` C25: expected "a question between two stray backticks, on one line and across paragraphs" to be read as a question
  - Earlier: `spec.md` FR-002: counts only a question mark "outside code blocks, inline code, and links"
  - Earlier: markdown-it puts the question in "Press ` first. Should I push? Then press ` again." inside `code_inline`, and the throwaway copy of the rule returned None for it
  - Earlier: `testing-review.md` TR-016, about O24, C25
- Finding: Carried from TR-016. Two backticks on one line form an inline code span, so the one-line half of C25 contradicted FR-002 and the plan.
- Why it matters: Code that followed the plan would have failed C25. To pass it, the implementer had to count some inline code as a question, and a finished step that quotes a question in backticks would then stop the run.
- Suggested response: Fixed by the revised C25 and O24. TR-016 is fixed.
- Corroborated by: testing review, requirements and traceability

### PR-023: TR-017, C20 can pass with the phrasing rule missing from one skill

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now: `test-plan.md` C20: checks that an agent that needs something asks with a question mark "once under each skill", and that "Each installed `SKILL.md` contains the phrasing rule"
  - Now: `plan.md` § Design 6, items 1 and 2: adds the rule to both skills, so C20 checks what the plan builds
  - Earlier: `test-plan.md` C20: "an agent that needs something from the user asks with a question mark", with no skill named
  - Earlier: `test-plan.md` O19: says both installed skills carry the rule
  - Earlier: `spec.md` FR-014 and `plan.md` § Design 6: require the rule in each skill
  - Earlier: `testing-review.md` TR-017, about O19, C20, P11
- Finding: Carried from TR-017. C20 checked the phrasing rule once, for an agent that could be following either skill.
- Why it matters: If the rule was missing from one skill, C20 still passed when the agent followed the other. An agent that then ends with "Ready for a review slot." is sent past its own request.
- Suggested response: Fixed by the revised C20. TR-017 is fixed.
- Corroborated by: testing review
- Repeats: PR-013 (an edited skill is not exercised)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md § Design 1, 2, and 4 | covered |
| FR-002 | plan.md § Design 1 | covered |
| FR-003 | plan.md § Design 3 | covered |
| FR-004 | plan.md § Design 3, and § Design 5 item 2 | covered |
| FR-005 | plan.md § Technical Context, no new command | covered |
| FR-006 | plan.md § Design 2, steps 2 and 3 | covered |
| FR-007 | plan.md § Design 4, and § Design 5 item 1 | covered |
| FR-008 | plan.md § Design 1, steps 4 to 6 | covered |
| FR-009 | plan.md § Design 2 | covered |
| FR-010 | plan.md § Design 3 | covered |
| FR-011 | plan.md § Design 2, and § Design 4 under the `granted` check | covered |
| FR-012 | plan.md § Design 2 | covered |
| FR-013 | plan.md § Design 4 | covered |
| FR-014 | plan.md § Design 6 | covered |
| FR-015 | plan.md § Technical Context | covered |
| FR-016 | plan.md § Design 2 | covered |
| SC-001, SC-003 | plan.md § Order of Work, step 6 | covered |
| SC-002 | plan.md § Design 2 | covered |
| SC-004 | plan.md § Order of Work, step 6 | covered |
| SC-005 | plan.md § Design 5, item 1 | covered |

## Assumptions challenged

- `last_assistant_message` holds the whole message. The plan states this, and
  C16 checks it.
- A subagent's report keeps its opening text. The plan states this in § Risks.
- Claude Code submits no prompt of its own during compaction. The plan states
  this in § Risks, and C16 checks it.
- One conversation works on a branch at a time. § Risks now accepts this limit.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- § Design 2 records the question before the hook's other checks, so a question
  asked just before a restart isn't lost.
- § Design 2 compares by containment, so an agent that quotes its question
  doesn't add an event.
- § Design 3 requires a matching branch on both new events.
- The hook reads the hold from `wfctl status --json` like every other hold, as
  `stop-hook-continues-autonomous-run.md` requires.
- The plan adds no module, command, dependency, or payload key.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
