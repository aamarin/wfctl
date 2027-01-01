# Protected actions refuse without a person's approval

Contexts: worktree-guard, architecture-records, evidence-and-derivation, install-and-drift, session-continuity

## Problem Statement

A person approves a protected action, such as a review sign-off, where they already are: in the conversation, on a phone, or in their own terminal. No protected action runs without that approval, however it's started. An agent's ordinary commands aren't refused because their text mentions an approval.

The maintainer notices first. Currently, a pending approval in auto mode sends them to a terminal, and a refused command makes them wait while the agent rewrites it.

## Recommended Direction

Each protected action checks for the approval itself. The agent saves a request, the person answers it at a prompt that Claude Code always shows, and the process that gets the answer carries out the action once. wfctl then saves a receipt, and anything that relies on the action later checks it.

The full decision, its threat model, and the tables the issue asks for are in the proposed record, `docs/architecture/protected-actions-check-approval.md`.

### Behavior

| What happens | Today | After |
| --- | --- | --- |
| The agent needs a sign-off in auto mode | The guard refuses, and the person runs the command in a terminal | The person approves the request in the conversation or on a phone |
| An agent runs an approval command through a script | It can run if the guard doesn't recognize the form | The command refuses and names the request command |
| A script writes the review settings file | The next review uses the change and prints a warning | `wfctl review start` stops until a person approves the change |
| The person types "yes" while two requests wait | The agent decides what it meant | Nothing is approved, and the agent shows each request again |
| A commit is added while a sign-off waits | The sign-off names a commit, so the new one stays unreviewed | The request is stale, and wfctl saves a new one |
| The agent reads files whose paths look like an approval | The guard can refuse it | It runs |

## Boundaries and Ownership

The proposed record answers level 2. The person decides, Claude Code collects the answer, wfctl checks that the answer still fits, and the later reader decides whether a value counts.

The maintainer has to accept the record before #1425 starts. It has a threat model, so an agent can't accept it.

## Software design decisions

We didn't run level 3, because #1418 stops at the proposed record. #1425 chooses the structure when it builds this, starting with where the shared request and receipt code goes and what a receipt file holds.

## What we checked, and what we assume

| Claim | State |
| --- | --- |
| Claude Code asks on every call to a marked tool, in default and auto mode | Checked: two live tests on 2.1.358, on Linux |
| It also asks in `acceptEdits` and `bypassPermissions` | Documentation only |
| Two requests at once get separate answers | Checked in a live test |
| Approving works from a phone | Checked in one live test. Rejecting from a phone wasn't tested |
| No hook reports a rejected prompt | Documentation only |
| The guard refuses 68 of 68 harmless commands today | Checked by #1128 |
| It would refuse 20 of the 68 with the approval and settings rules gone, and 27 of another 236 harmless commands, against 65 today | Projected by #1128 |
| The narrow rule we keep, against running another copy of wfctl, adds few refusals | Assumed. The broader rule #1128 scored refuses 74 of the 236, and 13 of those run today |
| 16 saved commands write the review settings file without running wfctl | Checked by #1128 |
| Every saved form would refuse or wait for a code | Reasoned on paper, in `paper-walk.md`. Not run |
| #658 plans to cover sign-offs, import approvals, and review settings | Confirmed by its session on 2026-12-31. Its design is a draft |

## Key Assumptions to Validate

- [ ] A hook can match the call to its request before the prompt appears, and the tool can tell that the hook ran.
- [ ] A pending request can be shown again after a restart and after a compacted conversation.
- [ ] Rejecting from a phone runs nothing and leaves the request pending.
- [ ] Every form in `paper-walk.md` refuses with the new check in place, tested against a stand-in.

## MVP Scope

In: the request, the approval tool, and the receipt, used for review sign-offs only. CI already reads a sign-off, so this tests the whole path, from the request to the last reader.

Out: the other six decisions, which follow in the order the record gives.

## Not Doing (and Why)

- **Removing guard rules** - #1128 does that, one at a time, after each replacement works.
- **Stopping deliberate forgery** - the maintainer left that to #658.
- **The minimum review `main` requires** - #1488 decides it.
- **Approving through a GitHub comment** - agents post with the maintainer's token (#1086).
- **Approving in the conversation on Codex and Bob Shell** - we haven't seen either one always reach a person.

## Open Questions

1. On 2027-01-01 the maintainer approved a short code in the person's own terminal for hosts with no reliable prompt, as long as an agent can't approve by submitting the code itself. A code alone doesn't meet that, so the design adds a passphrase. The maintainer decides whether that setup is acceptable.
2. The maintainer accepts or rejects the record, including the risks under its "Accepts" heading.
