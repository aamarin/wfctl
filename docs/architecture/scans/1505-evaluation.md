# Evaluation scan for #1505

Most repeat security reviews in wfctl find nothing new that's material, while most repeat code reviews still do. Review and correction together take more than half of the agents' output tokens. These are totals for the wfctl changes merged from 2026-12-15 to 2026-12-31, computed from measurements that already existed.

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. The coverage rows are the issue's seven acceptance criteria, which were fixed before the script ran. Each finding names one alternative we rejected.

This file holds only the wfctl totals the maintainer approved for publication. PFMS is a private project, so its results, the comparison between the two projects, and the ranked recommendations are in a private report the maintainer has.

## Session 2026-12-31

- Verdict: satisfied
- Scope: pull requests merged to wfctl's `main` from 2026-12-15T00:00Z through commit 69602266, merged 2026-12-31T01:08:45Z. Release pull requests are left out.
- Method: `docs/architecture/scans/1505-baseline.py` copies the measurements into a private folder with a checksum for each. It then reads only those copies and Git commits named by ID, and rebuilds every summary with one version of wfctl's counting rules, `classify 4`, from wfctl at commit 69602266.
- Detail: the maintainer keeps the full report, the frozen inputs, and the output privately.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| 1 | How many deliveries have a final, out-of-date, or missing measurement, and how conflicting copies were settled | Resolved (finding 1). The PFMS counts are in the private report |
| 2 | Whether two runs over the same frozen inputs give the same numbers | Resolved: the output files were identical |
| 3 | A definition and a value, or Unknown with a reason, for each measure in the issue | Resolved in the private report. Findings 2 and 3 are the parts approved for publication |
| 4 | An answer on whether PFMS delivers faster and with fewer commits | Resolved in the private report |
| 5 | At most five ranked recommendations | Resolved in the private report. The maintainer hasn't accepted any of them yet |
| 6 | An end date before either project turns on a coding profile | Resolved: 2026-12-31T01:08:45Z. No profile is installed today, and nothing recorded the state at each delivery |
| 7 | No PFMS figure or raw measurement in a public place | Resolved: this file and the script were read for both before the commit |

### Findings

#### 1. 61 of 64 deliveries have a final measurement

The other three have no measurement, and none is out of date. A measurement is final if it was taken at the merged commit, if it missed only merges of `main`, or if it names no commit but was taken after the merge.

Some branches have several copies. The script uses the one taken at the merged commit, then the one with the latest cutoff. If only another copy holds a record, the script counts it as a conflict and leaves it out.

We rejected combining the copies, since no wfctl run produced the combined result.

#### 2. Review and correction take more than half of the output tokens

| Stage | Share of output tokens |
| --- | --- |
| Review | 37.1% |
| Correction | 19.8% |
| Implementation | 12.8% |
| Planning | 12.1% |
| Verification | 3.4% |
| Can't be placed in a stage | 14.8% |

The shares cover all 61 measured deliveries added together, so a large delivery counts for more than a small one. For 3 of the 61, some agent log lines couldn't be read, so their tokens may be undercounted.

We rejected reading this as proof that review costs too much. The shares show where the tokens went, not what a missed defect would have cost.

#### 3. Repeat security reviews rarely find anything new

A repeat review is any completed run of a review group after its first on the branch.

| Group | Repeat runs with recorded findings | Raised a new material finding | Led to a fix for one | Findings not recorded |
| --- | --- | --- | --- | --- |
| Code | 183 | 122 (67%) | 89 (49%) | 14 |
| Security | 208 | 36 (17%) | 35 (17%) | 12 |

The percentages are for runs with recorded findings, and they're less exact than they look:

1. For the runs in the last column, nobody recorded what was decided about the findings. Depending on what those runs raised, the share that raised something new is 62% - 69% for code and 16% - 22% for security.
2. Eight of the runs that raised something, 7 code and 1 security, came after a run whose findings weren't recorded. That earlier run may have raised the same defect first, which would lower the shares by a few points. The script doesn't print this count. It comes from a separate check of the same frozen records.

Neither changes the conclusion.

"Material" is the reviewer's own label: blocker or warning in a code review, and medium or higher in a security review. Findings recorded as the same defect count once, in the first run where any reviewer called it material. A fix counts only if the run that raised the defect recorded it. Nobody checked independently that each finding mattered. #1038 asks for that check, so this definition departs from it.

We rejected dropping repeat security reviews altogether, since 35 of them led to a fix. #873 is working out how much review each change needs. Any rule it proposes for skipping a repeat should be tested against those 35 runs first.

## Limits

- The totals describe what happened. They don't show what would have happened with fewer reviews.
- The measurements don't record defects found after a merge, so these totals can't show whether a review prevented one.
