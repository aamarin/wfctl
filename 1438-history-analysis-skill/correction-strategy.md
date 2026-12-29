# Correction strategy for plan review round 1

The 54 findings come from 6 shared causes and 14 separate defects. We recommend one correction for each shared cause, and an ordinary fix for each separate defect. No acceptance criterion or privacy safeguard is dropped.

It was written on 2026-12-29, before any correction, against `plan.md` 5b1feec2 and `test-plan.md` 4e5e7fda (planned part), the versions round 1 reviewed.

## How the causes were checked

Each finding was compared with the text it cites. A cause counts as shared only when the same change would settle every finding under it, or when the same mistake can be shown in each one. Findings that only look alike stayed separate.

The largest cause was also tested with a prediction. If the test plan cites requirements without covering all of their parts, there should be uncovered parts that no reviewer reported. There are at least three:

1. FR-023 says the report must not call a preference original or lasting on old work alone. Neither the test plan nor the plan mentions it.
2. FR-035 says each rule is shown beside the developer's recorded words. No obligation or case mentions that.
3. FR-006 needs permission for the named model. C3 tests a missing permission, and not one granted for a different model.

This means that adding only the cases the reviewers named would leave gaps for the next round to find.

## Shared causes

### A. The test plan cites a requirement and covers part of it (24 findings)

All 73 requirements are cited in the `Obligations` table. However, 24 findings each name a part of a cited requirement, threat, or record that no case shows. For example, O59 needs an answer to two questions, and C67 tests only the first one.

The design isn't wrong here. The gap is in how the test plan was written: one row can cite a requirement with four parts, and `wfctl scope check` still reports it as covered.

**Correction:** go through all 73 requirements, the threats in both records, and the level-3 record's `Verification` section, one part at a time. Give each part a case, or say why it needs none. This covers the 24 findings and the three gaps above. Each finding still gets its own case, so this cause doesn't make the test work smaller.

### B. What was shown or checked can differ from what is used (3 findings)

The developer approves a list, a rule, or a quote, and a later step reads a different copy (PR-001, PR-016, PR-032).

**Correction:** one design rule. `analyze` keeps what it showed, and uses only that. `_prepare.py` writes only what the approved list holds, `save` writes only the text that was displayed, and quotes are checked against evidence the agent can't change. The approved isolation already makes the evidence read-only for the agent. A test for each finding stays.

### C. The format between the agent and the scripts is incomplete (3 findings)

`data-model.md` has no fields for several labels #1371's script needs, doesn't say which of the script's two results a candidate needs, and gives the stop note no format (PR-042, PR-043, PR-044).

**Correction:** define one choice record with a field for each label, the result each candidate type uses, a project-level entry for early AI help, and the kinds of stop note. A missing field counts as unknown, so it never makes a choice count.

### D. Starting an agent is only a command string (3 findings)

`agent` in `data-model.md` is "The command that starts the agent". Nothing says which settings make an agent a tested one, how it gets the analysis skill, or what a saved session looks like (PR-031, PR-046, PR-047).

**Correction:** define an entry for each tested agent: its command, its required settings, how it's told to use the skill, and which files show that a session was saved. The isolation has to know the same facts, so they're written once.

### E. The plan has no single way to tell an open run from a crashed one (3 findings)

Cleanup runs before the lock is taken, a saved process ID can belong to another program, and a damaged `state.json` can stop the cleanup (PR-034, PR-035, PR-045).

**Correction:** each command takes the lock before any cleanup. With the approved isolation, the agent should end when `analyze` does, and then nothing needs saved process IDs or `state.json`. That would remove PR-034 and part of PR-035. This isn't tested yet, since bubblewrap isn't installed here. If it doesn't hold, the saved IDs stay and both cases are added.

### F. Text left over from before the scope narrowed (4 findings)

The scope was narrowed on 2026-12-28 and 2026-12-29 to projects only the developer wrote in. The history of these files shows the older text:

| Finding | What was left | Added | What changed later |
| --- | --- | --- | --- |
| PR-026 | Threat L1 was covered only by O5 | Before 2026-12-29 | O5 was withdrawn, and nothing replaced its coverage of L1 |
| PR-048 | Two runs on the earlier histories | 2026-12-28 16:16 | Projects with another contributor were refused from 2026-12-29 01:08 |
| PR-050 | A scenario that quotes the developer's old text | 2026-12-28 16:16 | FR-061 barred copied text from 2026-12-28 21:06 |
| PR-054 | The records are listed as open questions | Before acceptance | The maintainer accepted both records on 2026-12-29 |

**Correction:** fix the four, then search every planning document for text the narrower scope contradicts.

## Simpler designs we considered

1. **Use the approved isolation to replace other checks.** Recommended, as causes B and E describe.
2. **Drop the account-name check on saved text (PR-051).** Recommended. Another person's account already ends the run, so the check can only match the developer's own names. `never_write` and the reminder stay.
3. **Drop the optional `difftastic` check (PR-037).** Recommended. No requirement names it. For languages other than Python, the developer is asked whether anything required the change, which FR-028 already needs.
4. **Defer whole features, such as `discard` or Gerrit in the example.** Not recommended. Accepted requirements need each one.

## Every finding

"Case" means a new or extended case in the test plan. "Design" means a change to the plan, the data model, or a contract, with its test.

| Finding | Cause | Proposed disposition |
| --- | --- | --- |
| PR-001 | B | Design: `save` writes only what was displayed. Case for threat T5 |
| PR-002 | A | Case: any answer but `send` sends nothing, and nothing is prepared before it |
| PR-003 | A | Cases for a correct candidate, a wrong interpretation, a miss, and an unmatched candidate |
| PR-004 | Separate | Add `uv run wfctl check config` to the completion criteria |
| PR-005 | Separate | Decided by the maintainer: local offset or UTC, whichever leaves the change out. Case for each side |
| PR-006 | A | Case: `came_from` missing or `not sure` |
| PR-007 | A | Case: the report shows the changes against a candidate |
| PR-008 | A | Case: one statement of each label |
| PR-009 | A | Case: ten questions, and eleven |
| PR-010 | A | Case: a finished report lists refused projects and left-out changes |
| PR-011 | A | Name the three required permissions in O4 and C3. Case: the scripts publish nothing |
| PR-012 | A | Case: an ended permission and a deletion request in the stop note |
| PR-013 | A | Obligation and case: a review whose code is missing |
| PR-014 | A | Cases: folder permissions, its location in the report, and the backup line |
| PR-015 | A | Cases: size, license headers, counts, and issue text kept out |
| PR-016 | B | Design: `_prepare.py` writes only what the approved list holds. Case compares the two |
| PR-017 | A | Case: a listed fork is left out for every reason its project is |
| PR-018 | A | Case: "not sure" and a blank answer about an account |
| PR-019 | A | Cases: an undated AI sign, and one only on later work |
| PR-020 | A | Case: the developer claims part of a commit |
| PR-021 | A | Case: the swap test from the level-3 record |
| PR-022 | A | Case: each of the three limits is applied only in `_rules.py` |
| PR-023 | Separate | C51 checks the agent's own explanations. C66 checks only the format |
| PR-024 | A | C52 runs the project's checks and compares shared files. Case for the opening line |
| PR-025 | Separate | List all nine approved runs beside their cases |
| PR-026 | F | Obligation and case: one private solo project is allowed |
| PR-027 | A | Case: a commit message that claims a confirmed preference |
| PR-028 | A | Case: a description that names a saved rule and a rejected one |
| PR-029 | A | Case: the earlier rejection is shown |
| PR-030 | A | Case: a finished `SKILL.md` without its report |
| PR-031 | D | Design: say which files show a saved session. Case with other files only |
| PR-032 | B | Design: the evidence is read-only for the agent. Case tries to change it |
| PR-033 | Separate | Cases: rewrapped text, a change of case, and seven words |
| PR-034 | E | Removed if the agent ends with `analyze`. Otherwise, a case for a reused process ID |
| PR-035 | E | Same for `state.json`. Cases for malformed decisions and exports either way |
| PR-036 | Separate | Decided by the maintainer: Linux only. Remove macOS from the plan |
| PR-037 | Separate | Drop the optional check |
| PR-038 | A | Case: a Gerrit export outside the example is refused |
| PR-039 | Separate | Cite SC-008 and SC-009 |
| PR-040 | Separate | Split C47 |
| PR-041 | Separate | Design: refuse a shallow or partial clone, and compare each export with a full list of pull request numbers. State what can't be detected. Cases for each |
| PR-042 | C | Design: the choice record |
| PR-043 | C | Design: the result each candidate type needs. Case: three choices shown only in words don't support a pattern |
| PR-044 | C | Design: early AI help, and the kinds of stop note |
| PR-045 | E | Design: take the lock before any cleanup. C31 checks that the first run is intact |
| PR-046 | D | Design: the tested agent entry, and a step that adds one after the first approved run |
| PR-047 | D | Design: how the agent is told to use the skill |
| PR-048 | F | Drop both runs, as the maintainer approved |
| PR-049 | Separate | Design: how names are replaced, and which synced folders are recognized |
| PR-050 | F | Reword the scenario to plain words and the commit ID |
| PR-051 | Separate | Drop the account-name half of the check |
| PR-052 | Separate | Add the required list and the new source list to both messages |
| PR-053 | Separate | Map the new folder in `changed_tests.py` |
| PR-054 | F | Delete the answered question |

## What stays the same

1. All 11 acceptance criteria, word for word. The test plan was written for 7 of them, so the 4 added on 2026-12-29 need obligations too.
2. The filesystem isolation stays a separate decision from those 4 criteria.
3. #1371's approved procedure.
4. The revised permissions record and its threat model go to the maintainer for acceptance.

## Where this differs from the current rules

The current guidance for plan findings doesn't allow two parts of this strategy, and #1346 proposes to change that. Until then, the maintainer's yes to this strategy has to cover both for this plan:

1. **Fixing gaps no reviewer reported.** `test-planning` changes the plan only for findings it's given and inputs that changed. This strategy also adds cases for the parts found under cause A. Each one is listed in the reply, so the next reviewer can see why it was added.
2. **One correction for several findings.** `/plan-review` says never to fix two findings of one rule in one step. Causes B to E each get one correction, and it's recorded under every finding it settles.

## Order of work

1. Finish the design corrections (B to E, PR-041, and PR-049), since they decide some of the cases.
2. Clear out the old text (F).
3. Go through the requirements one part at a time (A), with the 4 new criteria.
4. Fix the rest of the separate defects.
5. Before the next review, check that every row above is done, and follow each design correction from its first step to its result.

The maintainer agreed to this strategy on 2026-12-29, with both exceptions, for this plan only.

## What was done

All 54 findings are corrected, and the round records name the file that settles each one. The second plan review hasn't checked them yet.

These changes settle something no reviewer reported:

| Change | Why it was added |
| --- | --- |
| C78, O79 | FR-023: the report never calls a preference original or lasting on old work alone |
| C109, O39 | FR-035: each rule is shown beside the developer's recorded words |
| C3 | FR-006: model analysis granted for another model is a missing permission |
| C27 | FR-022: a stop, a crash, and lost evidence don't print the list of what can't be removed |
| C38 | FR-024 and FR-028: the agent's instructions ask each question those requirements name |
| C41 | FR-071: a run where every rule is rejected leaves no `SKILL.md` |
| C101, O77, threat E3 | An agent that shares the terminal could type `save` for the developer. Found while correcting cause B |
| C107, O20 | An agent started by hand could recreate `run/`, and the next start must not delete finished files because of it. Found while correcting cause E |
| O64 to O70 and O81, with C91 to C98 and C113 | The four new criteria and the separate isolation decision |

Two parts still depend on something nobody has tried, since bubblewrap isn't installed here: that it works around an actual agent, and that the agent ends when `analyze` does. The second one has a fallback, which finds the process that holds `run/agent.lock` open. No process ID is saved either way.
