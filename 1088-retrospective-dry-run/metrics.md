# Metrics for 1088-retrospective-dry-run

These are measured from this session's Claude Code transcripts with `tok3.py` (usage per assistant message, counted once per message ID). Phase 1 is the retrospective, 15:22 - 16:17 UTC. Phase 2 is the review panel, the fixes, and the full verify, 16:17 - 17:01 UTC. Input tokens outside the cache were under 1,500 in every row, so they're left out.

## Tokens

| Phase | Who | Calls | Output | Cache reads | Cache writes |
|---|---|---|---|---|---|
| 1 retrospective | main session | 308 | 84,233 | 12,597,279 | 260,716 |
| 1 retrospective | 8 subagents (ledger, proposers, challengers, resume test) | 548 | 106,762 | 8,669,987 | 876,491 |
| 2 review panel | main session | 576 | 79,777 | 34,320,238 | 309,271 |
| 2 review panel | 24 reviewers (3 per run, 8 runs) | 1,348 | 344,433 | 28,367,328 | 2,190,593 |
| Total | | 2,780 | 615,205 | 83,954,832 | 3,637,071 |

Each reviewer used about 90,000 - 122,000 tokens by the agent's own count, and 45 - 100 tool calls.

## Review panel

Both groups ran 4 rounds, the cap. Each run had 2 Claude reviewers, 1 Claude stand-in for Codex, and 1 empty Codex slot, since Codex was out of credits and Copilot over its monthly quota. No run completed.

| Run | Head | Security verdicts | Code verdicts | Code findings (warning / nit) |
|---|---|---|---|---|
| 1 | adc67fc / bbbd43e | 3 Approve | 1 Request changes, 2 Approve | 8 / 12 |
| 2 | 234339f | 3 Approve | 2 Request changes, 1 Approve | 5 / 9 |
| 3 | 70aa19d | 3 Approve | 3 Request changes | 5 / 11 |
| 4 | 59bbe60 | 3 Approve | 1 Request changes, 2 Approve | 4 / 5 |

Counts are per report, so a finding two reviewers raised counts twice. After merging duplicates, the code group raised 45 findings: 39 applied, 3 rejected (the same `main()` length nit), and 5 from run 4 left open at the cap. The security group raised no findings. Its run 1 notes led to the fixes in bbbd43e.

Every code round after the first found a gap in the previous round's fix. Run 2 found that the group filter added in 234339f ignored each finding's group. Run 3 found that 70aa19d's filter could drop security findings. Run 4 found that 59bbe60's second checkpoint entry could count a finding with no group twice.

## Run 4's open findings

Code run 4 found five gaps in `1088-extraction.py`. None of them changes today's counts, since all three run 4 reviewers ran the script and got the scan's digest. They matter only once the next cycle adds a second ledger for a case:

1. A `ledger-json` finding with no `group` counts in both the code and the security group.
2. Two ledgers for the same case and group aren't checked against each other for overlapping runs or reused IDs.
3. A ledger that lists runs outside the processed range isn't flagged, so the next cycle could read those runs again.
4. A repeated attribution item isn't rejected, so it inflates the totals.
5. A digit character such as "²" stops the script with a traceback instead of a message.

The maintainer decided on 2026-12-09 to leave them unfixed and unfiled. Each round's fix had caused the next round's finding, and the checks guard a ledger layout that finding 8 hasn't settled. If the next cycle uses only `ledger-json`, findings 2 and 3 no longer apply. They stay here as evidence of the fix-introduced pattern this retrospective measures.

## Time

Phase 1 took 55 minutes, 37 of them waiting at a permission prompt. Phase 2 took 44 minutes, including a 9-minute full verify.
