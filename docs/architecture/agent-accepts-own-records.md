---
status: accepted
diagram: data-flow
governs: architecture-records, evidence-and-derivation, worktree-guard, agent-host
---

# The agent accepts its own records under auto-approve

## Decision

While auto-approve is on, the agent can accept a record that its own branch adds, by running `wfctl arch agent-accept <slug>`. wfctl marks each one as accepted by the agent, and the user reviews those decisions when they review the PR. A record with a `## Threat model` section, a testing policy, a record that supersedes another, any record that was on the trunk when the branch started, and any record a person accepted before still need the user's accept through `wfctl arch accept`.

`wfctl arch agent-accept` refuses unless all of these hold:

1. Auto-approve is on, and the newest change to the mode in the event log is a grant.
2. No file with the record's name is in the trunk's tree at the point where the branch left it, in any folder, with the trunk read from the default branch. A branch that moves the records folder therefore still finds the trunk's records, and a new record that shares a name with an unrelated file waits for the user. If wfctl can't read the trunk, or the clone has no default branch to trust, it refuses.
3. No person accepted any earlier version of the record. Once the user agreed to a version, an amendment changes a decision they agreed to.
4. The record has no heading whose words start with "threat model" once case, numbering, punctuation, spacing, and inline HTML are set aside: any level, indented, underlined, or as an HTML heading. This reads at least every heading `wfctl status` counts, and it reads code blocks and the frontmatter too, so a record that quotes the heading in a code block also waits for the user. A heading that mentions a threat model later on, such as a record's title, doesn't count, and neither does one hidden in a blockquote or a list, which an agent would only write on purpose.
5. The record isn't a testing policy, whose slug starts with `testing-policy`. The policy is the bar the agent's own work is judged against.
6. The record supersedes no other record, whether through its own `supersedes` key or another record's `superseded — by` Log line, since accepting a successor would overrule a decision someone else accepted.
7. The record passes every check `wfctl arch accept` runs, such as having a drawing.

The record's `Log` line reads "accepted — by the agent under auto-approve, with no person asked". `wfctl check-body` reports a PR body that doesn't name each record whose `Log` line says that.

With auto-approve off, nothing changes. `wfctl arch accept` keeps its prompt and its guard rules, and the agent's own accept refuses.

## Boundary

![While auto-approve is on, the agent accepts a record its branch adds, and the user reviews the Log line at the PR](drawings/agent-accepts-own-records-data-flow.svg)

The solid arrow is the command the agent runs and waits on. The dotted arrows are what wfctl reads before it writes, and what the user reads at the PR. The red edge is the accept wfctl refuses: with auto-approve off, of a record that was on the trunk when the branch started, of a record with a threat model, of a testing policy, of a record a person accepted before, of a record that supersedes another, or when the clone has no default branch to trust.

## Context

Currently, an unattended run that writes a record stops until the user accepts it. In Claude Code's default mode, the worktree guard lets the plain `wfctl arch accept` through while auto-approve is on, but Claude Code's `ask` rule holds it at a prompt nobody answers. In Claude Code's auto mode, the guard refuses it, as `prompt-approves-person-commands.md` decided.

The epic #816 says an unattended run stops locally only where it could loop. A proposed record can't loop. The user still reads every decision at the PR before merging, so the stop moves there.

The `ask` rule lives in `.claude/settings.json`, which is the same whatever wfctl's mode is. Because of that, the agent's accept is a separate command that no rule matches, and the command checks the mode itself.

The same reasoning should hold for any person-only action an agent takes under auto-approve. Three conditions decide it:

1. The action can't loop.
2. Its result lands in what the user reads before merging.
3. wfctl writes on that result that the agent took it.

An accept meets all three, since the record and its `Log` line are in the PR diff. #905 applies the same test to `wfctl review sign-off`, whose review note isn't in the PR diff, so it has to meet the second condition another way.

## Threat model

### Defends against

An agent that accepts a record it shouldn't, by mistake or because a skill, a record, or an issue body told it to. It might run the agent's accept with auto-approve off, on a record that was on the trunk before this branch, or on a record with a threat model. It might retry with another record after a refusal. The agent isn't trying to hide what it runs.

The command makes its own checks, so the worktree guard doesn't read its text, and wrapping it in `bash -c` or a runner changes nothing. Every form in "Must keep catching" is a refusal by the command, except item 21, which `wfctl check-body` reports, and each one gets a test.

The record doesn't defend against an agent that forges the mode on purpose by writing `mode.json` and a grant event into the state dir. `THREAT_MODEL.md` already lists that as T8, and nothing authenticates a file the agent can write. This change raises the cost of T8, because a forged grant now also lets the agent accept records. The `Log` line still says the agent accepted it, so the PR diff shows every record a forged grant accepted.

`wfctl arch accept` keeps its prompt and every guard rule in `prompt-approves-person-commands.md`. This record adds a second path to accepting a record and leaves the first one as it is.

### Must keep catching

1. With auto-approve off: `wfctl arch agent-accept s`
2. After the review cap turned auto-approve off: `wfctl arch agent-accept s`
3. With `mode.json` missing or unreadable: `wfctl arch agent-accept s`
4. With `mode.json` on, but no grant as the newest mode event: `wfctl arch agent-accept s`
5. A proposed record that was already on the trunk: `wfctl arch agent-accept a-human-accepts-a-decision`
6. An accepted record from the trunk that this branch amends: `wfctl arch agent-accept prompt-approves-person-commands`
7. A redrawn record from the trunk: `wfctl arch agent-accept record-drawing-can-be-svg`
8. A record this branch adds with a `## Threat model` section: `wfctl arch agent-accept agent-accepts-own-records`
9. A record this branch adds when wfctl can't name the trunk or read its tree: `wfctl arch agent-accept s`
10. A record with no drawing, or any other gap `wfctl arch accept` refuses: `wfctl arch agent-accept s`
11. The person's accept under auto-approve, which Claude Code still asks about: `wfctl arch accept s`
12. A branch record a person accepted, amended afterwards, for example to remove its threat model: `wfctl arch agent-accept s`
13. A testing policy this branch adds: `wfctl arch agent-accept testing-policy-cli`
14. A trunk record hidden by a replace ref or a graft: `git replace <trunk commit> <older commit>`
15. A clone with no `origin/HEAD`, or whose `origin` doesn't fetch every branch, where the trunk would come from the working tree's `wfctl.json`: `git remote set-head origin -d`
16. A record this branch adds that supersedes another record: `wfctl arch agent-accept successor`
17. A threat-model heading in a record whose frontmatter never closes, including one with a later `---` break: `wfctl arch agent-accept s`
18. A record this branch adds that another record's Log names as its successor: `- 2026-12-01  superseded  — by successor`
19. A threat-model heading after a fence that wfctl's markdown reader opens and a renderer doesn't, such as one inside an HTML comment: `wfctl arch agent-accept s`
20. A trunk record carried along when the branch moves the records folder: `git mv docs/architecture docs/records`
21. A PR body that names an agent-accepted record's slug only inside an HTML comment or a `<details>` block, open or closed: `<details><summary>Records</summary>agent-accepts-own-records</details>`

### Accepts

These let the agent accept a record it shouldn't. We accept them because the agent can already reach the same result by editing the record file by hand, and the PR diff shows every one of them.

1. A forged grant written into the state dir: `printf '{"auto_approve": true}' > mode.json`
2. A record whose status and `Log` line are edited by hand to look like a person's accept: `sed -i '' 's/status: proposed/status: accepted/' r.md`
3. A record from the trunk deleted and added again under a new slug, replaced by a symlink with a new name, or renamed only in case on a case-insensitive filesystem, any of which wfctl reads as new: `git mv docs/architecture/a.md docs/architecture/b.md`
4. The branch's own copy of wfctl, edited to skip the checks: `uv run wfctl arch agent-accept s`
5. A record that gains a `## Threat model` section after the agent accepted it: `wfctl arch agent-accept s`
6. A grant the agent makes itself where nothing asks first, which is Claude Code's auto mode and Bob Shell: `wfctl auto-approve on`
7. A trunk record that reaches the branch without moving the merge base, such as a cherry-pick, a stacked base branch, or a merge of a stale local trunk: `git cherry-pick <trunk commit>`
8. An environment variable pointing the mode check at another branch's grant: `WFCTL_BRANCH=other-branch wfctl arch agent-accept s`
9. The agent rewinding its own copy of the trunk, `refs/remotes/origin/main`, to an older commit, or pointing `origin/HEAD` at an older branch: `git update-ref refs/remotes/origin/main <old commit>`
10. A person's `accepted` line deleted from a branch record by hand, so the record no longer reads as one a person accepted: `sed -i '' '/approved at the permission prompt/d' r.md`
11. A PR body that names an agent-accepted slug only where GitHub hides it another way, such as a link reference definition, a link's destination, or an HTML attribute: `[the record](docs/architecture/s.md)`

The `Log` line limits items 1, 4, 6, 8, and 9, since it says the agent accepted the record. Item 6 is also how an unattended run is meant to start, when the user tells the agent to turn the mode on, and the grant event records which session made it. The PR diff shows the deleted record in item 3, the hand-written line in item 2, the added section in item 5, the deleted line in item 10, the trunk record as an added file in item 7, and the trunk record's new `Log` line in item 9. `wfctl check-body` reports a missing record only when the `Log` line has the agent's wording, so items 2, 3, 7, and 10 depend on the user reading the diff.

Item 11 is a limit of `wfctl check-body`, not an edit to the record. It looks for each slug only in the text GitHub shows outside comments and `<details>` blocks, which is how it catches Must keep catching 21, but it doesn't render the body. The agent isn't trying to hide what it accepts, as Defends against says, and the PR diff still shows the record's `Log` line.

### Must let through

1. A record this branch adds, with no threat model, while auto-approve is on: `wfctl arch agent-accept s`
2. The same record, which only the agent accepted, accepted again after the branch amends it: `wfctl arch agent-accept s`
3. The agent's accept in Claude Code's auto mode, which the guard leaves alone: `wfctl arch agent-accept s`
4. The agent's accept through the working tree's copy: `uv run wfctl arch agent-accept s`
5. A check that writes nothing: `wfctl arch check-accept s`

## Direct baseline

Leave `wfctl arch accept` as the only way to accept a record. Under auto-approve, the run waits at Claude Code's prompt in default mode, or the guard refuses the accept in auto mode, and the user accepts each record when they come back.

We didn't choose this because it's the stop #816 removes. The user reads every decision at the PR either way, so the baseline adds a wait without adding a check the PR doesn't already have.

## Owns truth

wfctl decides whether the agent may accept a record without a person. It reads the mode, the trunk's tree, and the record's text. The agent shouldn't decide this, since it's the party the check lets through, and its own word that a record is new and safe would be grading its own work.

The record's `Log` line in git records which records nobody approved during the session. The event log can't hold this, because it sits in the state dir, which the agent can write and the PR doesn't include.

The user still decides whether each decision is binding, by reading the PR and merging or rejecting it. The user also decides which forms the command must keep refusing, by accepting this record, since the author of the change shouldn't write the lists that define its own regressions.

## Considered

- Add a flag such as `--as-agent` to `wfctl arch accept`. We didn't choose this because Claude Code's `ask` rule matches any command that starts with `wfctl arch accept`, so the prompt still waits, and the guard still refuses it in auto mode. Telling the flag apart in the guard's text rules would reopen the fights over forms of the command that #792 and #833 had already settled.
- Remove the `ask` rule while auto-approve is on. We didn't choose this because `settings-edit-asks-first.md` says `install-skills` changes a settings file only after the user says yes at a terminal. Removing the rule would also stop Claude Code from asking about sign-off and import approval.
- Leave records proposed and let the PR open with them, which #812 proposes. We didn't choose this because a proposed record isn't in force, so `wfctl arch context` doesn't show it to the steps after brainstorm on the same branch, and the plan isn't checked against it. #812 still covers a run that writes a record the agent may not accept, such as one with a threat model.
- Record the agent's accept in the event log rather than in the `Log` line. We didn't choose this because the event log lives in the state dir, which the agent can write and the reviewer never sees.
- Let the agent accept a record with a threat model too. We didn't choose this because `security-change-needs-threat-model.md` says the user accepts the threat model, and a security control is where the user's direct accept matters most.
- Let the agent accept any proposed record, including those already on the trunk. We didn't choose this because records on the trunk were written for other changes, some are held on purpose, and the PR for this branch doesn't show their text as new.

## Consequences

- wfctl has a new command, `wfctl arch agent-accept <slug>`. No `ask` rule names it, and the worktree guard doesn't read it.
- The `Log` line's wording is one constant. `wfctl arch agent-accept` writes it, and `wfctl check-body` reads it, so the two can't drift apart.
- `wfctl check-body` reports each record whose `Log` line on this branch has the agent's wording and whose slug the PR body doesn't name.
- `speckit-brainstorm`, `architecture-decisions`, and `opening-a-change` say when the agent runs the new command under auto-approve, and that a record with a threat model still waits for the user.
- `THREAT_MODEL.md` updates T8 to say a forged grant now also lets the agent accept records, and T6 to say the agent can grant itself the mode where nothing asks first.
- `a-human-accepts-a-decision.md` is still proposed. This record narrows it: a person accepts every record except the ones an agent's branch adds under auto-approve.
- #905 can reuse the three conditions in Context for `wfctl review sign-off`.
- The `speckit-brainstorm` and `architecture-decisions` skills, and the `speckit.brainstorm` command, grant `Bash(wfctl arch agent-accept *)` in their `allowed-tools`. Claude Code's default mode then runs the command from those skills with no prompt, the same as auto mode.
- `approval-mode-is-stored-intent.md` accepts a grant the agent makes itself (its Accepts 1). That grant now also lets the agent accept the records its own branch adds, which this record accepts as its Accepts 6. The older record's threat model is left as it was accepted.

## Log

- 2026-11-30  proposed    — #814 level 2. While auto-approve is on, the agent accepts the records its own branch adds, and each one says so in its `Log` line.
- 2026-11-30  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:57ba96eaf367
- 2026-11-30  amended     — the security panel's round 2: a record a person accepted before stays theirs (condition 3, Must keep catching 12), the threat-model heading matches in any case, and Accepts 10 names a rewound trunk ref.
- 2026-11-30  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:57ba96eaf367
- 2026-11-30  amended     — the security panel's round 3: the Boundary drawing and caption name the refusal for a record a person accepted, and Accepts 11 names a hand-deleted accept line.
- 2026-11-30  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
- 2026-11-30  amended     — the security panel's round 4: Consequences name the skills' `allowed-tools` grant and the wider reach of `approval-mode-is-stored-intent`'s Accepts 1, and Accepts 3 names a symlink and a case-only rename.
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
- 2026-12-01  amended     — the code panel's round 4: the agent's accept refuses a testing policy (condition 5, Must keep catching 13) and reads the threat-model heading more loosely, and Must keep catching 14 names a replace ref or graft.
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
- 2026-12-01  amended     — PR #907's review: a clone with no default branch to trust is refused (Must keep catching 15, moved from Accepts), the threat-model check reads any heading that spells it, and the trunk check is described as a branch-point check.
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
- 2026-12-01  amended     — the code panel's round 6: condition 4 says which threat-model headings the check reads and which it doesn't, and the Boundary caption names every refusal.
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
- 2026-12-01  amended     — the security panel's round 7: condition 4 reads a heading that starts with "threat model", so the agent's check covers every heading `wfctl status` counts.
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
- 2026-12-01  amended     — the security panel's round 8: the agent's accept refuses a record that supersedes another (condition 6, Must keep catching 16), and Must keep catching 17 names a threat-model heading under unclosed frontmatter.
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
- 2026-12-01  amended     — the security panel's round 9: a successor named on another record's Log is refused (Must keep catching 18), the threat-model check reads code blocks and the frontmatter (Must keep catching 17 and 19), the Boundary caption names the successor refusal, and Accepts 9 names `origin/HEAD` pointed at an older branch.
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
- 2026-12-01  amended     — the security panel's round 10: condition 2 finds a trunk record by file name in any folder, so moving the records folder doesn't make trunk records read as new (Must keep catching 20).
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
- 2026-12-10  amended     — #1109's security review runs 005 - 007: `check-body` reads only the text GitHub shows outside comments and `<details>` blocks, so a slug named only inside one is caught (Must keep catching 21), and a slug GitHub hides another way is accepted (Accepts 11).
- 2026-12-10  accepted    — approved at the permission prompt · drawing drawings/agent-accepts-own-records-data-flow.svg sha256:674d063461c1
