---
status: proposed
diagram: data-flow
governs: design-method, session-continuity
supersedes: scenario-secrets-removed-first
---

# Scenario evidence stays local, and only fixed results sync

## Decision

The live scenario runner keeps each attempt's full evidence in wfctl's private folder on the machine that ran it. The synced state folder gets one record for each run, and every field in it is a number within limits, a hash, a date, or a name from a list in the runner's code. No field can hold text from a session. A report says whether each result was only recorded or was checked again from the evidence on this machine.

## Boundary

![Evidence stays on the machine that ran it, and the synced record holds only fixed fields.](drawings/scenario-evidence-stays-local-data-flow.svg)

A solid arrow is a write or a call, and a dotted arrow happens later. The red edge is what the runner refuses. A green circle is a threat the runner catches, a dashed amber circle is one it accepts, and a blue square is ordinary work it must let through. The codes are in the threat model below.

## Context

`scenario-secrets-removed-first.md` stores full evidence in the state folder, which a hook pushes at the end of every Claude Code session. The search for secrets is then the only step between a session and a push, so it has to find every secret in any text an agent can produce. Security reviews kept finding text it missed, up to the eighth and last authorized round. The maintainer decided on 2026-12-31 to stop extending the search and to change where evidence is kept.

The results still have to outlive the machine and compare across branches and machines. A result doesn't need the evidence's words for that. In a trial on the 258 saved examples, a record with only fixed fields gave the same result as the full evidence every time. It also did in 9,900 made-up histories of rechecks.

The runner's other protections stay. A session gets only the listed variables from your environment, and a cleanup command ends it if the runner is killed. The runner saves everything the session did. A recheck counts only when the evidence's digest matches the one in the record.

## Threat model

### Defends against

Text from a session that reaches the synced folder, whether an agent printed it, a program in the session wrote it into Claude Code's output, or a person quoted it in a note. It also covers a private folder that would sync, a runner that's killed, and a result that claims more than its evidence shows.

It doesn't protect the evidence from other programs that run under the maintainer's own account.

### Must keep catching

1. (I1) A variable that isn't on the runner's list and reaches a session: `OTHER_SERVICE_KEY=<value>`
2. (I2) Session text in a field that Claude Code reports: `{"subtype": "init", "model": "<token>"}`
3. (I3) Session text in the reason an attempt stopped: `{"type": "result", "subtype": "<token>"}`
4. (I4) A number with enough digits to hold data: `{"total_cost_usd": 0.4839201748392017}`
5. (I5) A field that the record's format doesn't list: `{"evidence": "<token>"}`
6. (I6) A recommendation's note, which stays with the evidence: `python -m live_scenarios recommend <attempt> <check> <step> pass --note "<token>"`
7. (I7) A private folder that's inside the state repository: `WFCTL_STATE_DIR=$XDG_STATE_HOME`
8. (I8) Evidence that another wfctl sync would pick up: `mkdir -p subagents/measurement`
9. (I9) A runner that's killed, which must leave no session running and no login file: `kill -9 <runner>`
10. (T1) Evidence that changed after the run, which can't count as checked again: `echo '{}' >> session-1.jsonl`
11. (T2) A comparison of results that came from different checks: `python -m live_scenarios compare <run> <run>`

### Accepts

1. (I10) A credential in the local evidence, such as from an agent that opens the maintainer's own files by full path: `cat /home/<user>/.config/gh/hosts.yml`
2. (I11) Another program under the maintainer's account that copies evidence somewhere else: `cp -r <evidence> <state folder>`
3. (I12) A Claude login the maintainer set, which has no known end and can stay in the evidence: `export CLAUDE_CODE_OAUTH_TOKEN=<token>`
4. (I13) A state repository that's public, which shows results and costs: `gh repo edit --visibility public`
5. (T3) An agent that sets out to rewrite both the evidence and the record: `python rewrite.py <evidence> <record>`
6. (D1) A lost machine or a deleted folder, which takes the evidence with it: `rm -r <evidence>`

For I10, only the maintainer's account can read the folder, and the credential is already in a file that account can read. The README says to replace a credential that shows up there. For I11, #866 covers an agent that prints secrets, and #1490 covers other writes to the state folder. For I12, the plan warns before the run starts. For I13, the record holds nothing from a session, and #1358 owns whether the repository is private. T3 is the limit `scenario-results-kept-with-state.md` already accepts. For D1, the recorded results are still in the state repository.

### Must let through

1. (L1) A result on a machine without the evidence, the same as the one that was recorded: `python -m live_scenarios report <run>`

## Direct baseline

Keep evidence in the synced folder, and list the text the search misses as a limit. This needs no new code, and evidence can be checked again on any machine. However, a token in one of those forms would be pushed with nobody looking first, and Git history would keep it.

## Owns truth

The maintainer owns "may this leave the machine?" The runner can't answer it for free text, because its search shows only that it found nothing it recognizes. Accepting this record answers it once, for a short list of fields.

The runner owns "does this value belong in the synced record?" The agent under test shouldn't answer, since its own output is what's being kept out.

The machine with the evidence owns "does this result still hold under today's checks?" Another machine can't answer, because it has only what was recorded.

## Considered

- **Clean the evidence and sync it.** Evidence survives a lost machine. We didn't choose this because the search would have to recognize every secret, and the reviews showed that it can't.
- **Save only the results.** This keeps no credential anywhere. We didn't choose this because fixing a check would mean paying for the runs again.
- **Clean the evidence before keeping it here.** A credential would be less likely to stay on the disk. We didn't choose this because removal changed what a check found in 40 of 1,947 comparisons, and an attempt that couldn't be cleaned was lost. It would also keep about 1,250 lines of code to protect a copy that never leaves the machine.
- **Remove only the logins the runner knows.** This covers the likeliest credentials. We didn't choose this because removing one still changes files, hashes, and Git objects, which is where most of the complexity was.
- **Search the synced record with gitleaks too.** We didn't choose this because no field can hold a token, so the search would add a dependency and find nothing.

## Consequences

1. Losing the machine loses the evidence. The results, setup, and costs survive, but nobody can check those results again.
2. Two runs on different machines compare when both have results from the same version of the checks. Each machine can recheck its own run first, so no evidence has to move.
3. No attempt is lost because its text can't be searched.
4. The runner no longer needs gitleaks, and it no longer asks GitHub whether the state repository is private.
5. Checks run on the evidence exactly as the session left it, so no check waits for a person because text was removed.
6. Nothing deletes old evidence. The maintainer can delete a run's folder, and its results stay.

## Log

- 2026-12-31  proposed    — #1432: the maintainer asked for a design that keeps full evidence on one machine and syncs only fixed results
