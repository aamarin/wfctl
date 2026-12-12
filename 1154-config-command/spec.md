# Feature Specification: Local review overrides

**Feature Branch**: `1154-config-command`
**Created**: 2026-12-12
**Status**: Draft
**Input**: User description: "Local review overrides: `wfctl config review [group] [options]` as in design.md for this branch (issue #1154)"

## Clarifications

### Session 2026-12-12

- Q: Does this change include shell tab completion? → A: Yes, for the group name of `wfctl config review`. wfctl already completes command and option names once you install completion.
- Q: What happens when a write adds an agent the group doesn't have, with no `-c`? → A: wfctl refuses it and asks for a count. This applies to any agent, including `claude` on a group with only Codex reviewers, and whether the agent comes from `-a` or from the model name.
- Q: What happens with `-b` on a detached HEAD, `-a` with nothing to change, or `-u` with `-m` or `-c`? → A: wfctl refuses each one. Decided by the agent under auto-approve, for the maintainer to check at the PR.
- Q: An override changes only the model of an agent that the group doesn't have on this branch. What does `review start` do? → A: It stops and names the command that removes the override, since skipping it would run a panel the user didn't ask for. Decided by the agent under auto-approve, for the maintainer to check at the PR.
- Q: Can a write come from a shell that isn't Claude Code? → A: Only from a terminal, so an agent wfctl can't identify doesn't write with no prompt. Decided by the agent under auto-approve, for the maintainer to check at the PR.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Run reviews on a chosen model across one clone (Priority: P1)

The maintainer picks a model for reviewers once, and every worktree of that clone uses it until they remove it. The committed `wfctl.json` doesn't change.

**Why this priority**: the review-effectiveness trial (#1038, #1062) can't run without it.

**Independent Test**: set a model in one worktree, start a review in another worktree of the same clone, and check an unrelated clone is unaffected.

**Acceptance Scenarios**:

1. **Given** a panel of three Claude reviewers on `code`, **When** the maintainer runs `wfctl config review code -m sonnet` and approves it, **Then** `wfctl review start code` in any worktree of the clone lists three reviewers on Sonnet and prints a `⚠` line naming the override.
2. **Given** that override, **When** the maintainer's session is on another model, **Then** each reviewer is started with Sonnet and the session's model doesn't change.
3. **Given** that override, **When** a second, separate clone of the repository starts a review, **Then** it uses the committed panel.

---

### User Story 2 - See the effective panel and where it comes from (Priority: P2)

The maintainer reads the current panel without changing anything, and can see which values come from the repository and which from an override.

**Why this priority**: without it, a forgotten override is invisible until a review runs.

**Independent Test**: run the read commands with and without overrides and check nothing on disk changes.

**Acceptance Scenarios**:

1. **Given** no override, **When** the maintainer runs `wfctl config review`, **Then** it shows every group with its reviewers and no approval is requested.
2. **Given** a clone override and a branch override on the same group, **When** they run `wfctl config review --show-origin`, **Then** each value names its source: branch, clone, or `wfctl.json`.

---

### User Story 3 - Change counts per branch and restore the original panel (Priority: P3)

The maintainer overrides counts or models on one branch, and removes overrides to get the committed panel back.

**Why this priority**: it makes the override safe to leave and easy to reverse.

**Independent Test**: set both scopes, unset them one at a time, and compare the panel to the committed one.

**Acceptance Scenarios**:

1. **Given** a clone override, **When** the maintainer sets a different model with `-b`, **Then** that branch uses the branch value and other branches use the clone value.
2. **Given** both overrides, **When** the maintainer runs `--unset` at each scope, **Then** the panel matches `wfctl.json`.
3. **Given** a group with Claude and Codex reviewers, **When** the maintainer runs `wfctl config review security -c 2` without `-a`, **Then** it's refused and names both agents.

---

### Edge Cases

1. A write with no group is refused and lists the groups. `--unset` with no group is the exception: it clears every review override at that scope.
2. `-l` and `-b` together are refused.
3. A group can't reach zero reviewers. `-c 0` drops one agent from a group only when another agent remains.
4. A count that takes a group above the limit `wfctl.json` allows is refused.
5. An unknown group, agent, or model is refused, and nothing is written.
6. An override that adds an agent with no reviewer command on the trunk is refused.
7. An override file wfctl can't read stops `wfctl review start`. It never falls back to the committed panel.
8. An override naming a group that `wfctl.json` no longer has stops `wfctl review start` and names the command that removes it.
9. A write from Codex, Bob Shell, or a Claude Code permission mode that doesn't ask is refused.
10. A later change to an override doesn't change what an earlier run recorded.
11. A write that adds an agent the group doesn't have, with no `-c`, is refused and asks for a count. This holds for `claude` too, and when `-m` implies the agent.
12. `-b` on a detached HEAD, `-a` with nothing to change, and `-u` with `-m` or `-c` are refused.
13. If an override changes only the model of an agent the group doesn't have on this branch, `wfctl review start` stops and names the command that removes it.
14. A write from a shell outside Claude Code that has no terminal is refused.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: Users MUST be able to show the effective review panel with `wfctl config review [group]`, without any write or approval.
- **FR-002**: Users MUST be able to see each value's source with `--show-origin` (`-o`).
- **FR-003**: Users MUST be able to set a reviewer model (`--model`, `-m`), select an agent (`--agent`, `-a`), and set a reviewer count (`--count`, `-c`) for a named group. Long and short forms MUST behave the same.
- **FR-004**: Writes MUST default to the whole clone (`--local`, `-l`), and MUST accept the current branch (`--branch`, `-b`).
- **FR-005**: Precedence MUST be branch, then clone, then `wfctl.json`.
- **FR-006**: Without `-a`, wfctl MUST infer the agent from the model. A count change on a group with more than one agent MUST require `-a`.
- **FR-007**: Users MUST be able to remove overrides with `--unset` (`-u`), which takes no value and removes what the command names at that scope.
- **FR-008**: wfctl MUST refuse `--rounds` (`-r`) and a model for a Codex reviewer, naming the trunk setting that controls each.
- **FR-009**: `wfctl review start`, `wfctl review groups`, and `wfctl config review` MUST report the same panel.
- **FR-010**: Each `wfctl review start` that uses an override MUST print a `⚠` line naming it and record it with the run.
- **FR-011**: The run record MUST hold each reviewer's requested model, and each reviewer MUST be started with that model named.
- **FR-012**: Each write MUST wait for the user's approval, and MUST be refused where the host can't ask.
- **FR-013**: wfctl MUST refuse an agent's shell command that writes the override file directly.
- **FR-014**: CI and the PR guard MUST keep requiring the same review groups as before. An override MUST NOT remove a required group.
- **FR-015**: `wfctl config review --help` MUST list every option, its default, its scopes, and which settings are refused and why.
- **FR-016**: The documentation MUST describe the command and how to restore the committed panel.
- **FR-017**: If shell completion is installed, Tab MUST complete the group name of `wfctl config review`.

## Key Entities _(include if feature involves data)_

- **Review override**: a change to one group's reviewers (agent, model, count), at clone or branch scope. It lives with the clone and is never committed.
- **Effective panel**: the reviewers a run uses, with the source of each value.
- **Run record**: what one review run expected, including each reviewer's requested model.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: One command per review group changes its reviewer model for every worktree of a clone, with no commit or rebase.
- **SC-002**: In a main checkout, two linked worktrees, and an unrelated clone, the maintainer sets a model, overrides it on one branch, and removes both, and each shows the expected panel at every step.
- **SC-003**: Every run that used an override says so in its output and record.
- **SC-004**: A repository with no override behaves as it did before.

## Validation Strategy _(mandatory)_

1. `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
2. A command-line test per refusal in Edge Cases, and per host that can't ask.
3. The import check, so the new code stays inside its context.
4. The manual exercise in SC-002.
5. `uv run wfctl doctor`, and a release note under `changes/`.

## Assumptions

1. Pre-specify design context loaded from `design.md` in this folder.
2. The accepted Claude model names are the ones Claude Code takes for a helper, such as `sonnet`, `opus`, and `haiku`.
3. The command reports the requested model only. Comparing it with the model that ran comes from the delivery measurement (#1143).
4. Tab completes group names only, not agent or model names.
5. Dropping a reviewer from a run already started stays with #791.
