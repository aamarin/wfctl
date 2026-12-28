---
status: accepted
supersedes: measurement-evidence-kept-with-specs
diagram: data-flow
governs: evidence-and-derivation, session-continuity, consumer-repo, agent-host
---

# Measurements stay private unless the maintainer publishes them

## Decision

wfctl keeps every measurement in its private folder on the machine that made it, and never publishes one. If the user names a private repository, wfctl also commits a copy there and pushes it. No label, setting, or fallback sends a measurement to the spec store, the state repository, or the code repository.

The local copy goes in `$XDG_STATE_HOME/wfctl-private/<project>/<branch>/measurement/`, the folder that already holds review reports. The copy in the private repository goes in `measurements/<project>/<branch>/`.

The user names the private repository by the path of a local checkout. wfctl keeps that path in `.wf-skills-manifest.json`, which Git ignores, so the repository's name doesn't appear in a public file. With no path set, measurements stay on the machine.

The `measure` label no longer has anything to do with publication. It still does two things. While it's on, wfctl also measures during the work, at each completed review, session end, and pre-open. It also limits a measurement to the time the label was on.

wfctl still derives the facts about a delivery from agent transcripts and its own engineering records, keeps the records apart from the summary, and never judges quality. The summary marks each review's ownership as confirmed or unknown, and it marks token availability separately. Only confirmed reviews count toward confirmed totals, and an unknown never reads as confirmed or as 0.

## Boundary

```mermaid
flowchart LR
  subgraph machine["This machine"]
    M["wfctl measure"] -->|writes| P["private folder"]
    P -.->|reads| R["retrospective and review cost"]
  end
  subgraph remote["Outside the machine"]
    G["private repository"]
    S["spec store"]
  end
  P -->|copies and pushes, if a path is set| G
  P -->|no path set, or the push fails: stays here| P
  P --x|"I1, I2: publishes a measurement"| S
```

A solid arrow is a write, and a dotted arrow is a file read later. The crossed arrow is the refused one. Its codes are from the threat model.

## Context

Currently, wfctl writes each measurement into the branch's spec folder, and storing the specs publishes it. The records hold the time of every prompt the user sent and how long the agent waited for each one. This repository's spec store is public, and Git history keeps those times.

Measuring was meant to be opt-in through the `measure` label. Once the removal hook measured every branch, the opt-in no longer limited what was published.

On 2026-12-28 the maintainer decided that measurements are private by default, that the label must not authorize publication, and that durable copies go to a private repository each user configures.

## Threat model

### Defends against

The control stops wfctl from publishing a measurement by accident. The spec store and the state store both run without anyone typing a command when a worktree is removed, so nobody would see it happen.

It covers only the pushes wfctl makes. It doesn't stop an agent or a person who copies a measurement into a public file on purpose.

### Must keep catching

1. (I1) A measurement file in the spec folder, tracked or not, such as one an older wfctl wrote: `wfctl store specs`
2. (I2) An unpushed commit in the spec store that already holds a measurement: `git commit -m "specs(41): store measurement.json"`
3. (I3) An issue that carries the `measure` label, or whose label can't be read: `wfctl issue label 41 --action add --label measure`
4. (I4) A private repository path that leads to the spec store or the code repository, or whose remote is the same as either one's: `git remote set-url origin <the spec store's address>`
5. (I5) A private repository path set in a manifest that Git tracks, since someone else could have written it: `git add -f .wf-skills-manifest.json`

### Accepts

1. (I6) The user names a repository that is public, or makes it public later: `gh repo edit --visibility public`
2. (I7) A person or an agent copies a measurement into another file that gets published: `cp measurement.md specs/41-x/notes.md`
3. (I8) A measurement that was public before this change stays public: `git log origin/specs-trunk`

I6 is the user's choice of repository. wfctl can't tell for every Git host whether a repository is private, and the answer can change after the push.

I7 is how the maintainer publishes a measurement on purpose. wfctl has no command for it.

I8 is outside #1384.

### Must let through

1. (L1) The rest of the spec folder, when it also holds a measurement file: `wfctl store specs`

## Direct baseline

Publish a measurement only when its issue has the `measure` label, and keep the rest in the state folder. This was the first design for #1384. It treats choosing work to measure as permission to publish the user's prompt times, which the maintainer ruled out.

## Owns truth

The maintainer decides whether a measurement becomes public. wfctl can't work that out, because no file or label records the maintainer's consent.

wfctl decides where a measurement is written, and does so before it writes the file. The agent shouldn't choose, because a file written to the spec folder is published by the next store.

The user decides which repository is private. wfctl can't tell that for every Git host.

wfctl decides which reviews in a shared spec folder belong to the branch, and it confirms one only from evidence in the branch's own records. The maintainer decides when the evidence supports correcting an older ownership mark.

## Considered

- **Keep measurements in the state folder.** We didn't choose this because the state repository syncs, and the maintainer wants measurements in a different repository. A script that pushes the state repository without wfctl would send them too.
- **Move the whole state repository to the private one.** We didn't choose this because every handoff and event log would move with it.
- **Remove the `measure` label.** We didn't choose this because measuring during the work saves usage from agent logs that can be deleted before the worktree is removed.
- **Add a command that publishes a measurement.** We didn't choose this because nobody has needed one, and a person can copy the file.
- **Check on GitHub that the repository is private before each push.** We didn't choose this because it works on one Git host only, and the user has already named the repository.
- New timestamped snapshot files for each extraction. Not chosen, because the private repository's Git history already keeps earlier versions, and a second copy duplicates data.
- One file holding the summary and every record. Not chosen, because the evaluating agent would load thousands of records to read a few totals.
- A database or a telemetry service. Not chosen, because it needs something running or a new store, and the private folder already works offline.
- Placing a review round in a shared spec folder by when it was recorded. We didn't choose this because a sibling branch recording a round between this branch's reviews produces the same timing, so the time alone can't say whose round it is.
- Treating a round as the branch's when one of its fixes cites a commit on the branch. We didn't choose this because wfctl checks only that the commit is on the branch that recorded the round. A sibling branch created from this branch, or one that merged it, holds the same commits and can cite them.
- Counting every review in the shared folder and marking the summary uncertain. We didn't choose this because the confirmed totals would then include a sibling's reviews, and a reader that skips the warning would overstate the branch's review cost.
- Tracing a fix in a shared folder back through the rounds before it, and counting it as the branch's when the branch's own rounds raised the finding and decided the fix. We didn't choose this because the trace has to show that no round in between is missing, and three security review rounds each found a case it missed. For example, when the round between the branch's decision and the fix was missing, the trace skipped it, and a sibling's fix in that round counted as the branch's.
- Working out an older round's owner from the agent transcripts, by matching the command that recorded it and its output. We didn't choose this because the transcripts don't record that command in one reliable form. An agent can run it directly, through a background job whose output arrives later, or from inside a script, and the logged times then come after the round was created. For example, a child branch that records rounds 5 - 7 through a script leaves no command whose time covers any of them, so only a timing guess would place them. A transcript also can't show whether a command created a round or only recorded it again.

## Consequences

If no private repository is set, losing the machine loses its measurements.

A branch's first measurement after this change starts from the records already in its spec folder, since the transcripts behind them may be gone. The copy in the spec folder stays as it is.

Commands that read a measurement look in the private folder first, and then in the spec folder. As a result, older measurements still count.

If the spec store has an unpushed commit that holds a measurement, wfctl doesn't push and names the commit. It doesn't rewrite the commit.

A collection adds to the records already there and never drops one it read, since the transcripts it read may be gone by the next one. The review passes and the open range of a branch that was never labelled are worked out from the other records, so each collection rebuilds them.

If any review in the branch's spec folder has unknown ownership, as can happen when an epic's children share one folder, the summary reports the confirmed total and the possible range separately. This holds whether some reviews are confirmed or none are. For example, a branch with 2 confirmed reviews and 3 of unknown ownership reports 2 confirmed reviews and a possible range of 2 - 5. An epic's own spec folder counts as shared once its `delivery.md` gives an issue to another branch, or names no issue wfctl can read, since its children save their rounds there. A folder also counts as shared when another branch with the same issue number has a state folder on the machine and finds the same spec folder, such as a second delivery of one issue that has no folder of its own. Two branches on one issue that each have their own spec folder don't share either one. A branch whose spec folder no other branch uses confirms all of its reviews, so its summary doesn't change.

When wfctl records a review round, it also writes an entry to the branch's own event log naming the round and listing a digest of each decision the save wrote. A round is confirmed only when the entry that created it exists and matches the round file's recorded time, and that shows the branch raised the round's findings. Several branches can save the same round, so each decision in it counts as the branch's only when one of the branch's own saves wrote it as it now reads. A decision that a later save carries forward unchanged keeps its owner, whoever's save carried it. When a save rewrites a decision without making it, for example by stripping a security finding's details, its entry lists the digest before and after, so the branch's own decision stays its own and a sibling's stays unknown. If wfctl can't write the entry, the round is still saved, and its ownership is unknown. A missing, conflicting, or incomplete entry never confirms a round, and neither do timing or shared commits. Rounds recorded before wfctl wrote these entries have no such evidence, so in a shared spec folder, an epic's own included, their ownership stays unknown unless the maintainer corrects it.

In a shared spec folder, every fix and every fix's effort is reported as unknown, apart from the branch's fixes, and never counted as the branch's work. This holds even when the branch's own rounds raised the finding and decided its fix, since nothing the branch's save records shows who made the fix. A branch whose spec folder no other branch uses counts every fix as its own, as before. Recording who made a fix when its round is saved is tracked in #1363.

wfctl confirms each fact about a review on its own evidence, and never from timing alone. In a shared spec folder, a plan review whose reviewer wrote to the review file from the branch's own session is confirmed as having happened, and its tokens are confirmed when the branch's logs hold them. Its verdict and finding counts are unknown, because every branch's plan review results share one file and nothing yet records which section a branch wrote. Its findings count only through rounds confirmed by their event, and each finding counts once. Recording that link when the result is written is tracked in #1341. A branch whose spec folder no other branch uses confirms every fact about its reviews, as before.

Ownership and token availability are separate marks. A confirmed review can still have unknown token use, for example when its reviewer's log was deleted, and a review of unknown ownership always has unknown token use for this branch. The summary reports an unknown token figure as unavailable with a reason, never as 0. If any confirmed review's tokens are unknown, the summary marks the confirmed token total as incomplete, so it never reads as the full cost.

One rule decides whether each decision, fix, and fix effort is the branch's, and every figure in the summary reads its answer, so no figure counts a finding as the branch's while another calls it unknown. Every reader of the summary, including the cost estimate for the review round limit, uses only confirmed reviews, and it reports a cost as unknown when a figure it needs is missing. A summary written before the marks existed has none. Readers treat it as unmarked, say so, and never read it as confirmed. Running `wfctl measure` again rebuilds it from the stored records. Tests check each of these guarantees, so a change that breaks one fails the suite.

## Log

- 2026-12-28  proposed    — #1384: the maintainer decided that measurements are private by default and that the `measure` label doesn't authorize publication
- 2026-12-28  accepted    — approved at the permission prompt
