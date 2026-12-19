# Two past deliveries: what was missed (C21)

## Short version

Fewer gaps were silent than the earlier notes suggest. #1212 mostly disclosed its stale live check and fixed it before merge. It did leave some proof unrefreshed or out of the PR, and one issue open. #1181 was openly partial. Its main silence was tying failed scenarios to the criterion they left unmet. The new checks would surface some of this. A criterion with nothing planned for it is now flagged in plan review, before code. Neither check reads pass or fail, and neither blocks a merge.

## #1212 (PR #1276)

1. **Live check output in the PR (accidental).** Promised in the issue. The PR says it passed at `0df00de9` but shows no output. The log is only in the spec folder. The test plan also promised the results of three other walkthroughs, and the PR has none. Earliest: PR opened 12-17. Step: writing the PR. New checks: neither.

2. **Three walkthroughs never rerun (accidental).** Upgrade instructions, shared handoff and hook timing ran at `a6c3ecdf` on 12-15. Code changed afterwards, including when approvals end (`92c77ce3`). Step: `pre-open`. New check: surfaces it.

3. **Live check going stale (disclosed, then fixed).** Approval steps ran at `6b3f5401`, then code changed. The PR said so when it opened and again after a later run, and the final run was on `0df00de9`. The test-plan row still says `6b3f5401`. New check: would list it as "not run", because the row says "passes at" and the check looks for "ran at".

4. **Reused branch name keeps old handoff and review history (intentional).** The criteria promised only that approvals and extra rounds don't carry over. Disclosed, #1279. New checks: neither.

5. **Rename miscounts (partly intentional).** An interrupted review could give back a used round. It had no test-plan case, was found in code review, and was fixed. A second, stricter miscount was deferred by the maintainer (#1272). New checks: neither, since they stop at "this criterion has an obligation".

6. **#1132 still open (accidental).** The PR said to close it by hand. It hadn't been by 12-19. New checks: neither.

## #1181 (PR #1257)

The PR said "Part of #1181", so open work was expected.

1. **Maintainer's blind reading and the pilot (intentional).** Both disclosed. New coverage check: would flag the pilot unless it had an obligation or was escalated to you.

2. **Five failed scenarios (accepted by maintainer, 12-16).** Situations 3 and 6 are the ones meant to show the "material vs optional, rounds vs acceptance" criterion. So that criterion is unmet. The issue says accepted failures aren't evidence, but the PR doesn't name the criterion. New checks: neither. The criterion has an obligation, and a failed run counts as run.

3. **Only five of the skills that ask questions use the rules (intentional).** Disclosed, #1260, later folded back into #1181. New checks: neither.

4. **Scenarios not all run on the final version (disclosed).** New stale check: surfaces it, if rows say "ran at".

5. **Smaller evaluation dropped some behaviour (partly disclosed).** The scope proposal listed what it wouldn't show. The PR repeats restart and other agents, but not behaviour after an agent accepts or is refused a record. New checks: neither.

6. **Priority and agreed order (delivered).** See below.

## Where both new checks have limits

- Coverage works only if `agreed-scope.md` is saved and each obligation names `AC<n>`. Neither delivery had either. A separate scope check (#1183, merged after both) now reports a missing or changed scope.
- It checks that an obligation exists, not that it is good or passed.
- The stale check trusts the agent's `ran at` entry. It ignores changes to tests, docs and release notes.
- A script standing in for an agent, as in the handoff walkthrough, looks the same as a real run.

## Wrong or unverifiable in the earlier notes

- **Wrong:** #1181's priority criterion was lost. #1155 recorded the priority on 12-15, the order was posted on #1181 the same day, and the test plan gained a completion line. Those were agreements between agent sessions that you hadn't reviewed.
- **Wrong:** #1212's late "other branch's blocker" criterion slipped past plan review. It was added after the test plan was reviewed, and got a failing test the next day (`a5266d87`).
- **Misleading:** the stale live check reads as a miss. The PR disclosed it.
- **Outdated:** #1183 is no longer open.

## Evidence I don't have

- Private session conversations. Several of your decisions are only relayed by agents.
- Agents and you post under one account, so authorship of tracker comments can't be proven.
- Whether you approved #1279's deferral beyond merging, approved the final rule wording for #1181, or have since done the blind reading.
