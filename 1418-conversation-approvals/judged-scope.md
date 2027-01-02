Scope native approvals to Claude Code and IBM Bob Shell (see January 1 scope decision)

Parent epic: #1155

> **Scope narrowed on 2027-01-01.** This issue covers native human approval in Claude Code first, then IBM Bob Shell. The maintainer's [scope decision](https://github.com/aamarin/wfctl/issues/1418#issuecomment-8286391902) replaces the 2026-12-31 expansion. #1537 and #1538 hold what moved out, and neither blocks this issue.

> **Design simplified later on 2027-01-01.** The maintainer chose to reuse today's approval commands at Claude Code's own prompt. Bob Shell support was removed the same day, so approvals there stay refused, as they are today. "Decided by the maintainer later on 2027-01-01" below has the details. The acceptance criteria's wording is unchanged, and "Where each criterion stands" says what this design satisfies, which limitations are accepted, and what moved to another issue.

## Goal

The maintainer accepts one architecture for approving protected actions from an agent conversation. With it, a person reads the exact action and answers at the coding agent's own prompt, and wfctl carries out only what they approved. They don't type commands, commit hashes, or other parameters.

## Context

wfctl reserves some decisions for a person, such as signing off on unreviewed commits, authorizing more review rounds, and accepting an architecture record. Currently, each one is a command that relies on Claude Code asking first, or on the person typing it in their own terminal. This causes four problems:

1. **It interrupts supervision.** In auto mode, wfctl refuses these commands because Claude Code has run a command covered by an `ask` rule without asking (#833, #849). A person supervising from a phone has to get to a terminal.
2. **The record can claim too much.** wfctl can log a prompt approval that it never saw (#1240). A comment that an agent posts with the maintainer's token looks like the maintainer's own (#1086).
3. **Pending decisions can get lost.** wfctl keeps only the newest question, and any reply closes it (#1239).
4. **Some decisions can't be recorded at all.** The live scenarios in #1245 need a person's verdict on some checks. An agent can save only a recommendation there, so scenarios 2, 5, 8, 10, and 11 can't pass yet.

### What one live test showed

On 2026-12-27 and 2026-12-28, we ran one Claude Code 2.1.358 conversation in auto mode, with a made-up tool and made-up data. The tool was marked `anthropic/requiresUserInteraction`, which Claude Code documents as asking a person on every call.

| Check | Result |
| --- | --- |
| Auto mode on, a rule allowing the tool, and hooks approving the call | Claude Code still asked each time |
| Approve on a phone through Remote Control | The action ran once |
| Approve in the terminal | The action ran once |
| Send an identical request after an approval | Claude Code asked again |
| Leave a request unanswered for 10 to 14 minutes | Nothing ran, and the request stayed open |
| Answer No in the terminal | The action didn't run, and the agent stopped |
| Press Esc in the terminal | The action didn't run, and the agent stopped |

The test shows that Claude Code asks a person before the tool runs. It doesn't show that wfctl can verify who answered, because the tool received an ID for the call and nothing about the approval.

It also left three gaps:

1. Nobody rejected a request from the phone.
2. A computer restart ended the session while no request was open, so a pending request was never tested across a restart.
3. "Yes" is selected by default in the terminal, and the tester once pressed Enter on a request they were meant to reject. The design has to account for approval by habit.

## Visualization

```mermaid
flowchart TD
    A["Agent explains the action<br/>and what follows from it"] --> C["Agent runs today's<br/>approval command"]
    C --> H["Claude Code's prompt<br/>shows the exact command"]
    H -->|Reject or no answer| N["Nothing runs"]
    H -->|Approve| V{"Is the commit or record<br/>the one the command names?"}
    V -->|Yes| R["wfctl carries it out"]
    V -->|No| X["wfctl refuses"]
```

This is the accepted design's behavior. #1425 builds it.

## Scope

This issue asks for research and a recommendation. It doesn't approve code changes or new issues until the findings are reviewed.

In scope, the agents the design covers: Claude Code. The design also evaluated IBM Bob Shell, and says why approvals there stay refused and when to look again.

In scope, the decisions the design covers:

1. A person's verdict on a check, such as a live scenario result.
2. A review sign-off for specific commits.
3. Authorization for more review rounds or a new delivery.
4. Acceptance of an architecture record.
5. The other decisions reserved for a person, where the same approach fits, such as approving import changes (`wfctl arch approve-imports`) and turning on auto-approve (#849).

Out of scope:

1. Changing how the worktree guard matches shell commands (#1128) and how permission configuration is organized (#1405). Nothing found so far makes either one a prerequisite. Every guard rule stays.
2. How an agent words a decision request, which #1181 covers.
3. Saving what a decision teaches for later work, which #874 covers.
4. Changing which decisions belong to a person.
5. Protection against deliberate forgery, and managing separate accounts or keys. #658 covers forged review records, and #1537 holds the wider question.
6. Codex, which #1538 covers.
7. Changes to the review settings (`wfctl config review`), enforcing approvals on every path, removing guard rules, and added confirmation or rejection tracking. #1537 asks whether any of these is worth building. #1488 owns the minimum reviews that `main` requires.
8. Custom approval forms, added authentication, and new infrastructure.

Dependencies: none has to land first.

### How the existing issues relate

| Issue | Relationship |
| --- | --- |
| #1239 | Owns keeping each unanswered approval open. The design should build on it. |
| #1240 | Owns what a record's `Log` may claim. The design supplies the evidence it needs. |
| #849 | Can ship its narrow fix first. The design decides whether auto-approve moves to the shared approach. |
| #1086 | Owns telling an agent's comment from a person's. It matters for any approval given on GitHub. |
| #1207 | Defines deliveries and round budgets. The design changes only how a person authorizes them. |
| #1232 | Closed. It settled that only the maintainer accepts unreviewed commits, and the design keeps that rule. |
| #1245 | Waits on the verdict capability before scenarios 2, 5, 8, 10, and 11 can pass. |
| #1334 | Asks where the person-only commands should live. Revisit it once the design is accepted. |
| #1073 | Asks for one prompt to accept several records. The design should say how one request can name several. |
| #1534 | Investigates Claude Code's own permission prompt in auto mode. It's independent, and this issue doesn't wait for it. |
| #1537 | Holds the expanded questions removed from this issue, for a business-case decision. |
| #1538 | Holds Codex support, and the risk that wfctl takes Codex for a person. |

## Decisions and constraints

Decided by the maintainer on 2026-12-27:

1. An agent can recommend an answer, but it can't make a decision reserved for a person.
2. Approving in the conversation is the preferred experience.
3. When wfctl can't verify an authorization, it keeps the decision pending and refuses the action.
4. Auto-approve never stands in for a decision reserved for a person.

Decided by the maintainer on 2026-12-31. The 2027-01-01 scope decision ended items 2 and 3, and the part of item 4 about approval types #658 doesn't cover:

1. This design comes before any other change to the worktree guard. Those changes wait until the maintainer accepts it ([reassessment](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8259935249)).
2. The design says how each protected action refuses without an approval, however the action is started.
3. One approval mechanism serves every protected action. The design doesn't add a separate one for each type.
4. The design prevents accidental, ambiguous, stale, and replayed approvals. It doesn't have to stop an agent that forges one on purpose. It names each approval type that #658 doesn't cover, along with the remaining risks and who owns them.
5. No guard protection is removed until its replacement is built and shown to work.

Decided by the maintainer on 2027-01-01:

1. Use each coding agent's own approval controls, and have wfctl track the requests and outcomes.
2. Claude Code comes first, then IBM Bob Shell.
3. Don't add custom approval forms, more authentication, or new infrastructure. Document the risk of an accidental Enter instead.
4. Keep the existing guard protections and review settings as they are.

Decided by the maintainer later on 2027-01-01. Where these differ from the lists above, these apply:

1. Reuse today's approval commands. The design adds no saved requests, expiry, shared approval command, or check on the agent's wording.
2. The agent explains the exact action and its consequences immediately before the prompt.
3. Accepting a record names the exact version being accepted.
4. #1239 keeps pending decisions. wfctl doesn't track them separately here.
5. Live scenario verdicts are a separate change under #1425.
6. Approving in Claude Code's auto mode, including from a phone, stays an objective. #1534 finds out whether the existing rules are enough before anything else is built for it.
7. These are accepted limitations: an accidental Enter, and extra rounds approved twice, since each run asks. On 2027-01-02, the maintainer accepted two more: rounds can go to the wrong issue, and wfctl can take an agent it doesn't recognize for a person. #1538 tracks the second one for Codex.
8. Bob Shell support is removed. wfctl can't reliably tell whether a person will be asked there, so the person uses their own terminal. We'd look at it again if Bob Shell offers a reliable way to identify the session, or another permission mechanism that asks a person every time. Until then, we won't add checks that guess the kind of session, a custom approval system, or a guard exception.

Premises:

- Verified: Claude Code asked on every call to the marked tool in auto mode (live test above, 2026-12-28).
- Verified: the tool received nothing that identifies who approved (same test).
- Assumed, and now part of #1538: Codex can send approval requests to an AI reviewer, depending on its configuration. This comes from its documentation, checked on 2026-12-27. A live test that always reaches a person would show it's wrong.
- Shown wrong for commands on 2027-01-01: we assumed Bob Shell has no way to force a prompt. In a live test on Bob Shell 2.2.0 with `--auto-approve` on, it asked every time for a made-up command listed in its `askCommands` setting. An agent pressed the keys. That was an interactive session, and wfctl can't reliably tell one from a session where nobody is asked.

Settled choice: in a host without a reliable prompt, wfctl refuses and the person runs the command in their own terminal.

Effort limit: one design pass over the existing evidence. If that isn't enough, report what's known and what remains. Any further live session needs its own approval.

## Acceptance criteria

The deliverable is a proposed architecture record with a threat model. The maintainer verifies each item by reading that record.

- [ ] An approval works once and covers one exact action, such as a sign-off on one commit or the acceptance of one version of a record.
- [ ] A reply that could answer more than one request approves nothing, and wfctl asks again.
- [ ] A stale or replayed approval is refused. If the commit, the record, or the request changes after the person sees it, wfctl asks again.
- [ ] The request shows the exact action and its effect in plain language, and it addresses approval by habit.
- [ ] A pending decision survives a restart and a compacted conversation, and answering one decision leaves the others open.
- [ ] An unattended run holds the work that depends on a pending decision, and the design says which work can continue.
- [ ] A person can approve, reject, or leave a request open from another device where the coding agent supports it. Phone support in both agents isn't required. The design names what still needs a live test, including rejecting from a phone.
- [ ] A table shows what Claude Code and Bob Shell can and can't do, and what wfctl does on each when it can't rely on a prompt.
- [ ] An agent's recommendation is stored and shown separately from a person's authorization, and never counts as one.
- [ ] The design covers each decision in Scope, or says why one stays as it is.
- [ ] The recommendation compares at least one simpler alternative, such as keeping today's commands, and proposes how to divide the work without filing issues for it.

### Where each criterion stands

Counted in the order above. The maintainer decided these on 2027-01-02. A follow-up issue doesn't have to ship before this one closes.

| Criterion | Status | What settles it |
| --- | --- | --- |
| 8, 10, 11 | Satisfied | The accepted design |
| 1 | Satisfied, with an accepted limitation | A command that adds rounds or a delivery doesn't name its issue, so the agent names it before asking |
| 3 | Satisfied, with an accepted limitation | The same extra rounds can be approved twice, since each run asks |
| 4 | Accepted limitation | The agent explains the action, and wfctl doesn't check the wording. Approval by habit stays a risk |
| 2, 5, 6 | Deferred to #1239 | It keeps each approval open until it's answered, after a restart or a compacted conversation |
| 7 | Deferred to #1534 | It tests approving and rejecting from a phone, and whether the prompt works in auto mode |
| 9 | Accepted limitation, deferred to #874 | A recommendation never counts as an approval, but it isn't saved separately. #874 researches keeping it beside the decision. Meanwhile, the agent explains again before each prompt |

### Criteria that moved on 2027-01-01

These four no longer count toward this issue. The numbers are their positions in the 2026-12-31 list of 15, and the text is unchanged.

| Was | Criterion | Now in |
| --- | --- | --- |
| 2 | The design says how each protected action refuses without an approval, whether it's started from the command line, a script, or a branch's own copy of wfctl. It names any way of starting one that it can't stop. | #1537 |
| 3 | A table lists each worktree guard rule that could be removed once the design is built, what replaces it, and the evidence needed first. | #1537 |
| 4 | The same mechanism covers every decision in Scope, including a change to the review settings. | #1537 |
| 13 | The threat model separates an agent's accidental action from deliberate forgery, and says which protections apply to each, which risks remain, and who owns them. It lists each approval type that #658 doesn't cover. | #1537 |

Two criteria stay in a narrower form. Number 10 no longer needs phone support in every agent, and number 11 no longer covers Codex, which moved to #1538.

## References

- [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp) describes the setting the test used.
- `docs/architecture/protected-actions-check-approval.md` is the accepted design. It replaces `prompt-approves-person-commands.md`.
- `docs/architecture/auto-approve-grant-asks-first.md` covers turning on auto-approve.
- #1285 checks that a pending approval is visible when an agent looks busy.
- #883 evaluates supervising several projects at once.

## Changes since filing

2026-12-31: the maintainer added changes to the review settings to the scope, left deliberate forgery to #658, and required the design to cover every way of starting a protected action and to name the guard rules that could go. Four acceptance criteria were added and one was extended. None was removed.

2027-01-01: the maintainer narrowed the scope to native approval in Claude Code and IBM Bob Shell ([decision](https://github.com/aamarin/wfctl/issues/1418#issuecomment-8286391902)). Criteria 2, 3, 4, and 13 moved to #1537, and 10 and 11 were narrowed. Changes to the review settings left the scope, and Codex moved to #1538. 11 criteria remain. The test results and earlier decisions above are kept as they were.

2027-01-01, later: the maintainer simplified the design to today's commands, and then removed Bob Shell approval support. The drawing, the scope, one premise, and the open choice were updated, and the new decisions were added. No acceptance criterion was removed or reworded.

2027-01-02: the maintainer accepted the design and decided where each criterion stands.

