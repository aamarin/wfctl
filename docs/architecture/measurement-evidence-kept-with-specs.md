---
status: superseded
diagram: data-flow
governs: evidence-and-derivation, consumer-repo, agent-host
---

# wfctl records delivery measurements beside the specs

## Decision

wfctl derives the facts about a delivery from agent transcripts and its own engineering records, and writes them into the branch's spec folder. The measurement records are kept apart from the measurement summary, earlier versions come from the spec store's Git history, and wfctl never judges quality. Collecting a measurement writes files and publishes nothing. The files are published by what already publishes specs. The summary marks each review's ownership as confirmed or unknown, and it marks token availability separately from ownership. Only confirmed reviews count toward confirmed totals and policy calculations, and neither unknown ownership nor an unknown token figure ever reads as confirmed or as 0.

## Boundary

![wfctl records measurement facts beside the specs, and never judges quality.](drawings/measurement-evidence-kept-with-specs-data-flow.svg)

A dotted arrow is a file read later. A solid arrow is a write.

## Context

The maintainer wants to know whether changes to the engineering method improve outcomes. Answering that takes two kinds of evidence: agent usage, such as tokens and waiting time, and engineering activity, such as review runs and verification results. The transcripts that hold usage stay on one machine and can be deleted, so usage has to be recorded while they exist.

## Direct baseline

Keep `1062-measure.py` under the scans folder and run it by hand. It already counts usage and writes a Markdown summary, but it has no tests, keeps no records unless asked, reads no review records, and depends on wfctl's own layout.

## Owns truth

wfctl owns "what happened in this delivery, and how do we know?". The evaluating agent cannot compute it: the transcripts are local and can be deleted, and a count made by a model call spends tokens and isn't reproducible. The maintainer owns "is the method improving?", which wfctl cannot compute, since that takes judgment about defects and outcomes that no record holds.

wfctl decides which reviews in a shared spec folder belong to the branch, and it confirms one only from evidence in the branch's own records. The maintainer decides when the evidence supports correcting an older ownership mark.

## Considered

- Committing and pushing at each collection. Not chosen, because turning measurement on would authorize publishing everything changed in the spec folder.

- New timestamped snapshot files for each extraction. Not chosen, because the spec store's Git history already keeps earlier versions, and a second copy duplicates data.
- One file holding the summary and every record. Not chosen, because the evaluating agent would load thousands of records to read a few totals.
- Records in the state directory only. Not chosen, because it reaches Git only when the state directory is its own repository, so reproduction would depend on one machine.
- A database or a telemetry service. Not chosen, because it needs something running or a new store, and the spec store already works offline.
- Placing a review round in a shared spec folder by when it was recorded. We didn't choose this because a sibling branch recording a round between this branch's reviews produces the same timing, so the time alone can't say whose round it is.
- Treating a round as the branch's when one of its fixes cites a commit on the branch. We didn't choose this because wfctl checks only that the commit is on the branch that recorded the round. A sibling branch created from this branch, or one that merged it, holds the same commits and can cite them.
- Counting every review in the shared folder and marking the summary uncertain. We didn't choose this because the confirmed totals would then include a sibling's reviews, and a reader that skips the warning would overstate the branch's review cost.
- Tracing a fix in a shared folder back through the rounds before it, and counting it as the branch's when the branch's own rounds raised the finding and decided the fix. We didn't choose this because the trace has to show that no round in between is missing, and three security review rounds each found a case it missed. For example, when the round between the branch's decision and the fix was missing, the trace skipped it, and a sibling's fix in that round counted as the branch's.
- Working out an older round's owner from the agent transcripts, by matching the command that recorded it and its output. We didn't choose this because the transcripts don't record that command in one reliable form. An agent can run it directly, through a background job whose output arrives later, or from inside a script, and the logged times then come after the round was created. For example, a child branch that records rounds 5 - 7 through a script leaves no command whose time covers any of them, so only a timing guess would place them. A transcript also can't show whether a command created a round or only recorded it again.

## Consequences

A collection adds to the records already there and never drops one it read, since the transcripts it read may be gone by the next one. The review passes and the open range of a branch that was never labelled are worked out from the other records, so each collection rebuilds them. A measurement collected after the last publication stays on one machine until the next.

A repository whose spec folder isn't in its own Git repository has no earlier versions, and the summary says so. A public repository's spec store is public, so a private repository's measurements stay in that repository's own store.

The records hold the time of every model call and every prompt the user sent, and how long the agent waited for each prompt, and a collection never drops those. As a result, a public spec store publishes when the user was working on each branch, and its Git history keeps those times once they are pushed.

If any review in the branch's spec folder has unknown ownership, as can happen when an epic's children share one folder, the summary reports the confirmed total and the possible range separately. This holds whether some reviews are confirmed or none are. For example, a branch with 2 confirmed reviews and 3 of unknown ownership reports 2 confirmed reviews and a possible range of 2 - 5. An epic's own spec folder counts as shared once its `delivery.md` gives an issue to another branch, or names no issue wfctl can read, since its children save their rounds there. A folder also counts as shared when another branch with the same issue number has a state folder on the machine and finds the same spec folder, such as a second delivery of one issue that has no folder of its own. Two branches on one issue that each have their own spec folder don't share either one. A branch whose spec folder no other branch uses confirms all of its reviews, so its summary doesn't change.

When wfctl records a review round, it also writes an entry to the branch's own event log naming the round and listing a digest of each decision the save wrote. A round is confirmed only when the entry that created it exists and matches the round file's recorded time, and that shows the branch raised the round's findings. Several branches can save the same round, so each decision in it counts as the branch's only when one of the branch's own saves wrote it as it now reads. A decision that a later save carries forward unchanged keeps its owner, whoever's save carried it. When a save rewrites a decision without making it, for example by stripping a security finding's details, its entry lists the digest before and after, so the branch's own decision stays its own and a sibling's stays unknown. If wfctl can't write the entry, the round is still saved, and its ownership is unknown. A missing, conflicting, or incomplete entry never confirms a round, and neither do timing or shared commits. Rounds recorded before wfctl wrote these entries have no such evidence, so in a shared spec folder, an epic's own included, their ownership stays unknown unless the maintainer corrects it.

In a shared spec folder, every fix and every fix's effort is reported as unknown, apart from the branch's fixes, and never counted as the branch's work. This holds even when the branch's own rounds raised the finding and decided its fix, since nothing the branch's save records shows who made the fix. A branch whose spec folder no other branch uses counts every fix as its own, as before. Recording who made a fix when its round is saved is tracked in #1363.

wfctl confirms each fact about a review on its own evidence, and never from timing alone. In a shared spec folder, a plan review whose reviewer wrote to the review file from the branch's own session is confirmed as having happened, and its tokens are confirmed when the branch's logs hold them. Its verdict and finding counts are unknown, because every branch's plan review results share one file and nothing yet records which section a branch wrote. Its findings count only through rounds confirmed by their event, and each finding counts once. Recording that link when the result is written is tracked in #1341. A branch whose spec folder no other branch uses confirms every fact about its reviews, as before.

Ownership and token availability are separate marks. A confirmed review can still have unknown token use, for example when its reviewer's log was deleted, and a review of unknown ownership always has unknown token use for this branch. The summary reports an unknown token figure as unavailable with a reason, never as 0. If any confirmed review's tokens are unknown, the summary marks the confirmed token total as incomplete, so it never reads as the full cost.

One rule decides whether each decision, fix, and fix effort is the branch's, and every figure in the summary reads its answer, so no figure counts a finding as the branch's while another calls it unknown. Every reader of the summary, including the cost estimate for the review round limit, uses only confirmed reviews, and it reports a cost as unknown when a figure it needs is missing. A summary written before the marks existed has none. Readers treat it as unmarked, say so, and never read it as confirmed. Running `wfctl measure` again rebuilds it from the stored records. Tests check each of these guarantees, so a change that breaks one fails the suite.

## Log

- 2026-12-12  proposed    — #1143: the maintainer asked for the storage and measurement contract before implementation
- 2026-12-12  proposed    — #1143: collection publishes nothing, on the maintainer's condition
- 2026-12-13  accepted    — approved at the permission prompt · drawing drawings/measurement-evidence-kept-with-specs-data-flow.svg sha256:c22a07b1a8e8
- 2026-12-21  amended     — #1038: the summary marks each review's ownership and token availability separately, and neither unknown reads as confirmed or as 0
- 2026-12-21  accepted    — confirmed with --yes at a terminal · drawing drawings/measurement-evidence-kept-with-specs-data-flow.svg sha256:c22a07b1a8e8
- 2026-12-21  amended     — #1038: a round's ownership comes from the event wfctl writes when it records the round, not from the agent transcripts
- 2026-12-21  accepted    — confirmed with --yes at a terminal · drawing drawings/measurement-evidence-kept-with-specs-data-flow.svg sha256:c22a07b1a8e8
- 2026-12-21  amended     — #1038: each fact about a review is confirmed on its own evidence, and a shared plan review's verdict and counts stay unknown until #1341
- 2026-12-21  accepted    — approved at the permission prompt · drawing drawings/measurement-evidence-kept-with-specs-data-flow.svg sha256:c22a07b1a8e8
- 2026-12-22  amended     — #1038: a fix counts as the branch's only on its own rounds' evidence, a round counts only while it matches the branch's latest save, and an epic's own folder is shared once its delivery plan names other issues
- 2026-12-22  accepted    — confirmed with --yes at a terminal · drawing drawings/measurement-evidence-kept-with-specs-data-flow.svg sha256:c22a07b1a8e8
- 2026-12-22  amended     — #1038: each decision in a shared round counts as the branch's only when one of its own saves wrote it, one rule decides every figure, and a second branch on the same issue makes the folder shared
- 2026-12-22  accepted    — confirmed with --yes at a terminal · drawing drawings/measurement-evidence-kept-with-specs-data-flow.svg sha256:c22a07b1a8e8
- 2026-12-22  amended     — #1038: every fix and fix effort in a shared folder is unknown, since tracing a fix across rounds kept missing a round, and a branch on the same issue shares a folder only when it finds the same one
- 2026-12-22  accepted    — approved at the permission prompt · drawing drawings/measurement-evidence-kept-with-specs-data-flow.svg sha256:c22a07b1a8e8
- 2026-12-28  superseded  — by measurements-stay-private
