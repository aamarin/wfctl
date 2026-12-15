# Correction history: #1182

Evidence for #1183 and #1234. The commits' `Corrects` and `Reassessed` trailers are the source, and `measurement.md` has the cost. Measured at cd2d98f4 on 2026-12-15.

## Cost

| Figure | Value | Source |
| --- | --- | --- |
| Output tokens | 1,087,226 | measured |
| Reviews | 558,451 output tokens, 51% | inferred |
| Corrections | 338,117 output tokens, 31% | inferred |
| Implementation | 20,052 output tokens, 2% | inferred |
| Planning | 44,698 output tokens, 4% | inferred |
| Not attributed | 125,908 output tokens, 12% | measured |
| Review runs | 13 (code 5, security 5, plan 3) | measured |

## Corrections by rule

| Rule | Corrections | Reassessed at |
| --- | --- | --- |
| findings/report-reading | 6: 3dfe7e72, b11524f9, 3342713b, 843c7a93, 1fe239cb, c86ecafb | 3342713b, 1fe239cb |
| findings/stored-identity | 3: 26abbc37, bd420030, 97546a38 | 97546a38 |
| findings/unchanged-fix | 3: 600c7bcd, 8d017a69, cd2d98f4 | cd2d98f4 |
| findings/round-reading, measure/round-reading | 2: 757af1c9, 1ba67f83 | none |
| findings/concurrent-recording | 2: dbcad7f6, c5fce948 | none |
| measure/round-totals | 2: 4af7fb0a, 7c26eb05 | none |
| plan-review/rejection-check-location | 2: 8ef77773, befeb0a8 | none |
| findings/table-location, measure/security-raised, plan-review/report-format, plan-review/fix-evidence-docs | 1 each | none |

## What findings/unchanged-fix shows

wfctl has to check that a test plan changed after a review. The plan review recorded a hash of the whole file, and a fix was identified by the planned part. The two can't be compared, so the first version read the planned part from the testing review's report.

600c7bcd and 8d017a69 each handled one way the two reports can disagree. Both kept the comparison across reports, which was the cause. 8d017a69 left one case open, and three code reviewers had reported that case. The maintainer asked for a reassessment instead of a third correction.

cd2d98f4 has the plan review record the planned part. Each fix is then compared with one report, and the code for the second report was deleted. The next review found no new case of this defect in the files wfctl's steps write. It found one that needs a symlinked test plan, which is in #1231.

The reassessment rule asks for a new approach before the third correction. It would have applied here without the maintainer, since 8d017a69 was the second.
