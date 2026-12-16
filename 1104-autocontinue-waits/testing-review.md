# Testing review: An unanswered question stops an unattended run

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | f45c92fc5c6deba5f1611e0a3667489d3ce0ce51 | test plan |
| design.md | 5b8aada5e262a96b147f28f9e90f787a5c2df543 | design |
| spec.md | 33ab26159721ff5191e5388144c82f7dd2ae5af7 | requirements |
| plan.md | bfe41cad3381e8992910272a44795b7bb4b43ad2 | implementation plan |
| research.md | a9d2521bf4cd80ee5f504f984581dca627a5f618 | research |
| data-model.md | ff50a0f0b24f9e9a4ee757cdeded3d25f543b3dc | data model |
| contracts/question-hold.md | a00ef59ef6d96dccbd1d3ba9ff76e724484ace85 | contract |
| quickstart.md | 39c14448e675e3bf9af35d56d59e965b9098bf54 | manual check steps |
| issue #1104 | cec9bd34130a963436cf41c2e5bd3674fe2293f8 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/question-holds-unattended-run.md | cf1ba309986401ce3320aa9bc4b4a9a20fa150c6 | architecture record |
| docs/architecture/design/1104-prompt-event-marks-replies.md | a8a8510681f69df7999910f5781c960b2516c6b6 | design record |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 0137af80279c06211a68ebb4b62ed1521c51d5e7
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O2, C6, C18
- Evidence: test-plan.md § Obligations O2 covers "a later stop that asks nothing". C18 asks two different questions. spec.md FR-006 says the hook "MUST show a question at most once, on the stop that records it", and contracts/question-hold.md says a stop that "repeats the open question, while one is open" writes nothing and prints nothing. Issue #1104 reports that "the agent re-posted the question each time".
- Why it matters: Code that logs and prints every question passes every case in the plan. The user would then see the same question at each stop, which is what the issue reports. plan.md also has `speckit-orchestrate` tell the agent to repeat its question once, so a repeat is an expected input.
- Response: C28 sends the same question, two quotes of it, and a reworded one, and checks that each prints nothing and sends nothing on. O27 states the outcome, and only the reworded one adds an event.

### TR-002 · MAJOR · fixed

- About: O6, C9
- Evidence: test-plan.md § Cases C9 says "a user's message, then a pipeline command, clears the question". O6 also promises that "the next pipeline turn is sent on", but C9 is placed in tests/test_status_attention.py and its text checks only that the question clears. C9 doesn't say that its prompts go through the prompt hook, while C19 does. spec.md FR-004 says "An ordinary message or a pipeline command MUST close the question".
- Why it matters: The pipeline command closes the question either way, so code that ignores an ordinary message passes the first half of C9. If C9 writes its own `prompt` events, the hook and the reader can also disagree on `reply` or `branch` with every test green. C19 can't catch that, since it expects the question to stay open. A question would then never close.
- Response: C9 submits its prompts through `wfctl hook user-prompt`, checks that an ordinary message alone closes the question, and checks that a later pipeline turn is sent on. The P4 row names C9.

### TR-003 · MAJOR · fixed

- About: O12, O16, C13, C17
- Evidence: test-plan.md § Cases C13 checks that bad input exits 0, and C17 checks that the stop is let through. In wfctl/session/_auto_continue.py, `run_hook` already catches every exception from `_decide` and returns "Stopped: the auto-continue hook failed", and `hook_main` always returns 0. spec.md § Edge Cases says a missing or unreadable message is treated "as asking nothing". data-model.md says an event with a wrong `branch`, a `text` that isn't a string, or a `reply` that isn't `true` "changes nothing", and C13 covers only a malformed `question` event.
- Why it matters: A `TypeError` on a null message exits 0 and lets the stop through, so both cases pass while the run stops with nobody asked anything.
- Response: C13 checks that a null, a number, and a missing message are each sent on, and that a malformed `question` or `prompt` event leaves the hold unchanged. C17 checks that the hook prints nothing.

### TR-004 · MAJOR · fixed

- About: O13, C14
- Evidence: test-plan.md § Cases C14 says "with auto-approve off, nothing is logged and status reports no hold". spec.md FR-011 sets two rules: wfctl must not "record a question or report a hold from one".
- Why it matters: With nothing logged, status has no question to report, so the second check passes whether or not `_approval` reads the question under its `granted` check. A question asked before the user turned auto-approve off would still show as a hold.
- Response: C14 logs a question under auto-approve, checks that status reports it, turns auto-approve off, and checks that the hold is gone.

### TR-005 · MAJOR · fixed

- About: O11, C12
- Evidence: test-plan.md § Obligations O11 cites SC-005 and covers only "Plain `wfctl status`". SC-005 says the question appears "in the first `wfctl status` the new session runs". The `start-session` skill runs `wfctl status --session` (.agents/skills/start-session/SKILL.md line 60), and contracts/question-hold.md says "The `--session` form prints it too".
- Why it matters: The line could be missing from the `--session` output with every case passing. A restarted agent would then miss the open question, which is the failure in User Story 3.
- Response: O11 names `wfctl status --session`, and C12 checks both forms.

### TR-006 · MAJOR · fixed

- About: O11, C12
- Evidence: test-plan.md § Cases C10 and C12 name no question with square brackets. plan.md, Design 5 says "The text goes through `escape`, since an agent's message can hold rich markup".
- Why it matters: Without `escape`, rich prints "Use foo[bar] here?" as "Use foo here?", and "Close the [/b] tag?" raises `MarkupError`. I ran both against the installed rich. Code that leaves out `escape` passes every case, and one such question would crash plain `wfctl status`.
- Response: C12 checks that status prints a question holding `[bar]` and `[/b]` unchanged.

### TR-007 · MAJOR · fixed

- About: O19, C20, P11
- Evidence: test-plan.md § Obligations O19 says "Both installed skills" tell the agent to phrase a request as a question and to wait. C20 only starts a session with a question open, which exercises `start-session`. testing-policy.md says the author "exercises what changed" for any edit under `wfctl/agents/`.
- Why it matters: Nothing exercises the `speckit-orchestrate` edit, or the instruction to phrase a request as a question. A user who types `/speckit.orchestrate` closes the question, since a pipeline command is a reply. That means the new text applies only when the agent invokes the skill itself, so a simple check would miss it.
- Response: C20 now has an agent invoke `speckit-orchestrate` itself with a question open, and has an agent that needs something from the user ask with a question mark. TR-017 covers the narrower gap this leaves.

### TR-008 · MAJOR · fixed

- About: O8, O24, C7, C25, P1
- Evidence: test-plan.md § Failure families P1 cites C5 and C7, which use only a fence, inline code, and a link. C25 adds a URL and an unclosed fence. The P1 test shape asks for alternate forms. plan.md, Design 1 handles a fence that never closes but says nothing about an inline backtick that never closes.
- Why it matters: A stray backtick in one paragraph can pair with another in a later paragraph, and a question between them is removed as code. This sends the agent past its question, the mistake the record says to avoid: "it stops the run rather than sending the agent past a decision".
- Response: C7 adds the `~~~` fence and the double backtick span, and C25 adds a question between stray backticks in two paragraphs. TR-016 covers a problem in the same addition.

### TR-009 · MAJOR · fixed

- About: O3
- Evidence: test-plan.md § Obligations O3 covers only a new session after `/start-session`, and the plan never mentions compaction. spec.md FR-003 requires the question to stay open through "a compacted conversation", and User Story 3, scenario 3 repeats it.
- Why it matters: C2 shows part of this, since the question is read from the log within one session. It doesn't show what reaches the prompt hook when a conversation is compacted. Any prompt submitted then, other than the named exceptions, would count as a reply and close the question.
- Response: O3 names the compacted conversation, and C16 checks that the question is still open after one.

### TR-010 · MINOR · fixed

- About: C7
- Evidence: test-plan.md § Cases marks C7 "yes" under `Fails before`. C7 checks that a message with no real question "is sent on", which is what the hook does today. C4 checks the same outcome and is left blank.
- Why it matters: The completion criterion "each one marked `yes` was seen failing first" can't be met for C7.
- Response: C7 checks that `asked_question` returns None, which fails until the function exists.

### TR-011 · MINOR · fixed

- About: O9, C10
- Evidence: test-plan.md § Cases C10 uses "a long question". spec.md FR-008 allows at most 200 characters, and plan.md cuts a longer text to 199 and adds an ellipsis.
- Why it matters: An off-by-one error, such as cutting a question of exactly 200 characters, would pass.
- Response: C10 uses questions of 200 and 201 characters.

### TR-012 · MINOR · fixed

- About: C16, Assumptions
- Evidence: test-plan.md § Assumptions says C16 checks that `last_assistant_message` holds the whole message, and O15 says a step that asks nothing is sent on. C16's text mentions neither. plan.md, Risks 3 says "The live check compares its length with the transcript".
- Why it matters: The person running the live check could follow C16 as written and skip both.
- Response: C16 checks that a step that asks nothing is sent on, and compares `last_assistant_message` with the transcript's final message.

### TR-013 · MINOR · fixed

- About: P9, C13
- Evidence: test-plan.md § Failure families P9 says C13 covers "`prompt` events from an older wfctl have no `reply` field". C13 lists only messages and a malformed `question` event. The committed C3 does write a `prompt` event with no `reply`.
- Why it matters: The row points at a case that doesn't guard against the failure, and a later edit to C3 could remove the only one that does.
- Response: The P9 row names C3 and C13, and C13 now includes a `prompt` event with no `reply`.

### TR-014 · MINOR · fixed

- About: O14, C15
- Evidence: test-plan.md § Obligations O14 covers only a block. contracts/question-hold.md gives the order as "a host refusal, the step's own approval, a record the agent can't accept, an outstanding clarify row, the open question".
- Why it matters: Code that reads the question before the other approvals would pass, and the question would hide a sign-off the user also owes.
- Response: C29 has a review-cap approval and a question both open, and checks that status reports the approval.

### TR-015 · MINOR · fixed

- About: Inputs, O5
- Evidence: test-plan.md § Inputs doesn't list docs/architecture/design/1104-prompt-event-marks-replies.md, and O5 cites its Decision. That record is still `proposed`. The table also leaves out docs/architecture/question-holds-unattended-run.md, which defines a question and a reply.
- Why it matters: If either record changes, the plan's identities still match, so nothing shows that the plan is out of date.
- Response: The `Inputs` table lists both records, and their identities match the files.

### TR-016 · MAJOR · fixed

- About: O24, C25
- Evidence: test-plan.md § Cases C25 expects "a question between two stray backticks, on one line and across paragraphs" to be read as a question. On one line, the two backticks form an inline code span. markdown-it, which wfctl already uses, parses "Press ` first. Should I push? Then press ` again." with the question inside `code_inline`. spec.md FR-002 excludes a question mark in inline code, and plan.md, Design 1 removes a span that opens and closes on one line. C7 expects a single backtick span to return None. O24 doesn't mention backticks.
- Why it matters: Code that follows FR-002 and plan.md fails C25. To pass it, the implementer has to count some inline code as a question, such as any span with spaces in it. A finished step that quotes "`Should I push?`" would then stop the run, and C7 could still pass with a shorter span.
- Response: C25 now uses "a question on a line with one unpaired backtick" and "a question between two paragraphs that each hold a stray backtick". plan.md, Design 1 keeps the text in both, and markdown-it parses both as plain text. O24 names the stray backtick, so C25 no longer conflicts with FR-002 or C7.

### TR-017 · MAJOR · fixed

- About: O19, C20, P11
- Evidence: test-plan.md § Obligations O19 says "Both installed skills tell the agent to phrase a request as a question". C20 checks this once, with "an agent that needs something from the user asks with a question mark", and doesn't name the skill. spec.md FR-014 requires the rule in both skills, and plan.md, Design 6 adds it to each one separately. Neither installed skill mentions a question mark today.
- Why it matters: If the rule is missing from one skill, C20 still passes when the agent follows the other. PR-001 in plan-review.md found that gap in the plan for `start-session`. An agent that then ends with "Ready for a review slot." is sent past its request.
- Response: C20 now runs the third check "once under each skill", and checks that "Each installed `SKILL.md` contains the phrasing rule". If the rule is missing from either skill, C20 fails.

## Disagreements

- FR-005 also says wfctl must not offer a command that closes a question. The
  plan has no case for that half. The reviewer didn't count it as a gap, since
  plan.md adds no command and the code review can see that in the diff.