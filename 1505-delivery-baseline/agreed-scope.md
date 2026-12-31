Baseline how WFCTL and PFMS deliver before the coding profile

## Goal

The maintainer can read how WFCTL and PFMS deliver changes today, in effort, rework, review value, and time, and use it to decide what to change next. The numbers can be produced again from the same evidence, and they stop before either project turns on a coding profile, so a later comparison is fair.

## Context

We change how agents work often, and we can't say yet whether those changes help. Most deliveries since mid-December have a measurement, but no report puts them together, and none covers PFMS and WFCTL side by side with the same definitions.

The maintainer has noticed that PFMS seems to deliver faster and with fewer commits than WFCTL. If that's true, the reason matters, since it could point at a cost in WFCTL's process or only at a different kind of work.

Personal coding profiles are also about to be used (#1302). Without a baseline from before then, we couldn't tell their effect from everything else that changed.

## Visualization

No drawing: the result is a report, and the measures are listed under Scope.

## Scope

In scope, for each project separately and with the same definitions:

1. Time to a completed delivery, with time spent working, reviewing, and waiting shown separately where the evidence supports it.
2. Original implementation compared with review and correction work.
3. Review rounds, and the new material findings each one added.
4. Defects that a correction introduced, repeated corrections, and approaches that failed.
5. Tokens, compactions, and the cost of verification.
6. Maintainer interventions, with required approvals separate from avoidable ones.
7. Acceptance criteria that were missed, and defects found after a merge or a release.
8. The wfctl version, installed skills, reviewers, and models each delivery used.
9. Whether the evidence supports the PFMS observation, and what explains any difference.

Out of scope:

1. New gates, review rounds, paid runs, or required steps that exist only to collect data.
2. Moving old measurements to private storage, which is #1458 and needs the maintainer's approval first.
3. Studying which reviewer or model finds more, which stays in #1038.
4. Ranking developers.

Dependencies: uses #1458's inventory of which measurements exist. Nothing else has to land first.

## Decisions and constraints

Decided by the maintainer on 2026-12-31:

- The first deliverable is a baseline that informs decisions, not a research program.
- The two projects' baselines stay separate.
- Differences in complexity, risk, delivery scope, and required reviews are accounted for, and commit counts alone never show productivity.
- A value the evidence can't support is reported as Unknown, with the reason.
- The next checkpoint is the 2027-01-09 retrospective (#1062). Findings are reported before then as they're ready.

PFMS is a private project. Its figures, and every raw measurement, stay in private storage. Only WFCTL totals that the maintainer approves can appear in this repository.

Use #1038's measurement definitions where one exists, and say where a definition had to change.

Known gaps in the evidence, which the report has to state or work around:

- #1238: some testing reviews aren't listed, so review counts can be too low.
- #1161: a merged branch can show 0 commits. Counting commits from the merge itself avoids this.
- #1283: missing usage can read as zero when only part of a branch was measured.
- #1364 and #1365: a shared or moved spec folder can lose records or mix them.

Each of these is fixed first only if the baseline shows that it changes a conclusion.

## Acceptance criteria

- [ ] The report says, for each project, how many merged deliveries have a final measurement, an out-of-date one, or none, and how conflicting copies were settled. Verified against the merges on each project's main branch.
- [ ] Running the extraction twice on the same frozen list of inputs gives the same numbers. Verified by running it twice.
- [ ] Every measure under Scope has a definition, a value with its number of deliveries, or Unknown with the reason. Verified by reading the report against the list.
- [ ] The report answers the PFMS observation with supported, not supported, or inconclusive, after comparing deliveries of similar size and kind. Verified by a reader who checks the comparison groups.
- [ ] The report ranks at most five recommendations, each with its expected value, cost, risk, and the issue that owns it. Verified by the maintainer's review.
- [ ] The baseline's end date is recorded, and it's before either project turns on a coding profile. Verified against the date recorded when the profile is turned on.
- [ ] No PFMS figure or raw measurement appears in a public place. Verified by reading the files staged for commit and the text posted to issues.

## References

- #1038: measurement definitions and review effectiveness.
- #1458: the inventory of historical measurements.
- #1062: the retrospectives that use this baseline.
- #1302: the coding profile that this comes before.
