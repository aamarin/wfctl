# Correction history: #1182

Evidence for #1183 and #1234. The commits' `Corrects` and `Reassessed` trailers are the source, and `measurement.md` has the cost. Measured at 01dc47a9 on 2026-12-15.

## Cost

| Figure | Value | Source |
| --- | --- | --- |
| Output tokens | 1,195,657 | measured |
| Reviews | 628,927 output tokens, 53% | inferred |
| Corrections | 364,550 output tokens, 30% | inferred |
| Implementation | 20,052 output tokens, 2% | inferred |
| Planning | 44,698 output tokens, 4% | inferred |
| Not attributed | 137,430 output tokens, 11% | measured |
| Review runs | 15 (code 6, security 6, plan 3) | measured |

## Corrections by rule

| Rule | Corrections | Reassessed at |
| --- | --- | --- |
| findings/report-reading | 6: 3dfe7e72, b11524f9, 3342713b, 843c7a93, 1fe239cb, c86ecafb | 3342713b, 1fe239cb |
| findings/stored-identity | 3: 26abbc37, bd420030, 97546a38 | 97546a38 |
| findings/unchanged-fix | 4: 600c7bcd, 8d017a69, cd2d98f4, 01dc47a9 | cd2d98f4 |
| findings/round-reading, measure/round-reading | 2: 757af1c9, 1ba67f83 | none |
| findings/concurrent-recording | 2: dbcad7f6, c5fce948 | none |
| measure/round-totals | 2: 4af7fb0a, 7c26eb05 | none |
| plan-review/rejection-check-location | 2: 8ef77773, befeb0a8 | none |
| findings/table-location, measure/security-raised, plan-review/report-format, plan-review/fix-evidence-docs | 1 each | none |

## What findings/unchanged-fix shows

wfctl has to check that a test plan changed after a review. The plan review recorded a hash of the whole file, and a fix was identified by the planned part. The two can't be compared, so the first version read the planned part from the testing review's report.

600c7bcd and 8d017a69 each handled one way the two reports can disagree. Both kept the comparison across reports, which was the cause. 8d017a69 left one case open, and three code reviewers had reported that case. The maintainer asked for a reassessment instead of a third correction.

cd2d98f4 has the plan review record the planned part. Each fix is then compared with one report, and the code for the second report was deleted. The next review found no new case of this defect in the files wfctl's steps write. It found one that needs a symlinked `plan.md` or `test-plan.md`.

We first deferred the symlink case as nonmaterial, because no wfctl step creates such a link. The maintainer asked whether a supported setup could record a false correction. It could, since wfctl supports links in a spec folder, and status and measurement both counted the false record. 01dc47a9 fixes it by comparing a fix with every row that points to the same file. The comparison from cd2d98f4 didn't change.

One targeted security review and one targeted code review read that fix, and all six reviewers approved it. Five of them reported the same remaining case: an unchanged file the review never listed passes as a fix. FR-011 allows it, and it happens without a link. It's item 6 in #1231.

The reassessment rule asks for a new approach before the third correction. It would have applied here without the maintainer, since 8d017a69 was the second.
