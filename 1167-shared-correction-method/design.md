# Shared method for resolving engineering findings

Contexts: design-method, install-and-drift, upstream-projects

Mode: auto-approve, turned on by the user on 2026-12-13. Each gate below is
answered here and in its record, and the user approves at the PR.

## Problem Statement

Agents resolve every engineering finding the same way, wherever it comes from:
plan review, implementation, the security, code, and testing groups, or a
comment on an open PR. They check a finding against the code before acting,
reject one only with the check that settled it, and never defer a material
finding on their own. When a rule needs a second correction, they stop
patching and reassess the approach before making a third.

## Who it's for and what success looks like

From issue #1167, approved by the maintainer on 2026-12-13:

1. The agent resolving findings, attended or under auto-approve, in any
   repository that installs wfctl's skills.
2. The maintainer, who reads the disposition table and the PR, and who decides
   anything material the agent can't settle.
3. The next delivery batch (#696, #1039, #1159, #1125, #1045), which installs
   the approved snapshot before its own work.

Success is the eight acceptance criteria in #1167. The two that show the method
works rather than ships are the replay of the known cases and a maintainer-approved
snapshot another worktree can install.

## Level 1: what changes for the agent and the user

### The disposition table

Today a finding gets one of three dispositions, and a rejection carries only
"the reason". After this change it gets one of five, each with what backs it:

```
| # | Reviewer | Finding | Disposition |
|---|---|---|---|
| 1 | s2 claude | guard reads the hook's dir, not the payload cwd | applied — reproduced with test_guard_reads_payload_cwd first |
| 2 | c1 claude | mirror test is near-tautological | accepted — for a sharper reason (below) |
| 3 | c2 claude | first-group sign-off is wrong when local main is ahead | rejected — ran test_first_group_sign_off_local_ahead, passes on 4f2a1c0 |
| 4 | c3 claude | retry loop may double-count a partial report | unverified — settled by a fixture with a truncated report; still open |
| 5 | c1 claude | rename `_load` to `_read_ledger` | deferred — nonmaterial, #1201 |
```

Each state tells the truth only if it carries its evidence:

1. `applied` names the test or reproduction that showed the defect.
2. `rejected` names the check that settled it: the file and line read, or the
   test run and its result (#951). An argument alone isn't a rejection.
3. `unverified` names the check that would settle it. It counts as open, never
   as rejected, and a material unverified finding blocks completion.
4. `deferred` applies only to a nonmaterial finding and names its follow-up
   issue.
5. `accepted` keeps its current meaning.

Row 3 is the #945 case. Under the old Step 5 it read "rejected — the security
and code groups already refuse in that case", which was half wrong and cost a
sign-off and a fourth round. Under the new rule the agent has to run the check
to write the row, and the test fails.

### Materiality

A finding is material when leaving it unresolved would do one of five things:

1. Break a stated requirement or acceptance criterion.
2. Leave a security weakness, whatever its severity.
3. Contradict an accepted architecture record.
4. Break supported behavior on a supported path.
5. Leave a verification obligation without evidence, such as a test plan row
   no test can fail.

A material finding is applied, or the agent stops and asks the maintainer. It
can't be deferred, accepted as a risk, or covered by an agent sign-off. A
nonmaterial finding, such as a better name or a cleaner shape, can be deferred
with a follow-up issue under the existing rules. The materiality definition
doesn't change who decides. `agent-signs-off-at-round-cap` already refuses an
agent sign-off over a blocker or any security finding, and the method adds no
gate of its own.

### A fix commit

```
fix(guard): refuse a git notes write through an alias (#1128)

The guard matched `git notes add` and missed the same write through a
git alias. Added a test for the alias form, and one showing that
`git notes show` through an alias is still allowed.

Corrects: guard/notes-write
Left-open: a notes write through a shell function the session sourced
```

The body names both outcomes of the changed rule (M1). The `Left-open` trailer
names what the fix didn't cover (M3). The `Corrects` trailer names the rule.

### The second correction

Before fixing a finding, the agent counts the rule's earlier `Corrects`
trailers on the branch. At two, it doesn't make the third fix. It writes a
reassessment, reports it to the user in the same message as the disposition
table, and puts its outcome in the fix commit's body:

```
Reassessment: guard/notes-write, 2 earlier corrections (a1b2c3d, d4e5f6a)
- Intended outcome: no agent writes a review note by any route (review-record-in-git-notes)
- Failure: matching command text can't enumerate every route to a write
- Earlier fixes assumed: the set of command forms is finite
- Alternatives: keep matching; refuse refs/notes/ pushes at the remote; check note authorship in CI
- Decision: escalate — a redesign changes the guard's threat model, which the maintainer accepts
- Obligations affected: test_guard_refuses_notes_write_*, the threat model's caught forms
```

A distinct rule doesn't count toward the trigger. A fix to `guard/notes-write`
and a fix to `guard/push-mirror` are one correction each.

### Retired skills

`/requesting-code-review` and `/receiving-code-review` stop shipping. In a
project that has them, `wfctl doctor` reports them, and `install-skills --prune`
removes them, as `/start-session` already runs. A skill the user wrote under
either name isn't on the install record, so it's left alone.

Level-1 consequences for level 3: the method needs a count that a restarted
session can repeat (the trailer), a place for the reassessment that a reviewer
reads (the commit body), and a disposition list that `testing-review`'s own
`escalated` disposition still fits beside.

## Level 2: architecture

Two records, both accepted by the agent under auto-approve, which the user
reviews at the PR:

1. `docs/architecture/findings-resolved-by-shared-method.md` decides that one
   wfctl skill sets how findings are resolved, the copied review skills stop
   shipping, and the rubrics stay separate.
2. `docs/architecture/fix-commit-names-corrected-rule.md` decides that fix
   commits carry `Corrects` and `Left-open` trailers, so M2's count holds
   across sessions and review groups.

The install-and-drift context declares no new boundary (`exceptions/install-and-drift/boundary.md`):
retiring the two skills reuses the prune path #698 used.

### Challenging the issue's "Assumed" line

#1167 assumed the method needs no new pipeline stage or storage contract. The
first half holds. The second holds only partly: no new store is needed, but the
fix commits need a fixed place to name the rule they correct, or the count
can't be repeated across sessions. That's the second record. It isn't a gate,
and #1159 can read the trailers later without this change deciding that design.

`a-rule-is-expressed-as-a-check` says a rule whose violation shows in an
artifact should become a check, and a third `Corrects` with no reassessment
shows in the branch history. The check is a follow-up issue rather than part
of this change, because the maintainer ruled out new gates for this batch.

### An accepted record this branch amends

`vendor-upstream-skills` loses its `receiving-code-review` and
`requesting-code-review` rows. It was accepted on the trunk, so the agent can't
accept the amendment. The user accepts it with `wfctl arch accept
vendor-upstream-skills` before the PR opens.

## Level 3: design

`docs/architecture/design/1167-correction-method-layout.md` records the
layout. The skill has a short core, a reassessment reference loaded only at the
trigger, and a sources reference:

```
wfctl/agents/skills/resolving-engineering-findings/
  SKILL.md                    every finding: check, materiality, disposition, fix, obligations
  references/reassessment.md  at the second correction: outcome, failure, alternatives, decision
  references/sources.md       research compared, what was taken and why
```

Callers and what each one changes:

| Caller | Change |
|---|---|
| `fanning-out-code-review` | Steps 4 and 5 point at the core by path. The five dispositions replace three, and the example table's rejected row names its check (#951). Step 2 takes the reviewer hand-off rules from `requesting-code-review`. The "does not own" table drops the two copied skills. |
| `code-review` | Description and Step 6 point at the core instead of `receiving-code-review`. |
| `testing-review` | `### Reconciling post-code findings` points at the core for checking, the evidence rule, and the trailers, and keeps `escalated` and its own authority rules. |
| `reviewing-security` | No change. It's a rubric reviewers read, and the coordinator resolves its findings. |
| `plan-review` | One line in revise mode points at the core. #1039 owns any wider change. |
| `commands/speckit.implement.md` | One line: a failing check or a review finding during implementation is resolved by the core. `speckit-implement` is Spec Kit's, so the line goes in the wrapper. |
| `wfctl/cli.py` mirror set | `resolving-engineering-findings` replaces `receiving-code-review`. |
| Commands | `receiving-code-review.md` and `requesting-code-review.md` go. No wrapper is added for the new skill, because it's mirrored and model-invoked, like `software-design-decisions`. |
| `NOTICES.md`, `vendor-upstream-skills` | Two skills leave the obra/superpowers line and the table. |

### Verified and assumed

Verified:

1. Only `fanning-out-code-review`, `code-review`, the mirror set in
   `wfctl/cli.py:5546`, `tests/test_install_skills.py:290`,
   `tests/test_review_fanout_skill.py:160`, and the two command wrappers name
   the copied skills outside their own folders (grep over `wfctl/`, `tests/`,
   `docs/`, `.github/`).
2. `install-skills --prune` deleted #698's three retired skills from projects
   that had them (`changes` text of 0.26.0).
3. `git interpret-trailers --parse` reads `Corrects` and `Left-open` when
   `Co-Authored-By` follows them in the last paragraph.
4. `install-skills --from` accepts a checkout root.

Assumed, and what would show it wrong:

1. An agent picks the same rule name for two fixes of one rule when told to
   reuse an existing name. The #1128 and #1146 replays show whether two
   independent namings agree.
2. The core stays under about 150 lines. If it doesn't, the cost moves back to
   every finding.

## Recommended Direction

Ship one wfctl skill, `resolving-engineering-findings`, with a short core and a
reassessment reference. Point every caller at it by path. Retire the two copied
review skills. Record each fix's rule in a `Corrects` trailer so the second
correction is countable. Publish a snapshot from a stable commit before the full
PR review ends, so the next batch works with the method.

Variations weighed and set aside, one line each:

1. Put everything in `fanning-out-code-review`. Set aside because three callers
   don't run a panel.
2. Merge orchestration, rubric, and correction into one review skill. Set aside
   because the maintainer split them on 2026-12-13, and a reviewer reading the
   disposition rules loses independence.
3. Count corrections from the handoff. Set aside because handoffs are rewritten
   each session and review groups don't read them.
4. Build a `wfctl` command that refuses the third correction. Set aside because
   the maintainer ruled out new gates; it's the follow-up issue instead.
5. Reassess the whole branch at every repeat. Set aside because #873 finding 8
   scopes it to the rule's approach first, and to the branch only when the
   approach changes the branch's design.

## Boundaries and Ownership

1. `resolving-engineering-findings` sets how a finding is resolved.
2. The orchestration skills decide who runs and when.
3. The rubrics decide what a reviewer looks for.
4. The agent making a fix names the rule it corrected, in the commit.
5. wfctl's existing checks keep deciding sign-off, freshness, security, and
   testing authority. Nothing here moves them.

Not this branch's: #696 (re-review context), #1039 (plan-review convergence),
#1045 (artifact-specific review), #1159 and #1125 (durable finding records),
#873's reviewer-count trial. Start-session and end-session aren't edited,
since #354 and #1078 run in sibling worktrees.

## The snapshot

The snapshot gives other worktrees the method before this PR merges. It isn't a
gate.

1. Once the skill and its callers pass `uv run pytest`, the user approves a
   commit on this branch as the snapshot.
2. The agent exports that commit to a fixed folder, with
   `git archive <sha> | tar -x -C "$(wfctl state-dir)/snapshots/1167-<sha>"`,
   so later commits on the branch can't change it.
3. In an idle worktree, at a session boundary, run the snapshot's own wfctl:
   `uvx --from <that folder> wfctl install-skills --from <that folder> --agent claude --prune --yes`.
   The install record keeps the source, and `wfctl doctor`, run the same way,
   reports the tree against it.
4. Record each adoption by hand in this feature's notes (worktree, commit,
   and the `content_hash` in `.wf-skills-manifest.json`) until #1125 lands.
5. To roll back, run `wfctl install-skills --agent claude --prune --yes` with
   the released `wfctl`. It reinstalls the release bundle, including the two
   retired skills.

## Replay

Bounded, against #1167's acceptance criteria:

1. #1128, the worktree guard: a repeat that should trigger reassessment at the
   second correction, where redesign or escalation is right.
2. #1146, the Markdown reader: a repeat where redesign was right, since it
   ended with `markdown-it-py`.
3. A negative control: two fixes to distinct rules on one branch, which must not
   trigger.
4. #945's rejected finding: the disposition step has to require the check.
5. A round-cap case: a material unverified finding at the cap can't be deferred
   or signed off by the agent.
6. A partial fix from #1088's sample: the `Left-open` trailer keeps the
   remaining forms open.

The results, limits, and method version 1.0 go in
`docs/architecture/scans/1167-evaluation.md`, beside the research comparison.

## Key Assumptions to Validate

1. Rule names agree across sessions. The #1128 replay checks it.
2. Agents follow the reference at the trigger. The #1146 replay checks it.
3. Retiring the copied skills loses nothing the panel used. A grep and the
   fresh-install and upgrade tests check it.

## MVP Scope

1. The skill, its two references, and the caller edits above.
2. The retirement of the two copied skills, with install and upgrade tests.
3. Tests pinning the by-path references, the five dispositions, the evidence
   rule, and the trailer and count instructions.
4. The research comparison and replay in `1167-evaluation.md`.
5. The snapshot and its install and rollback steps.
6. A release note, `changes/1167.change.md`.

## Not Doing (and Why)

1. A new gate, pipeline step, or mandatory review. The maintainer ruled it out.
2. A finding store or ledger. #1159 owns it.
3. Changing reviewer counts. #873's trial is separate.
4. Editing start-session or end-session. Sibling worktrees own them.
5. A wrapper command for the new skill. It's mirrored and model-invoked.

## Open Questions

1. The user accepts the `vendor-upstream-skills` amendment before the PR opens.
2. The user approves the snapshot commit before it's published.
3. The follow-up issue for a check on a third `Corrects` is the maintainer's to
   schedule.

## Software design decisions

The level-2 decisions are in `findings-resolved-by-shared-method.md` and
`fix-commit-names-corrected-rule.md`, listed under Level 2 above.

- docs/architecture/design/1167-correction-method-layout.md — a short core, reassessment loaded at the trigger, callers point at it by path
