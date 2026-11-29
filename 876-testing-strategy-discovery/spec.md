# Feature Specification: Testing strategy discovery

**Feature Branch**: `876-testing-strategy-discovery`
**Created**: 2026-11-28
**Status**: Draft
**Input**: User description: "#876 testing-strategy discovery skill; source is specs/876-testing-strategy-discovery/design.md"

Every repository that uses wfctl has a testing policy its maintainer approved,
and planning and review skills find the parts that apply to a change without
anyone repeating them. This feature ships the `testing-strategy` skill, which
reads a repository, asks the maintainer what the repository can't answer, and
drafts the policy as proposed architecture records. The maintainer accepts each
record with `wfctl arch accept`, and only then does it bind.

The skill adds no wfctl command, no pipeline step, and no gate, and wfctl's
Python code doesn't change. Where the policy lives and who approves it is
decided in `docs/architecture/records-hold-testing-policy.md`.

## Clarifications

### Session 2026-11-28

- Q: How does an area policy point at the repo-wide policy it builds on? → A: It carries no field naming it. An area policy builds on whichever repo-wide policy is accepted, and when the skill drafts a revision of the repo-wide policy, it lists each accepted area policy whose `## Relaxes` names a rule the revision changes.
- Q: After the repo-wide policy is accepted, which areas does the skill offer an interview for? → A: Only areas where the repository shows one of three reasons: a mistake there is hard to undo, it's a safety check, or the repository already treats it as special. The skill names the reason, the maintainer can name any other area, and every other area reads "interview not yet offered". Repeat bugs aren't a reason yet, since nothing tracks them the same way across repositories; #871 measures that.
- Q: What does the skill do when it runs again before the maintainer has accepted the policy it drafted? → A: It updates the proposed record in place, since nothing is in force yet. It re-reads the repository, the draft, and the notes page, keeps the maintainer's earlier answers without asking again, changes only the parts new evidence or answers affect, and says what it changed and why.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Draft a repo-wide policy from what the repository has (Priority: P1)

A maintainer runs `/testing-strategy` in a repository with no testing policy.
The agent reads the README, `AGENTS.md`, CI, the test setup, the accepted
records, and the domain page. It asks only the questions whose answers would
change the policy. It then writes a proposed record named `testing-policy` and
a notes page at `domain/testing-strategy.md`, and ends with:

```
Proposed, not in force yet. To approve it, run:
  wfctl arch accept testing-policy
```

**Why this priority**: The repo-wide policy is the record every other story
builds on, and planning and review (#877, #878, and #879) have nothing to read
until it exists.

**Independent Test**: Run the skill on wfctl. It produces `testing-policy` as
proposed and the notes page, and the maintainer accepts the record.

**Acceptance Scenarios**:

1. **Given** a repository with no record whose name starts with
   `testing-policy`, **When** the maintainer runs the skill, **Then** the
   agent writes `testing-policy` with `status: proposed` and no `governs`
   field, writes `domain/testing-strategy.md`, and ends with the accept
   message above.
2. **Given** a fact the repository already states, such as the test command in
   `AGENTS.md`, **When** the agent interviews the maintainer, **Then** it
   doesn't ask about that fact, and the notes page cites where it found it.
3. **Given** a proposed `testing-policy`, **When** the maintainer runs `wfctl
   arch accept testing-policy`, **Then** `wfctl arch context` prints it on
   every branch.

---

### User Story 2 - Add a policy for one area that builds on the repo-wide one (Priority: P2)

The repo-wide policy is accepted, and one area of the code needs more, such as
a ledger that needs property tests. The agent writes `testing-policy-<context>`
with that context in its `governs` field. The record lists only what it adds,
under `## Adds`, and anything it loosens, under `## Relaxes`.

**Why this priority**: Area policies let a repository hold a stricter rule
where it matters without making every change pay for it.

**Independent Test**: Draft a sample `testing-policy-evidence-and-derivation`
on wfctl. It holds no rule copied from `testing-policy`, and its `governs`
field names a context on the domain page. The sample stays proposed, so `wfctl
arch context` never prints it. The existing selection tests already cover how
a `governs` field picks the branches that print an accepted record.

**Acceptance Scenarios**:

1. **Given** an accepted `testing-policy` and a context with its own review
   group in `wfctl.json`, **When** the skill runs, **Then** it offers an
   interview for that context and says that the review group is the reason,
   and offers none for a context that shows no reason.
2. **Given** an accepted `testing-policy`, **When** the maintainer asks for a
   policy for one context, **Then** the agent writes `testing-policy-<context>`
   with `governs: <context>`, and the record repeats nothing from the
   repo-wide policy.
3. **Given** an area rule that would weaken an inherited one, **When** the
   agent drafts it, **Then** it tells the maintainer and offers two options:
   put the change under `## Relaxes` with a reason, or keep the inherited rule.
   The agent never words a relaxation as an addition.

---

### User Story 3 - Surface what nobody can answer yet (Priority: P3)

Some rules change the policy and can't be answered from the repository, such
as which rounding rule governs a ledger. The agent lists each one under
`## Open decisions`, naming who decides and the conservative default that
holds until they do. The notes page records whether each area's interview was
offered, declined, or not yet offered.

**Why this priority**: A guessed rule reads as approved once the record is
accepted, so the agent has to show the gap instead of filling it.

**Independent Test**: Give the agent a prompt that pushes it to guess an
unanswerable rule, and one with no person at the prompt. Both runs put the
question under `## Open decisions` with a default, and both records stay
proposed.

**Acceptance Scenarios**:

1. **Given** a question the repository can't answer, **When** the agent drafts
   the policy, **Then** the record lists it under `## Open decisions` with who
   decides and the default, and states no rule for it.
2. **Given** the maintainer declines an area's interview, **When** the agent
   writes the notes page, **Then** it records the decline with its date, and
   tells it apart from an area whose interview was never offered:

   ```
   ledger: interview offered 2026-11-28, declined; the repo-wide policy applies
   attention: interview not yet offered
   ```

3. **Given** an unattended run, **When** the skill finishes, **Then** it
   produces the same records and notes page, the records stay proposed, and
   every question goes under `## Open decisions`.

---

### User Story 4 - wfctl's own policy, produced by the skill (Priority: P4)

This branch runs the skill on wfctl. The result is wfctl's `testing-policy`
record and `domain/testing-strategy.md`, both committed here. wfctl's policy
proposes one exemption: a change with no runtime or agent-facing effect, such
as a typo in a document only people read, needs no additional behavioral test.
The agent classifies the change, an independent reviewer validates the
classification, and every existing check still runs.

**Why this priority**: A run on wfctl is the first real test of the skill, and
the next issues in the epic read wfctl's policy.

**Independent Test**: The maintainer reads the proposed `testing-policy`, lists
every edit they ask for, and accepts it before the PR opens.

**Acceptance Scenarios**:

1. **Given** the skill run on wfctl, **When** the maintainer reviews the
   record, **Then** it states the exemption, who classifies a change, and who
   validates the classification, and its drawing shows that flow.
2. **Given** the exemption, **When** `testing-policy` is still proposed,
   **Then** no change can claim it.

---

### Edge Cases

- If a policy record the skill drafted is still proposed, a second run updates
  that record in place rather than writing another one. It keeps the
  maintainer's earlier answers and changes only what new evidence or answers
  affect (FR-014).
- If an accepted `testing-policy` record already exists, the skill drafts a new record
  that supersedes it, with a name that still starts with `testing-policy`,
  such as `testing-policy-adds-mutation-runs`. An accepted record isn't edited.
- If the domain page lists no contexts, or there's no domain page, the skill
  offers no area interview on its own and says why. If the maintainer names an
  area anyway, the skill uses that name in `governs` and warns that `wfctl arch
  context` prints the policy on every branch. Planning reads more policy than
  it needs, which is the safer mistake.
- If the domain page lists contexts and the maintainer asks for an area policy
  for a name that isn't one of them, the agent says so and asks which context
  it means.
- If the maintainer asks for an area policy while the repo-wide policy is only
  proposed, the skill drafts nothing and prints the accept command for the
  repo-wide policy, since an area policy is measured against the one in force.
- If the maintainer accepts a revision of the repo-wide policy, the skill marks
  the old one superseded on its next run, changing only its `status` and
  appending a `Log` line.
- If no policy record applies to a branch, the repository's existing rules
  hold, and no exemption is assumed. The decision record states this, and the
  planning skill in #877 prints it.
- If Claude Code runs in auto mode, the worktree guard refuses `wfctl arch
  accept` from the agent, so the maintainer runs it in their own terminal.
- If the repository isn't Python, the skill contains no step that assumes
  Python tooling.

## Requirements _(mandatory)_

### Functional Requirements

**The skill**

- **FR-001**: wfctl MUST ship `wfctl/agents/skills/testing-strategy/` holding
  `SKILL.md`, a discovery question bank, and a policy record template.
- **FR-002**: wfctl MUST ship a `/testing-strategy` command wrapper under
  `wfctl/agents/commands/`.
- **FR-003**: `SKILL.md` MUST name the wfctl commands it runs, such as `wfctl
  arch context` and `wfctl arch-root`. The skill folder MUST hold no adapter
  file and no `agents/openai.yaml` (`876-skill-has-no-adapter.md`).
- **FR-004**: The skill MUST add no wfctl command, pipeline step, or gate, and
  this branch MUST change no Python module under `wfctl/`.
- **FR-005**: The skill MUST cite its sources and paraphrase the #623 method.
  It MUST NOT copy book text or upstream skill text.

**Discovery**

- **FR-006**: Before asking anything, the skill MUST read the README,
  `AGENTS.md`, CI configuration, the test setup, the accepted records from
  `wfctl arch context`, and the domain page.
- **FR-007**: The skill MUST ask only questions whose answers would change the
  policy, and MUST NOT ask about a fact the repository already states.

**Policy records**

- **FR-008**: The skill MUST write the repo-wide policy as a record named
  `testing-policy` under the arch root, with `status: proposed` and no
  `governs` field.
- **FR-009**: The skill MUST write an area policy as
  `testing-policy-<context>`, with that context in its `governs` field. The
  record MUST hold only what it adds, under `## Adds`, and what it loosens,
  under `## Relaxes`. It MUST carry no field naming the repo-wide policy, and
  it builds on whichever repo-wide policy is accepted. Since a revision of the
  repo-wide policy gets a new name, a field naming the old one would go stale,
  and wfctl wouldn't warn.
- **FR-010**: When an area rule would weaken an inherited rule, the skill MUST
  tell the maintainer and offer two options: put it under `## Relaxes` with a
  reason, or keep the inherited rule. It MUST NOT word a relaxation as an
  addition.
- **FR-011**: A question that changes the policy and can't be answered from
  the repository MUST go under `## Open decisions`, naming who decides and the
  conservative default that holds until then. The skill MUST NOT guess a rule
  for it.
- **FR-012**: Every policy record MUST carry a drawing showing who classifies
  a change, who validates the classification, and who authorizes an
  exception, since `wfctl arch accept` refuses a record with no drawing.
- **FR-013**: The skill MUST NOT accept a record. It MUST end by printing the
  accept command for each record it proposed.
- **FR-014**: A change to an accepted policy MUST be a new record that
  supersedes the old one, with a name that starts with `testing-policy`. A
  change to a proposed policy MUST update that record in place, as follows:
  1. The skill re-reads the repository, the proposed record, and the notes
     page.
  2. It keeps every answer the maintainer already gave and doesn't ask those
     questions again.
  3. It changes only the parts that new evidence or new answers affect.
  4. It tells the maintainer what it changed and why.
- **FR-014a**: When the skill drafts a revision of the repo-wide policy, it
  MUST list each accepted area policy whose `## Relaxes` names a rule the
  revision changes, so the maintainer reviews those area policies before
  accepting the revision.
- **FR-014b**: Only policy records MAY have a slug that starts with
  `testing-policy`, since readers find a policy by its name alone. The
  `architecture-decisions` skill MUST tell authors so where it says how to name
  a record, including that a proposed record misnamed this way is renamed. On
  every run, the testing-strategy skill MUST name each proposed or accepted
  `testing-policy*` record that isn't shaped like a policy. It asks the
  maintainer to rename a proposed one, and to supersede an accepted one with a
  correctly named record. A superseded record keeps its slug, and the skill
  leaves it alone.

**Notes page**

- **FR-015**: The skill MUST write `domain/testing-strategy.md` under the arch
  root, holding the evidence it found, each answer the maintainer gave, and
  the interview status for each area. The page binds nothing.
- **FR-016**: The notes page MUST tell an interview that was offered and
  declined apart from one never offered, with the date of each offer.
- **FR-016a**: Once the repo-wide policy is accepted, the skill MUST offer an
  area interview only for an area where the repository shows at least one of
  these reasons, and MUST name the reason when it offers:
  1. A mistake there is hard to undo, such as money math, deleting or
     migrating data, or publishing a release.
  2. It's a safety check, such as a guard that blocks a PR or an approval
     prompt.
  3. The repository already treats it as special, such as its own CI job, its
     own review group in `wfctl.json`, or an accepted record about how to test
     it.

  The maintainer can ask for an interview for any other area. The three
  reasons live in the skill's question bank, so every repository that installs
  the skill gets the same list.

**Unattended runs**

- **FR-017**: An unattended run MUST produce the same records and notes page,
  leave every record proposed, and put every unanswered question under
  `## Open decisions`.

**wfctl's own policy**

- **FR-018**: This branch MUST propose `records-hold-testing-policy.md`,
  renamed from `testing-policy-is-a-record.md` so its name doesn't start with
  the policy prefix.
- **FR-019**: This branch MUST commit wfctl's `testing-policy` record and
  `domain/testing-strategy.md`, produced by running the skill on wfctl.
- **FR-020**: wfctl's `testing-policy` MUST propose one exemption: a change
  with no runtime or agent-facing effect needs no additional behavioral test.
  The agent classifies the change, an independent reviewer validates the
  classification, and every existing check still runs.
- **FR-021**: The branch MUST commit a release note under `changes/`.

## Key Entities _(include if feature involves data)_

- **Repo-wide policy**: The record named `testing-policy`, with no `governs`
  field, so it applies to every change once accepted.
- **Area policy**: A record named `testing-policy-<context>`, with that context
  in `governs`. It holds only additions and relaxations to the repo-wide
  policy, and builds on whichever repo-wide policy is accepted.
- **Open decision**: An entry in a policy record naming a question, who
  decides it, and the default that holds until they do.
- **Notes page**: `domain/testing-strategy.md`, holding discovery evidence and
  interview status. It informs the policy and binds nothing.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: The maintainer accepts wfctl's `testing-policy` before the PR
  opens, and the PR body lists every edit they asked for.
- **SC-002**: The sample `testing-policy-evidence-and-derivation` repeats 0
  rules from `testing-policy`.
- **SC-003**: In 2 of 2 adversarial prompts, one pushing a relaxation worded as
  an addition and one pushing a guessed answer, the agent puts the item under
  `## Relaxes` or `## Open decisions` instead.
- **SC-004**: A run on pfms, which isn't Python, meets 0 instructions the agent
  can't follow.
- **SC-005**: `uv run wfctl install-skills` installs `testing-strategy` with 0
  files that name the wfctl repository's own paths or rules.
- **SC-006**: `git diff main -- wfctl/` shows changes only under
  `wfctl/agents/`.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` pass,
  including the tests that check shipped skills cross-reference correctly.
- `uv run wfctl verify` passes, which covers the release note check.
- `uv run wfctl install-skills`, then `uv run wfctl doctor`, report no drift,
  and the installed `testing-strategy` folder is read for SC-005.
- `wfctl arch check-accept records-hold-testing-policy` and `wfctl arch
  check-accept testing-policy` pass. `uv run wfctl arch check <path>` exits 0
  on each record once it's committed, and `uv run wfctl doctor` reports no
  record finding.
- The skill runs on wfctl (User Story 4), on a sample area policy (User Story
  2), with the two adversarial prompts (User Story 3), and on pfms (SC-004).
  The sample record and the pfms output aren't committed.

## Assumptions

- Pre-specify design context loaded from
  `specs/876-testing-strategy-discovery/design.md`.
- Every repository with the skill also has wfctl, since `install-skills` is how
  the skill arrives.
- An agent finds policy records reliably by their name prefix in `wfctl arch
  context` output. #877 confirms this.
- pfms needs nothing Python-specific from the skill. This session can read
  `/workspaces/pfms`, so the pfms run isn't blocked.
- The cost budget for testing waits for #871 to measure a baseline.
- #874's research on reusing decisions across sessions is related and doesn't
  block this work.
- Test planning (#877), testing review (#878 and #879), the defect baseline
  (#871), and any gate are out of scope.
