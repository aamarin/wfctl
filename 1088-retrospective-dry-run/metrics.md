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

## Round after the PR opened (2026-12-09)

CodeRabbit left 3 comments on PR #1101. Two were about the procedure: no step marks a new cycle as started, and step 4 reads as one evidence packet per finding when the dry run wrote one per case. The third was the repeated attribution item already listed above.

I fixed the two procedure comments in commit 0f30e3ab and ran one round of each group on it: 3 security and 3 code reviewers, all Claude, since Codex was out of credits and Copilot over its monthly quota. Security found nothing. Two of the three code reviewers found that the new step 2 starts a new cycle even when the current one is still in progress. R1 is in progress until the maintainer decides findings 3 and 8, so a session after `next_due` would rename R1 to R2 and lose which cycle the outstanding work belongs to. The fix had introduced the defect.

The reviewers also raised 7 other findings. Three were gaps already listed above. The other four were new: a second cycle's attributions would report R1's 17 items as missing, an attribution with no proposed answer stops with a traceback, no step says where the checkpoint edit is saved, and "one month later" in step 8 doesn't say later than what.

The maintainer decided to stop. Commit 0f30e3ab was dropped before it was pushed, so the branch stays at the signed-off 59bbe603, and the three CodeRabbit comments were answered without a change.

| | Reviewers | Tokens (harness total per agent) |
|---|---|---|
| Security run 5 | 3 | 242,558 |
| Code run 5 | 3 | 272,794 |
| Total | 6 | 515,352 |

These totals are the harness's per-agent token counts, which include cache reads, so they aren't comparable with the output-token column in the table above. The main session's share wasn't measured.

### Attribution of the step 2 defect

1. Origin: design. The procedure doesn't say how one cycle hands off to the next, because the checkpoint's location and the ledger format (finding 8) aren't decided.
2. Where it should have been detected: before the fix was written, when the review comment was read. The comment asked for a change to cycle handling, which depends on that open decision.
3. Where it was detected: the code review group, run 5, by 2 of 3 reviewers.
4. Introduced by an earlier fix: yes, commit 0f30e3ab, which answered a CodeRabbit comment.
5. Evidence: commit 0f30e3ab's diff, and reports c1 and c2 of code run 5 in the state repository.

Every other finding in the round traces to the same open decision. Fixing more wording wouldn't settle it, so each round would find the next symptom.

### Proposal

When a review comment asks for a change that depends on a decision the maintainer hasn't made, the agent replies that it waits on that decision instead of fixing it. This belongs with the skills for receiving and reconciling review comments, so its owner is #1065. The maintainer approves it before any skill changes.
