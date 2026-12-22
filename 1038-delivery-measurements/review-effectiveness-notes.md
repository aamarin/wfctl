# Review effectiveness notes: the two attribution defects behind ade0c22d

These notes keep the evidence for #1038's evaluation of review effectiveness and of defects that a correction introduced. They record what happened on this branch, judge no reviewer, and change no figure.

## The two defects

1. **The damaged-record credit (test C65).** In a shared folder, a fixed finding whose round has no table record counted as the branch's fix. This happens only when the round's `finding-table` line in `measurement-records.jsonl` is damaged and the round file is gone, since a fresh read restores the table.
2. **The dropped unknown fix (test C66).** In a shared folder, a fix in a round of unknown ownership was dropped from the group's unknown counts, and the round's row showed it as a plain fixed count.

Commit ade0c22d fixed both, and daa5ce7d added the failing tests first. A third gap in the same area, the report showing nothing for the C65 round, was found by code run 008 and fixed in 8d8edbe7 (test C67, in 8eca1e75).

## First identification and the round that caused the correction

| Defect | First identified | Correction prompted by | Fixed in |
| --- | --- | --- | --- |
| Damaged-record credit | Security run 008, head 1a3decb4: s3 Finding 3 (Low), with the correct fix, and s2's path table, which listed it without raising it | Security run 011, head c2b92253: s2 Finding 1 (Low) | ade0c22d |
| Dropped unknown fix | Security run 011, head c2b92253: s1 Finding 2 (Low) and s4 Finding 1 (Medium, Codex) | Security run 011 | ade0c22d |
| Damaged round missing from the report | Code run 008, head ade0c22d: c1/2, c2/1, c3/1 (NIT) | Maintainer review of the deferral against FR-010, 2026-12-22 | 8d8edbe7 |

Security run 011 didn't discover the damaged-record credit. It found again a defect that security run 008 had already identified and solved on paper, and its finding is what led to the fix. Only the dropped unknown fix was new in run 011.

## Where each defect came from

We replayed both test shapes against every fix commit on the branch, using the test helpers from 02d271a0 and the code from each commit.

| Commit | C65: group `fixed`, `unknown_fixed` | C66: group `fixed`, `unknown_fixed`, round 2 row `fixed` |
| --- | --- | --- |
| 79a640ed (first ownership marks) | 1, none | 0, none, 1 |
| 0afb3535 through 1a3decb4 | 1, none | 0, none, 1 |
| c58a02cb (first `unknown_fixed`) | 1, 0 | 0, 0, 1 |
| 821045f9, dda73c80 | 1, 0 | 0, 0, 1 |
| ade0c22d | 0, 1 | 0, 1, 0 |

1. **The damaged-record credit came in with 79a640ed** (2026-12-21 16:21), the commit that first marked rounds as confirmed or unknown. The confirmed figures left out the rounds marked unknown, so a round with no mark at all defaulted to confirmed. No later correction introduced it, and none removed it until ade0c22d. It broke FR-003 from the start, since a round counts only on its own event.
2. **The dropped unknown fix's behavior also dates from 79a640ed,** where an unknown round's findings counted only in the group's `unknown`, as the design said then. It became a defect when FR-022 arrived with c58a02cb (stored in the spec on 2026-12-22 00:41), which says every shared-folder fix reads as an unknown fix and is never dropped. c58a02cb, 821045f9, and dda73c80 applied the new fix rule only to the rounds marked confirmed. That makes it a gap a requirement change left behind, rather than a defect a code fix introduced.

Every security and code run on this branch reviewed a head that contained 79a640ed: security runs 001 - 011 (heads 0afb3535 to c2b92253) and code runs 001 - 007 (heads 0afb3535 to 833f10b4). For the dropped unknown fix, the runs that could judge it against FR-022 are security runs 009 (e095f5f0), 010 (5ce0e7a4), and 011 (c2b92253).

## Three methodology failures

### 1. A valid finding and its correct fix were found in an incomplete review and never carried forward

Security run 008's s3 raised the damaged-record credit as Finding 3 and recommended the fix ade0c22d later made: "have readers select by `mark == confirmed` instead of excluding by `mark != confirmed`". s3 also called it "the shape that keeps letting this class of defect through". Run 008 never completed, since a reviewer slot didn't report. As a result, wfctl recorded none of its findings, and the brief that later reviewers read lists run 008 as "findings unrecorded". The recommendation reached no later reviewer and no fix decision, and the next three fixes (c58a02cb, 821045f9, dda73c80) kept reading rounds by exclusion. Security runs 004 - 009 all ended this way.

Existing issue: #1366, "Preserve findings from incomplete review runs without granting approval", which cites this case. Its acceptance criteria already cover keeping the earliest detection and the later reports of one defect without double-counting it.

### 2. A finding was dismissed as theoretical without checking it against an acceptance requirement

Both run 008 reviewers judged the damaged-record credit reachable only through a hand-edited records file. s2 left it out of its findings, and s3 recommended no separate fix. The maintainer's rule leaves such findings unfixed unless they break an explicit requirement, and nobody checked this one against FR-003, which it broke, or later FR-022. Security run 011's s2 made the same reachability call and still classified it as a requirement breach, since FR-022 says "every". The same pattern repeated in code run 008: three reviewers rated the missing report line a NIT reachable only through a damaged file, and it broke FR-010.

Existing issue: #1298, "Agents follow the review finding guidance in live runs", which owns how a finding is judged (#1366 defers that part to it). Its item 3 records an agent that deferred a finding without opening the README it breaks, which is the same failure in another form.

### 3. A changed requirement created a coverage obligation that tests and later reviews didn't verify

FR-022 changed the fix rule for every shared-folder fix, but the code, the test plan, and the reviews applied it only to rounds marked confirmed. The test plan's O44 row didn't name unknown rounds until security run 011. No test built a fix inside an unknown round, and the test helper `a_round_table` always writes a table with its findings, so no test could build the damaged shape either. Security runs 009 and 010 reviewed heads that carried the new FR-022 and didn't check the unknown-round reader against it. The maintainer's focus list named "missing round record", and reviewers read it as a whole round missing.

Existing issue: #986, "Test planning misses unchanged code a change can still affect", which asks the planner to list the readers of what a change modifies and cover each one. Here the unchanged reader was the unknown-round path, and the change was a requirement rather than code.

## Three defects CodeRabbit found after the sign-off at d9fb203a

CodeRabbit reviewed d9fb203a after the maintainer signed it off and raised four findings. Three broke an acceptance requirement and were fixed in this PR, with a failing test first. The fourth, records left behind when the measurement moves to another folder, was already tracked as #1364, and its scope now covers both directions.

| Defect | Requirement it broke | Test | Fix | Where it came from |
| --- | --- | --- | --- | --- |
| A branch named `a/b` read the bare `a/` state folder as a second branch on its issue, so its own spec folder read as shared | FR-001, SC-003 | C69, 9ffca402 | a470b92c | Introduced by this PR's correction 821045f9, which added the same-issue check for security run 009 s2 F3 and listed the state folder one level deep |
| Withholding a carried decision in the same round also stripped the stored entry, so the logged rewrite started from the stripped copy and the branch's decision read unknown | FR-003 | C70, d58b11bd | 5490676b | The shallow copy is inherited from #1182 (4e8d9556, on `main`), where nothing read the stored entry afterward. This PR's 821045f9 started computing each carried entry's original digest from it after the copy was withheld, which turned the latent mutation into a defect |
| A reviewer's write confirmed its review from the tool call alone, so a failed, refused, or interrupted write still confirmed it, and a failed `test-plan.md` write finished a testing pass | FR-002, SC-001, SC-002 | C71, ac76a259 | a62f2f68 | The `report-write` record is inherited from #1143 (a228a254, on `main`), where it only paired a pass with its reviewer. This PR's f340e719 (C39) made it the evidence that confirms a pass, without checking what the record showed |

We can't establish whether any earlier review of this branch saw these paths and judged them out of scope, since the incomplete runs' findings were never recorded (failure 1 above). The table records only where the code came from.

### Why the read-versus-write correction missed failed writes

f340e719 fixed C39: a reviewer that only read the review skill confirmed a review. The fix asked whether the branch's logs hold a write, and it answered with the existing `report-write` record. That record was built from the assistant's tool call, before the tool's result, so it shows an attempted write. Its name reads as a completed one, and neither the fix nor its reviews opened `_claude._reviewing` to check what the record is built from.

The test helpers made the gap invisible too. `builders.call(writes=...)` wrote a tool call and no result, and the fixtures had no tool result record at all. As a result, no test could build a failed write, and C40 asserted that a bare write confirms a review, which is the defect stated as a requirement.

This is failure 3 again in another form. The correction changed what an existing record means, and the readers and the producer of that record weren't checked against the new meaning. #986 asks the test planner to list the readers of what a change modifies, and here the unchanged producer was the part that needed checking. That gap is part of the same issue, so no new one is filed.

We checked the other places where the measurement reads a tool call for the same assumption. A write of a review group's report (`slots`) and the `writes`, `commit`, and `verify` flags only label which activity a call's tokens belong to, and they confirm no ownership. A group run is confirmed from its run folder, where `wfctl review check` counts only the report files that exist. A round is confirmed from the `review-round` event, which wfctl logs after the round file is written. None of these needed a change.

## What remains

An unreadable round's stored fix reached no figure, which FR-022 doesn't allow. The finding was first recorded as a pre-existing limitation, which is failure 2 above again. When it was checked against FR-022 before sign-off, the maintainer had it fixed in this PR (dbe71fd8 test C68, d9fb203a fix), covering both a damaged file and an unsupported round format.

The changed-requirement case under failure 3 is recorded on #986 (comment 7951237647), and the theoretical-finding case under failure 2 on #1298 (comment 7951236925).
