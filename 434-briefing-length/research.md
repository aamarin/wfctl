# Research: Session briefing says what matters

The Technical Context has no open unknowns. These are the decisions the plan
rests on.

## 1. Where the "asked once" rule goes

- **Decision**: one bullet under step 8's "On every route", replacing the
  `waiting for a reply` bullet.
- **Rationale**: the repeat happens on three routes ("From the handoff", "Check
  the handoff", and "Ask"), and step 8 already holds the rules that apply to
  every route in that list. One bullet keeps steps 7 and 8 within the 4424-byte
  limit (FR-004), and a test finds it in the bullet that names its condition.
- **Alternatives considered**: a sentence in each route item. We didn't choose
  this because it adds about three times the bytes, and three copies can drift
  apart, which is how the quoting rule ended up in five places.

## 2. The In Flight notice text

- **Decision**: "In Flight has N entries from the last session, in the handoff
  below".
- **Rationale**: the handoff prints below the notice in full, so "quoted" was
  true of the report. An agent reading the notice as an instruction would
  quote again, and the word adds nothing the agent needs.
- **Alternatives considered**: leave the text as it is. We didn't choose this
  because the notice is the line every briefing has to act on, and it is the
  one place wfctl's own output still says "quoted".

## 3. The first delivery's spec

- **Decision**: leave `434-session-briefing/spec.md` and its test plan as they
  are, and state in this spec which of their items it replaces.
- **Rationale**: those files record what PR #1216 shipped. This branch's
  `wfctl store specs` saves this branch's folder, so an edit to the other
  folder wouldn't be stored with this change.
- **Alternatives considered**: annotate FR-009, C26, and C37 in place. We
  didn't choose this because a reader of #1216 would find requirements that PR
  never met, and the edit would sit unstored in the spec root.

## 4. How the record's amendment is accepted

- **Decision**: the maintainer runs `wfctl arch accept
  session-briefing-covers-notices` in their own terminal before the PR opens.
- **Rationale**: the record was accepted on the trunk, so `wfctl arch
  agent-accept` refuses it, and the worktree guard refuses `wfctl arch accept`
  in Claude Code's auto mode (`prompt-approves-person-commands.md`). `wfctl
  arch check-accept` already reports that the amendment would be accepted.
- **Alternatives considered**: a new record superseding this one. We didn't
  choose this because the decision's split of ownership stays the same, and
  only one sentence of item 2 changes.
