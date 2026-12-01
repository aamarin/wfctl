# Research: The agent accepts its own records under auto-approve

Each decision below was checked against the code on 2026-11-30. The record `docs/architecture/agent-accepts-own-records.md` holds the level-2 decision, so this file covers only how the code carries it out.

## R-001: One accept body, three commands

Decision: Move the body of `arch_accept_cmd` in `wfctl/cli.py` into a private function, `_accept_record(slug, agreed, dry_run, *, agent)`. The `wfctl arch accept`, `wfctl arch check-accept`, and new `wfctl arch agent-accept` commands each call it.

Rationale: FR-007 says the agent's accept runs every check the person's accept runs and prints the same refusals. `check-accept` already reuses the accept body for the same reason, since a dry run that passes where the real run refuses is worse than none. With one shared body, a refusal added to the person's accept later reaches the agent's accept too.

With `agent=True`, the body changes in four places:

1. It skips `_refuse_unprotected`, since the agent's accept doesn't rely on Claude Code's prompt or the guard hook.
2. It skips the `--agreed` checks and the terminal check (FR-008). The command has no `--agreed` option.
3. It runs the three agent checks (R-002 to R-004) after it finds the record and before `accept_blockers`.
4. It writes `AGENT_ACCEPT` as the citation (R-005), and its listing line names `wfctl arch agent-accept <slug>`.

Alternatives considered: A hidden typer option on `wfctl arch accept`. We didn't choose this because Claude Code's `ask` rule and the guard still match `wfctl arch accept`, so the option would only work when called from Python, and it would put a "skip the prompt" switch on the person's command. A second function with its own copy of the checks was rejected because the two copies would drift.

## R-002: The mode check

Decision: The command finds the branch's state dir with `resolve_agent_dir(repo_root, branch, create=False)`. It refuses unless `auto_approve(agent_dir)` and `newest_is_grant(agent_dir)` are both true. When `auto_approve` is false, `revoked(agent_dir)` decides between the "it's off" refusal and the "wfctl turned it off: <reason>" refusal. When `auto_approve` is true and the newest mode event isn't a grant, the command prints the "no grant behind it" refusal.

Rationale: `auto_approve` already reads a missing, malformed, or non-object `mode.json` as off, so Must keep catching items 1 to 3 need no new parsing. `newest_is_grant` counts the review cap's revocation as the newest event, so a hand edit of `mode.json` after the cap fired still refuses (item 4). Both functions are in `wfctl.evidence`, and `cli.py` is wiring, so it may import them.

The check runs right after the command finds the record, before the status and trunk checks. That way a run with auto-approve off never reads git.

## R-003: The trunk check refuses when it can't tell

Decision: Add `on_trunk_at_base(repo_root, path) -> bool | None` to `wfctl/core/_paths.py` and export it from `wfctl.core`. It returns True when `path` is in the trunk's tree at the merge base with `HEAD`, False when it isn't, and None when wfctl can't tell. None covers four cases: `trunk_branch` finds no trunk, `git merge-base` fails, `git ls-tree` fails, or the record is outside the repository. The command refuses on True and on None (FR-004, FR-005).

It reads with `git ls-tree --full-name <base> -- <repo-relative path>` and checks the exit code before the output, so a failed read can't look like an empty tree.

Rationale: `records_on_this_branch(added_only=True)` reads a failed `merge-base` or `ls-tree` as "the base has nothing", so every touched record counts as added. For this check, that means a git failure lets the agent accept a trunk record. Its docstring says the listing treats "can't tell" and "nothing" alike on purpose, so changing it would change its callers. A sibling function with three answers matches what `touched_on_this_branch` already does for the design gate.

The check uses the record's path, not its slug. A trunk record renamed on this branch has a path the base doesn't have, so it counts as new. The record lists that under Accepts (item 3).

Alternatives considered: Checking the trunk's tip as well as the merge base. We didn't choose this because a record added to the trunk after the branch started isn't on the branch unless the branch merges the trunk, and that merge moves the merge base forward.

## R-004: The threat-model check

Decision: Move `_has_threat_model` and its heading pattern from `wfctl/_evidence.py` into `wfctl/arch/_records.py` as `has_threat_model(body)`, export it from `wfctl.arch`, and have `_evidence.py` import it from there. The agent's accept refuses a record when it returns True (FR-006).

Rationale: The spec's edge cases say a heading inside fenced code doesn't count, matching how `wfctl status` finds a threat model. One function keeps the two readers in agreement. `_evidence.py` already imports from `wfctl.arch`, and `arch` may import `core`, which holds `walk_markdown`. So the move adds no line to `.github/scripts/check_imports.baseline`, which settles the design's open assumption about the import baseline.

## R-005: The Log wording is one constant

Decision: Add `AGENT_ACCEPT = "by the agent under auto-approve, with no person asked"` to `wfctl/arch/_records.py`, exported from `wfctl.arch`. The agent's accept passes it as the citation to `_arch.accept` or `_arch.redraw`. Add `agent_accepted(record) -> bool` beside `accepted_on`. It returns True when the last `accepted` or `redrawn` line in the record's `## Log` section, outside fences, has a note starting with `AGENT_ACCEPT` (FR-009).

Rationale: `_append_log` formats every Log line, so the agent's line has the same shape as the person's, and the drawing fingerprints follow the wording the way they follow a citation today. Because it reads the last `accepted` or `redrawn` line, a person's later accept of the same record clears the finding, and an agent's redraw of a record a person accepted raises it.

## R-006: The check-body finding

Decision: Add `_agent_accept_findings(body)` to `cli.py` and add it to the list `check_body_cmd` builds. It lists records with `branch_records(repo_root, arch_root(repo_root), added_only=True)`, keeps the ones `agent_accepted` reports, and returns one finding for each slug the body doesn't contain. Whitespace is collapsed first, as in `_exception_findings`. Outside a repository it returns nothing, like the other three readers.

Rationale: This settles the clarify scan's deferred item. The agent can accept only records the branch adds, so `added_only` scans the right set and skips trunk records carrying an agent's line from an earlier PR. When git can't read the base, `branch_records` lists every touched record. For a check that gates nothing, that means an extra finding, never a missed one.

## R-007: The guard and the permission rules don't change

Decision: `wfctl/_review_gate.py`, `wfctl/evidence/_prompted.py`, and the `ask` rules don't change. Tests pin three facts:

1. `wfctl arch agent-accept s` and `uv run wfctl arch agent-accept s` pass the guard in Claude Code's auto, default, accept-edits, and bypass modes, and with no mode.
2. `prompted_match` returns None for `wfctl arch agent-accept s`.
3. The Codex rule for `wfctl arch accept` lists `wfctl arch agent-accept some-record` under `not_match`, which Codex checks when it loads the rule.

Rationale: `_PersonCommand.of` needs the word `accept` with no hyphen before it, and `prompted_match` needs `wfctl arch accept` followed by a space or the end, so neither matches the new command (FR-011, FR-012). Codex's `prefix_rule` matches whole words, so `agent-accept` isn't `accept`.

In Claude Code's default mode, whether the agent's accept asks first depends on the user's own allow rules, as for any `wfctl` command no rule names. The brainstorm skill and its command wrapper grant it in `allowed-tools` (R-008), so a brainstorm run doesn't ask.

## R-008: Where the skills change

Decision:

1. `wfctl/agents/skills/speckit-brainstorm/SKILL.md`: the paragraph under "Records land `proposed`" says three things. Under auto-approve, the agent accepts a record its branch adds with `wfctl arch agent-accept <slug>` once `Considered` is filled and `wfctl arch check-accept` passes. A record with a threat model waits for the user. And the person's `wfctl arch accept` still waits for the user's yes. `allowed-tools` gains `Bash(wfctl arch agent-accept *)`, in the skill and in `wfctl/agents/commands/speckit.brainstorm.md`.
2. `wfctl/agents/skills/architecture-decisions/SKILL.md`: one short section with the same rule, since a record can be written in any step (FR-016).
3. `wfctl/agents/skills/opening-a-change/SKILL.md`: beside the step for proposed records, the PR body names each record the agent accepted, and `wfctl check-body` reports one it leaves out.
4. `AGENTS.md`, under Safety: the paragraph on the three person-only commands adds one or two sentences on the agent's accept and its four conditions.

`testing-strategy` doesn't change. It drafts repo-wide policy, which the maintainer accepts, and its skill already says it never accepts.

## R-009: Threat model baseline

Decision: T8's row in `THREAT_MODEL.md` adds that a forged grant also lets the agent accept the records its branch adds, and that each record's `Log` line shows it in the PR diff (FR-015).

## R-010: Release note

Decision: `changes/814.addition.md`, since a user gets a new command and nothing they rely on changes.
