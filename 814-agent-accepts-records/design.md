# The agent accepts its own records under auto-approve
Contexts: architecture-records, evidence-and-derivation, worktree-guard

This design was written under auto-approve, which this session turned on at the user's request on 2026-11-30. Each gate below is answered here, and the user approves it at the PR. The one exception is the level-2 record, which has a threat model, so the user accepts it before the PR opens.

## Problem Statement

An unattended run that writes an architecture record finishes without waiting for the user, and the user sees at the PR every decision the agent accepted.

## Recommended Direction

While auto-approve is on, the agent accepts a record its own branch adds by running a new command, `wfctl arch agent-accept <slug>`. The command checks the mode, the trunk's tree, and the record's text itself, and refuses unless all of them allow it. The record's `Log` line says the agent accepted it, and `wfctl check-body` reports a PR body that leaves one out.

The agent needs a new command because Claude Code's `ask` rule for `wfctl arch accept` lives in `.claude/settings.json`, which doesn't change with wfctl's mode. Under auto-approve, that rule holds the accept at a prompt nobody answers in default mode, and the worktree guard refuses it in auto mode. A command no rule matches, which makes its own checks, is the smallest change that removes the stop without touching the person's accept.

The agent may accept only records its branch adds, and never one with a `## Threat model` section. Records already on the trunk, including amendments to accepted ones and the proposed records held for end-to-end validation, stay the user's. The user chose this scope on 2026-11-30, from the recommendation in this session.

## Behavior

Each state below shows what the agent or the user sees, and each one is true in its state.

Auto-approve on, a record this branch adds, no threat model:

```
$ wfctl arch agent-accept decision-x
✓ decision-x is accepted — by the agent under auto-approve, with no person asked
  Logged: 2026-11-30  accepted    — by the agent under auto-approve, with no person asked · drawing drawings/decision-x-data-flow.svg sha256:…
```

Auto-approve off, whether a person turned it off or it was never on:

```
✗ wfctl arch agent-accept runs only while auto-approve is on, and it's off.
  Ask the user to accept it with wfctl arch accept decision-x.
```

Auto-approve turned off by the review cap:

```
✗ wfctl arch agent-accept runs only while auto-approve is on, and wfctl turned it off: <the cap's reason>.
  Ask the user to accept it with wfctl arch accept decision-x.
```

`mode.json` says on, but the newest mode event isn't a grant:

```
✗ wfctl arch agent-accept found auto-approve on with no grant behind it in the event log.
  Ask the user to run wfctl auto-approve on, or to accept it with wfctl arch accept decision-x.
```

A record already on the trunk, proposed or amended:

```
✗ a-human-accepts-a-decision was on main before this branch, so the user accepts it.
  The agent accepts only records this branch adds. Ask the user to run wfctl arch accept a-human-accepts-a-decision.
```

A record with a threat model:

```
✗ agent-accepts-own-records has a threat model, so the user accepts it.
  Ask the user to run wfctl arch accept agent-accepts-own-records.
```

wfctl can't name the trunk or read its tree:

```
✗ wfctl couldn't read main, so it can't tell whether decision-x is new on this branch.
  Ask the user to accept it with wfctl arch accept decision-x.
```

A record with a gap the person's accept also refuses, such as a missing drawing, prints the same lines `wfctl arch accept` prints today.

A PR body that leaves out an agent-accepted record:

```
⚠ decision-x was accepted by the agent on this branch, and the body doesn't name it. List each record the agent accepted, so the reviewer knows nobody approved it in the session.
```

The person's accept doesn't change. `wfctl arch accept decision-x` still asks at Claude Code's prompt, under auto-approve or not.

Each behavior leads to a level-3 requirement:

1. The refusal for a trunk record needs a fail-closed reading of the trunk's tree. `records_on_this_branch(added_only=True)` counts every touched record as added when it can't read the base, which fails open for this check, so the new check can't reuse it as is.
2. The `Log` line's wording is one constant, shared by the command that writes it and the `check-body` finding that reads it.
3. The `check-body` finding reads the `Log` lines from git, not from the event log, since the reviewer sees git and not the state dir.
4. The mode check reads both `auto_approve` and `newest_is_grant`, since the event log is where the grant's session is recorded.

## Boundaries and Ownership

The level-2 decision is in a record, with its threat model:

- docs/architecture/agent-accepts-own-records.md — while auto-approve is on, the agent accepts the records its own branch adds, and each one says so in its `Log` line

In short, wfctl decides whether the agent may accept a record, since the agent is the party the check lets through. The `Log` line in git records which records nobody approved in the session, since the state dir is agent-writable and outside the PR. The user decides whether each decision is binding, at the PR.

## Software design decisions

No level-3 record. The import map decides where the code goes: the rule that decides whether a record may be accepted goes in the `arch` package as a function of the record, whether the trunk has it, and the mode. `cli.py` gathers those inputs from git and the state dir, since the `arch` package can't import evidence. No credible alternative was weighed, so each context gets a `brainstorm.software-design` claim instead.

The design's claims about the code, checked against it on 2026-11-30 or still assumed:

| Checked | Assumed |
|---|---|
| The guard's person-command matcher doesn't match `wfctl arch agent-accept`, since it requires the word `accept` with no hyphen before it (`_review_gate.py`, `_PersonCommand.of`). A test pins this. | Claude Code's auto-mode classifier lets `wfctl arch agent-accept` run without a prompt. The exercise checks it. |
| `prompted_match` matches only `wfctl arch accept` followed by a space or the end, so no `ask` rule covers the new command (`evidence/_prompted.py`). | The threat-model check in `_evidence.py` can be reached from `cli.py` without a new line in the import baseline. |
| `auto_approve` reads a missing or malformed `mode.json` as off, and the review cap's revocation writes off (`evidence/_mode.py`). | `check-body` can list the records whose `Log` lines changed on this branch using git alone, with no network. |
| `newest_is_grant` exists and reads the event log (`evidence/_mode.py`). | |
| `records_on_this_branch(added_only=True)` treats an unreadable base as "every touched record is new" (`core/_paths.py`). | |
| `_arch.accept(record, date, citation)` writes the `Log` line with the drawing fingerprints, so the new command reuses it with its own citation (`cli.py`, `arch_accept_cmd`). | |
| `wfctl check-body` exits 1 on a finding but gates nothing (`cli.py`, `check_body_cmd`). | |

## Key Assumptions to Validate

- [ ] Claude Code in auto mode runs `wfctl arch agent-accept` with no prompt and no guard refusal. Test it with the exercise in the definition of done.
- [ ] With auto-approve off, `wfctl arch agent-accept` refuses and `wfctl arch accept` still prompts. Test it by turning the mode off in the same exercise.
- [ ] The trunk check refuses a trunk record that this branch amended, and refuses when the trunk can't be read. Test both in the suite.

## MVP Scope

In scope:

1. The `wfctl arch agent-accept <slug>` command, with the four checks in the record and the agent's `Log` wording.
2. The `check-body` finding for an agent-accepted record the body leaves out.
3. Tests for every item in the record's "Must keep catching" and "Must let through" lists.
4. Updates to `speckit-brainstorm`, `architecture-decisions`, and `opening-a-change`, saying when the agent runs the new command and that a record with a threat model still waits for the user.
5. T8 in `THREAT_MODEL.md`, updated to say a forged grant now also lets the agent accept records.

Out of scope:

1. The guard's text rules for `wfctl arch accept`, which don't change.

## Not Doing (and Why)

- A flag on `wfctl arch accept`: Claude Code's `ask` rule matches the prefix, so the prompt would still wait, and the guard would still refuse it in auto mode.
- Removing the `ask` rule while auto-approve is on: changing a settings file needs the user's yes at a terminal, and it would also stop the prompt for sign-off and import approval.
- Letting the agent accept a threat-model record: the user accepts every threat model.
- Signing off under auto-approve: #905 does that, reusing this record's three conditions.
- Letting the PR open with proposed records and a failing check: #812 does that, for the records the agent may not accept.
- Logging the agent's accept in the event log: the reviewer never sees the state dir.

The idea-refine variations were set aside the same way. A wfctl step that promotes records on its own at PR time puts nobody's name on the accept, which `a-human-accepts-a-decision.md` rules out. A per-record opt-in flag in the frontmatter is one more field the agent writes and the guard can't check.

## Open Questions

None. The user decides the threat model's lists by accepting the record.
