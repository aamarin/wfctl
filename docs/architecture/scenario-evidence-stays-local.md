---
status: accepted
diagram: data-flow
governs: design-method, session-continuity, evidence-and-derivation
supersedes: scenario-secrets-removed-first
---

# Scenario evidence stays local, and only fixed results sync

## Decision

The live scenario runner keeps each attempt's full, unmodified evidence in wfctl's private folder on the machine that ran it. Beside it, the runner saves one record for each run, and every field in the record is a number within limits, a hash, a date, a yes or no, or a name from a list in the runner's code. The one exception is the name of the model the maintainer asked for, which has to match a fixed pattern. No hash or ID comes from a session. Git provides the commit IDs, and `wfctl install-skills` writes the hash of the installed instructions before the first session starts. The runner works out every other hash and ID itself. The only values it copies from Claude Code are its version number, each session's cost, rounded to 4 decimals, and the date in the model's name. It keeps one only if it's within limits. The record is the only file that syncs, and it goes only to the private repository the maintainer already named for measurements (`measurements-stay-private.md`). If no repository is named, or wfctl refuses it, the record stays on the machine.

## Boundary

![Evidence stays on the machine that ran it, and only the record goes to the private repository.](drawings/scenario-evidence-stays-local-data-flow.svg)

A solid arrow is a write or a call, and a dotted arrow happens later. The red edges are what the runner and the sync refuse. A green circle is a threat they catch, a dashed amber circle is one we accept, and a blue square is ordinary work they must let through. The codes are in the threat model below.

## Context

`scenario-secrets-removed-first.md` stores full evidence in the state folder, which a hook pushes at the end of every Claude Code session. The search for secrets is then the only step between a session and a push, so it has to find every secret in any text an agent can produce. Security reviews kept finding text it missed, up to the eighth and last authorized round. The maintainer decided on 2026-12-31 to stop extending the search and to change where evidence is kept.

The results still have to outlive the machine, and a report on another branch or machine has to show them. A result doesn't need the evidence's words for that. In a trial on the 258 saved examples, a record with only fixed fields gave the same result as the full evidence every time. It also did in 9,900 made-up histories of rechecks.

A record holds costs and times, so it's a private measurement. `measurements-stay-private.md` keeps measurements out of the state repository, the spec store, and the code repository, and wfctl already has the sync that enforces this. The runner uses that sync and adds no privacy check of its own.

The runner's other protections stay. A session gets only the listed variables from your environment, and a cleanup command ends it if the runner is killed.

wfctl is responsible for what its own collection, storage, and sync disclose by accident. The session still runs under the maintainer's account, so the operating system doesn't separate the agent being tested from the maintainer's other files, the evidence, or the network. In a trial on 2027-01-01 with a stand-in for the model and made-up files, a session of scenarios 10 to 12 had read and write access to saved evidence and results. A session of scenarios 1 to 9 could still open a login file with its Read tool. #1536 looks at whether a boundary around the session is worth building.

## Threat model

### Defends against

Text from a session that leaves the machine through a record, whether an agent printed it, a program in the session wrote it into Claude Code's output, or a person quoted it in a note. It also covers a record or its costs going to a place that can be public, a private folder that would sync, a runner that's killed, and a result that claims more than its evidence shows.

It doesn't protect the evidence or the record from programs that run under the maintainer's own account, and the agent being tested is one of them.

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
10. (I10) A private repository setting that leads to the state repository, the spec store, or the code repository, even if it was right when it was saved: `git remote set-url origin <the spec store's address>`
11. (I11) A private repository path in a manifest that Git tracks, since someone else could have written it: `git add -f .wf-skills-manifest.json`
12. (I12) A cost in the public summary: `wfctl store specs`
13. (T1) Evidence that changed after the run, which can't count as checked again: `echo '{}' >> session-1.jsonl`
14. (T2) A comparison of results that came from different checks: `python -m live_scenarios compare <run> <run>`

### Accepts

1. (I13) A credential in the local evidence, such as from an agent that opens the maintainer's own files by full path: `cat /home/<user>/.config/gh/hosts.yml`
2. (I14) Another program under the maintainer's account that reads evidence, or copies it somewhere else: `cp -r <evidence> <state folder>`
3. (I15) A Claude login the maintainer set, which has no known end and can stay in the evidence: `export CLAUDE_CODE_OAUTH_TOKEN=<token>`
4. (I16) A private repository that the maintainer named and that is public, or becomes public later: `gh repo edit --visibility public`
5. (T3) An agent, including the one being tested, or a person that sets out to change saved evidence or a record: `python rewrite.py <evidence> <record>`
6. (D1) A lost machine or a deleted folder, which takes the evidence with it: `rm -r <evidence>`

For I13, only the maintainer's account can read the folder, and the credential is already in a file that account can read. What the agent reads also goes to the model, and the agent can use the network, so it can send out anything it opens. The README says to replace a credential that shows up in the evidence. For I14, #866 covers an agent that prints secrets, and #1490 covers other writes to the state folder. For I15, the plan warns before the run starts. I16 is the limit `measurements-stay-private.md` already accepts, and the record holds results and costs but nothing a session wrote. T3 is the limit `scenario-results-from-evidence.md` accepts. It can hide a failure. It can also put a short credential in a record that syncs, since a hash field takes any 40 or 64 hex characters. Both take a deliberate edit, because no hash, ID, or finding number in a record comes from a session. For D1, the recorded results survive only if a private repository is named and the record was sent.

### Must let through

1. (L1) A result on a machine without the evidence, the same as the one that was recorded: `python -m live_scenarios report <run>`
2. (L2) A run on a machine with no private repository named, whose record stays there: `wfctl measurement-repo --unset`

## Direct baseline

Keep evidence in the synced state folder, and list the text the search misses as a limit. This needs no new code, and evidence can be checked again on any machine. However, a token in one of those forms would be pushed with nobody looking first, and Git history would keep it.

## Owns truth

The maintainer owns "may this leave the machine?" The runner can't answer it for free text, because its search shows only that it found nothing it recognizes. Accepting this record answers it once, for a short list of fields.

The maintainer also owns "is this repository private?" wfctl can't tell for every Git host, and the answer can change after a push. Naming the repository is the maintainer's answer. wfctl refuses the ones it can show are wrong.

The runner owns "does this value belong in the record?" The agent under test shouldn't answer, since its own output is what's being kept out.

## Considered

- **Clean the evidence and sync it.** Evidence survives a lost machine. We didn't choose this because the search would have to recognize every secret, and the reviews showed that it can't.
- **Save only the results.** This keeps no credential anywhere. We didn't choose this because fixing a check would mean paying for the runs again.
- **Clean the evidence before keeping it here.** A credential would be less likely to stay on the disk. We didn't choose this because removal changed what a check found in 40 of 1,947 comparisons, and an attempt that couldn't be cleaned was lost. It would also keep about 1,250 lines of code to protect a copy that never leaves the machine.
- **Remove only the logins the runner knows.** This covers the likeliest credentials. We didn't choose this because removing one still changes files, hashes, and Git objects, which is where most of the complexity was.
- **Send the record through the state repository.** It syncs on its own, and other machines already have it. We didn't choose this because `measurements-stay-private.md` keeps measurements out of it, and a script the maintainer runs pushes it with no check by wfctl.
- **Ask GitHub whether the repository is private before each send.** This branch had such a check for the state repository. We didn't choose this because it works on one Git host only, and it would be a second privacy check beside the one measurements use.
- **Search the record with gitleaks too.** We didn't choose this because the runner copies only a cost and a date from a session, so the search would add a dependency and find nothing. It also couldn't tell a key written as hex from a hash.

## Consequences

1. Losing the machine loses the evidence. Nobody can check those results again or compare them, even if their record was sent.
2. If no private repository is named, losing the machine loses the results and costs too.
3. If a send fails, the run still counts, and its record stays here. The next run or recheck sends it.
4. The state folder gets nothing from the runner, so nobody has to decide whether the state repository is private enough for it.
5. No attempt is lost because its text can't be searched, and the runner no longer needs gitleaks.
6. A credential an agent exposed stays readable on this disk, by any program that runs under the maintainer's account, until the maintainer deletes the run's folder.
7. Nothing deletes old evidence, and the files aren't encrypted. The maintainer can delete a run's evidence at any time and keep its record.
8. The record is only as trustworthy as the programs that run under the maintainer's account. Someone who has to rely on a result reads its transcript.

## Log

- 2026-12-31  proposed    — #1432: the maintainer approved keeping full evidence on one machine and syncing only fixed results, through the protection measurements already have
- 2026-12-31  accepted    — approved at the permission prompt · drawing drawings/scenario-evidence-stays-local-data-flow.svg sha256:2aff3b00f1de
- 2027-01-01  amended     — #1432: T3 also covers an edit to a finding's number or ID, and a lost machine ends comparisons with its runs
- 2027-01-01  amended     — #1432: the maintainer accepted deliberate edits to saved evidence and records as a limit, including by the agent being tested and including a short credential in a hash field
- 2027-01-01  amended     — #1432: the decision names the three values a record copies from Claude Code, and says what each field can hold and where each hash and ID comes from
- 2027-01-01  accepted    — approved at the permission prompt · drawing drawings/scenario-evidence-stays-local-data-flow.svg sha256:2aff3b00f1de
