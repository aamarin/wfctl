# Implementation Plan: Reviews run at least the panel and rubric main asks for

**Branch**: `1488-review-panel-minimum` | **Date**: 2026-12-30 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md` and `design.md` in this folder

## Summary

`wfctl review start` runs at least the reviewers the trunk asks for, and gives them a copy of the rubric the branch can't edit. One function adds the trunk's missing reviewers before the approved overrides apply. One new module builds the trusted copy from the trunk and the installed package. If a required reviewer can't run, or the trunk's settings can't be trusted, wfctl refuses before it uses a round.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer`, already a runtime dependency. No new dependency.
**Storage**: `rubric/` in each run's private report folder, and two new fields in `run.json`
**Testing**: `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/`, `uv run mypy`, the import check, and three walkthroughs
**Target Platform**: macOS and Linux, under any host wfctl supports
**Project Type**: single CLI
**Performance Goals**: `review start` takes under half a second longer (SC-005). The copy measured under 0.05 seconds.
**Constraints**: no new setting, command, or flag. CI, the worktree guard, and the override approval don't change.
**Scale/Scope**: up to 20 reviewers in a group, and about 50 skills in a copy

## Constitution Check

The repository has no constitution file, so these gates come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: the three commands above, the cases in `test-plan.md`, and the walkthroughs in `quickstart.md`.
- [x] Complexity is justified: one new function for the minimum, three small ones that read the trunk's groups, list a file's groups, and check whether the trunk can be trusted, and one new module. The two level-3 records give the simpler path each one beat.
- [x] Ownership is stated: the trunk decides the minimum and the rubric, wfctl builds the trusted copy, and the user approves anything smaller.
- [x] Security control: `review-panel-from-trunk` holds the threat model. The maintainer accepted it on 2026-12-30, and its amendment on 2026-12-31.

Rechecked after Phase 1: no new violation.

## Project Structure

### Documentation (this feature)

```text
1488-review-panel-minimum/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── test-plan.md
└── tasks.md          # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── _review_config.py     # with_minimum, trunk_groups, and which groups a wfctl.json lists
├── _review.py            # untrusted_trunk; start refuses a missing required reviewer, writes the copy, records both fields
├── cli.py                # the four panel commands use with_minimum; review start's refusals and lines
├── evidence/
│   ├── __init__.py       # lazy exports
│   ├── _rubric.py        # new: check the package, find links, then build, compare, hash, and write the trusted copy
│   ├── _overrides.py     # apply_overrides takes each count's source from with_minimum
│   └── _folders.py       # builds the rubric/ path; is_private_report skips it
├── install/
│   ├── __init__.py       # lazy exports
│   └── _provenance.py    # also returns the package's folder, its files' saved hashes, the source's path, and the installer's name
└── agents/skills/
    ├── fanning-out-code-review/SKILL.md                    # step 4 of the order of work lists the edits
    ├── reviewing-security/SKILL.md                         # review start no longer reads the branch's trunk key
    └── architecture-decisions/references/threat-model.md   # item 4 names the panel and rubric
docs/reference.md         # the minimum, the refusals, what the saved copy shows, when an installed wfctl can't supply the rubric, and the older version risk
AGENTS.md                 # "Declaring reviewers"
THREAT_MODEL.md           # T22
changes/1488.change.md
tests/
```

**Structure Decision**: `_rubric.py` goes in the `evidence` package, so the import check's baseline needs no new line. `cli.py` passes in what `install` read about the package, because `evidence` may not import `install`. `_provenance.py` already reads `direct_url.json` for `doctor`, so it reads the rest of the metadata too and only reports facts. `_rubric.py` decides whether the package can supply a skill, since that also needs the checkout, the trunk, and the bytes being copied.

## How `review start` changes

The new steps are 1, 3, 5, and 7, and the check of `review.rounds` in step 2. The table in `contracts/cli.md` gives the order and the message of every refusal:

1. Refuse if the clone's trunk can't be trusted. `untrusted_trunk` checks all five ways that can happen (R8).
2. Resolve the groups, as today, which refuses a trunk file that can't be read or isn't valid. Then refuse if `review.rounds` on the trunk isn't valid (R7).
3. Apply `with_minimum` to the trunk's groups, which `trunk_groups` reads (R2). If a group the trunk lists is missing from the branch's file, read `wfctl.json` at the merge base to see whether the branch removed it (R12).
4. Apply the approved overrides, as today, with each count's source from step 3.
5. Build the trusted copy, or name the plugin or branch the rubric comes from. Leave out each package skill that fails the check in `data-model.md` (R14). Follow the rubric's links to the end (R13), and refuse if the rubric or a skill they lead to has no trusted copy.
6. Check for new commits, the first group, and the round limit, as today.
7. Refuse if a required model can't run.
8. Use the round, write `rubric/`, then write `run.json`, so a start that stops partway leaves no run.

`review groups`, `relay`, and `config review` run steps 2 to 4 only, so the user can still read the panel while fixing `main`. That includes a `main` with an invalid `review.rounds`, where they still apply the minimum.

## Order of work

Each step commits its failing tests first, then its code.

1. **The minimum.** `with_minimum`, the four commands, the warnings, `replaced`, and `--show-origin`. Includes the warning for a removed group. Delivers FR-001 to FR-003, FR-006 to FR-008, FR-015, and FR-020.
2. **The refusals.** Missing required reviewers, invalid rounds, and an untrusted trunk. Delivers FR-004, FR-005, FR-014, and FR-018.
3. **The trusted copy.** The test helper, the package check, `_rubric.py`, `rubric/`, the run record, and the report count. Delivers FR-009 to FR-013, FR-016, and FR-022.
4. **The skills and the documents.** Delivers FR-017, FR-019, and FR-021, with the release note. The skill text changes in these places:
   1. `fanning-out-code-review`, starting a group: the example output shows the `rubric:` line.
   2. `fanning-out-code-review`, a line with `✗ unavailable`: it can only be an optional reviewer. A missing required one is a refusal.
   3. `fanning-out-code-review`, when `review start` refuses: the agent gives the user the message and its choices. In an unattended run, it asks with `wfctl ask`, which holds the run, and never picks a choice itself.
   4. `fanning-out-code-review`, dispatching a reviewer and asking one again: both give the path on the `rubric:` line.
   5. `fanning-out-code-review`, a run where no reviewer could run: this can now happen only when every reviewer in the panel is optional, such as in a group only the branch lists.
   6. `reviewing-security`: the sentence that says `wfctl review start` falls back to the branch's own `wfctl.json` is no longer true.
   7. `threat-model.md`: the list of security controls names the reviewer minimum and the trusted rubric.
   8. `fanning-out-code-review`, dispatching a reviewer: if the `rubric:` line gives `<plugin>:<skill>`, the reviewer loads that skill from the plugin by its full name. The ban on a Skill named `code-review` stays, since a host can have its own command with that name.

   `docs/reference.md` and the release note say when an installed wfctl can't supply the rubric, and give the commands that repair it. `docs/reference.md` also covers a branch that chooses an older wfctl (FR-021).
5. **The walkthroughs**, then the full checks.

All five ship in one PR. Without step 3, a branch that can't rename a rubric could still edit it, and without step 4, reviewers wouldn't be given the saved copy.

## Design records

2 listed in `design.md`, both `proposed`:

1. `docs/architecture/design/1488-minimum-before-overrides.md`
2. `docs/architecture/design/1488-run-saves-trusted-skills.md`

## Risks

1. **Existing tests.** Every `review start` test needs a rubric in its fake package, and the new `rubric:` line moves the roster down for tests that read it by position. Some tests also describe behavior this change replaces. `test-plan.md` lists them, and says how to judge a failing test that isn't on the list. R11 puts the setup in one helper.
2. **An old panel skill.** It ignores the `rubric:` line and sends reviewers to the worktree's rubric. The release note tells users to run `wfctl install-skills` after they upgrade.
3. **This branch's own reviews.** The installed `wfctl` runs them, so they aren't protected by this change until it merges and wfctl is reinstalled.
4. **A rubric that mentions a path in another form.** The link rule (R13) covers the two forms the skills use. A project's own rubric could write an example path that looks like a link to a skill, and wfctl would refuse the review. The message names the file that holds the link, so the user can commit the skill or change the text.
5. **Disk use.** Each run keeps about 1.3 MB, and nothing deletes old runs.
6. **An installed wfctl that fails the check.** Reviews stop until someone reinstalls it (R14). A normal install from a release passes, so this affects a changed install, one with no metadata, and a project that installs wfctl from its own checkout. PFMS and wfctl's own repository aren't affected.
7. **A branch that chooses an older wfctl.** That release's own rubric and code run the review, and a release from before this change has none of these checks (T21). The files aren't changed, so nothing refuses. The PR diff and the run record show the version.
8. **What the check can't show.** An agent that rewrites a file and its hash, or installs a wheel it built in another folder, gets past it (T22, T23). #658 covers deliberate tampering.
9. **#723.** It assumes reviewer counts and rubrics come from the branch. The PR says its text needs an update.

## Left out on purpose

1. No check that a reviewer read the saved copy, and no lock on it after the run starts (T13, #658).
2. No protection for the local copy of the trunk (#715).
3. No setting to turn the minimum off. An approved override already allows a smaller panel.
4. No cleanup of old runs.
5. No package signing, no second copy to compare with, and no warning about an older wfctl.

## Complexity Tracking

None.

## Reassessment

### Delivery

Two material findings came from round 1 fixes: PR-036 from the fix for PR-014, and PR-037 from the fix for PR-011. That's why this was due before the round 2 fixes.

1. **Smallest solution.** The trunk's minimum panel, a saved trusted rubric, and refusals that write no run. The accepted records require all three, and they require following the rubric's links too.
2. **What the findings ask for.** None asks for a different design. 14 of the 21 are missing or wrong checks in `test-plan.md`, and most of the rest are message text or one missing rule.
3. **What the findings share.** PR-019, PR-035, PR-037, PR-038, and PR-043 are all refusals whose order or message was written one at a time. We rework the refusals once, as one ordered table in `contracts/cli.md`.
4. **Size of the test plan.** It has 66 cases. A fix extends an existing case where one can hold the check, and adds a case only when none can.
5. **Would we choose this approach again?** Yes.

**Choice: continue**, with that one rework. If fixes cause two more material findings, the maintainer decides what happens next.

After round 2, the maintainer replaced one rule of the design on 2026-12-31. A normally installed wfctl can now supply the rubric wherever it's installed, if it passes the check in `research.md` R14. That follows from PR-042, and it doesn't change the answers above.

After round 3, the count reached two again. All 11 findings came from that new rule, and the five MAJORs are material. The maintainer decided on 2026-12-31, in chat: fix all 11, then run one more review round, limited to the installed-package check, its tests, and its recovery commands. That round is the last one. If it leaves a material finding, the maintainer gets it with its consequences, and whether a failing test written first can settle it during implementation.

### PR-009

- Round: 002, after PR-023

A case leaves out part of its obligation's outcome (PR-009, PR-023, PR-027, PR-031, and PR-034).

1. **Outcome and binding decisions.** Each planned case shows everything its obligation promises, as `testing-policy` asks.
2. **Why cases keep turning up.** Each obligation promises two or three things, such as a panel, a rubric, and a warning. The case was written for the first one.
3. **What the earlier fixes assumed.** Both fixes added the check the reviewer named, and assumed the other cases were complete. We compared every obligation with its cases, part by part. Only C15, C16, C28, C48, and C49 leave something out, and PR-027, PR-031, and PR-034 already name them.
4. **Alternatives.** One case for each part of an outcome would add about 40 cases that repeat the same setup. We keep the cases and complete the five.
5. **Tests that change.** C15, C16, C28, C48, and C49.

**Choice: continue.** The comparison covered every obligation, so these three fixes close the family.

### PR-009, before its last fix

- Round: 002, after PR-023, PR-027, PR-031

The count reached two again because the three fixes above are recorded one at a time. We answered the five questions again before the third:

1. **Outcome and binding decisions.** The same as above.
2. **Why the count rose.** Nothing new turned up. PR-027 and PR-031 were two of the three fixes the comparison named, and PR-034 is the third.
3. **What the earlier fixes assumed.** That the comparison was complete. We read O9, O16, O35, and O36 again beside their edited cases, and only the skill's name in O9's warning is still missing.
4. **Alternatives.** The same as above.
5. **Tests that change.** C15 and C16.

**Choice: continue.** A new finding of this kind in round 3 goes to the maintainer instead of a sixth fix.

### PR-009, for the installed package

- Round: 003, after PR-045

Round 3 found four more cases of this kind (PR-045, PR-047, PR-048, and PR-050). The maintainer approved fixing them on 2026-12-31, in chat.

1. **Outcome and binding decisions.** The same as above, for FR-021 and FR-022.
2. **Why cases keep turning up.** The package rule was added after the comparison in round 2, so nobody had compared its rules with its cases.
3. **What the earlier fixes assumed.** That the comparison still covered the plan. We went through every rule in the package section of `data-model.md`, R10 in `contracts/cli.md`, FR-021, and FR-022, and looked for the case that shows each one. The four findings name most of the gaps. Two more turned up: no case has a path with a space in a printed command, and none has a trunk commit named by the checkout's own Git address.
4. **Alternatives.** A case for each rule would repeat the same setup. We complete C47, C75, C76, and C77, and add only C78, for the printed commands.
5. **Tests that change.** Those five, and C72.

**Choice: continue.** The comparison now covers the package rule too. The maintainer decides about any gap the last review still finds.

### PR-009, before the last round 3 fix

- Round: 003, after PR-045, PR-047, PR-048

The count reached two again because the fixes above are recorded one at a time. The five answers are the same as above. PR-050 is the last gap that comparison named, and only C77 changes for it.

**Choice: continue.**

### PR-019

- Round: 002, after PR-035

A refusal names the wrong cause, or prints a fix that can't work (PR-019, PR-035, PR-037, PR-038, and PR-043).

1. **Outcome and binding decisions.** `review-panel-from-trunk` says each refusal's message says how to fix the problem.
2. **Why cases keep turning up.** Each message was written for one cause, and nobody tried it in a clone that matches two. For example, C57's clone matches both R4 and R5, and the first draft printed R5's fix, which doesn't help there.
3. **What the earlier fixes assumed.** Both fixed one message and assumed the order didn't matter. We went through R1 to R14 in order and asked what each printed fix does when a later cause also holds. Three fail: R8's order in `research.md` (PR-037), a check for `review.rounds` that runs before the file is known to be readable (PR-038), and a drop command in a group with one model (PR-043).
4. **Alternatives.** One general message for every cause would never be wrong, and it wouldn't tell the user what to do. We keep one ordered table in `contracts/cli.md`, which `plan.md` and `research.md` point to.
5. **Tests that change.** Every refusal case uses the shared helper, which follows the printed fix and starts the review. C7 gains a group with one model.

**Choice: continue.** The table and the helper cover every refusal, so a new one can't skip the check.

### PR-019, before its last fix

- Round: 002, after PR-035, PR-037, PR-038

The count reached two again because the three fixes above are recorded one at a time. We answered the five questions again before the third:

1. **Outcome and binding decisions.** The same as above.
2. **Why the count rose.** Nothing new turned up. PR-043 is the last of the three that going through R1 to R14 named.
3. **What the earlier fixes assumed.** That each printed command works alone. We ran the override code on a group that has only the missing model, and dropping that model first is refused. Adding a replacement first works.
4. **Alternatives.** Printing no command when the group has one model would be simpler, and the user would have to work out the order from a second refusal.
5. **Tests that change.** C7 gains that group.

**Choice: continue.** A new finding of this kind in round 3 goes to the maintainer instead of a sixth fix.

### PR-008

- Round: 002, after PR-029

A case is marked as failing before the change, and today's code can already pass it (PR-008, PR-029, and PR-030).

1. **Outcome and binding decisions.** `testing-policy` asks for a test that fails before the code that makes it pass.
2. **Why cases keep turning up.** wfctl already prints a warning or a refusal close to the new one, so a loosely written case can match the old one.
3. **What the earlier fixes assumed.** Both assumed that only the reported case overlapped with today's behavior. We compared each case marked `yes` with what the command does today. Only C30 can pass, when the branch's own file lists all 21 reviewers.
4. **Alternatives.** Dropping the `yes` mark from C30 would leave the new limit with no test that was seen failing. We say exactly what the branch's file lists instead.
5. **Tests that change.** C30.

**Choice: continue.** C30 is the last case of this kind.
