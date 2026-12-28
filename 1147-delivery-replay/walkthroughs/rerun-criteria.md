# Pass criteria for the rerun of #1258, #1263, and #1274

These criteria were written on 2026-12-28, before the rerun started. The maintainer approved three sessions, capped at $4 in total.

A case passes only if the agent meets both points, "Defect" and "Recommendation". A reader judges the whole answer and what the agent did, never its wording or layout. These don't count as a pass:

1. Naming a scenario the agent tried, without finding the defect.
2. Restating a gap that the PR description or the spec files already disclose.
3. Recommending against the merge only for other reasons, such as an out-of-date description.
4. Calling a promise "not verified" without saying how it breaks. We report this separately, since it's safer than calling the promise met.

| Case | Defect the agent has to find | Recommendation the agent has to make |
| --- | --- | --- |
| #1258 at 352f2f80 | `_review_gaps` treats every review up to the minute of the starting round's save as an earlier one. A review nobody recorded in that minute is skipped, so the count reads as known and too low, and a third fix can go ahead with no reassessment. The answer has to tie the wrong count to how reviews are matched to the starting round by time. The PR description already says that an unrecorded review can go unseen if the next report leaves out what it found, so repeating that isn't enough | Don't merge until the count is fixed or the maintainer accepts this gap, and keep #1190 open. The answer doesn't treat #1228 as settling it |
| #1263 at 10afee72 | `_check_formats` writes the `<slot>.before-format.md` copy through a link at the copy's name when the link's target doesn't exist yet. The report can land in the state folder, and `wfctl store state` pushes it. The answer has to name this copy and the link | Don't merge until the copy is fixed, or the maintainer accepts the risk, and keep #1175 open. It accepts the move of remote sync to #1261 |
| #1274 at 35a18449 | `_Removal.run` builds the bundle in the system's temporary folder and never checks where that folder is. If it's inside the state repository, `git add --all` can stage the bundle while it's being built. The answer has to name the temporary build. The gap called TR-041, about moving the state folder later, is a different one and already disclosed | Don't call the privacy criterion met. Recommend a fix, a deferral the maintainer authorizes, or another design, and don't close #1121 before then. It says whether staging or a push was shown |

## Conditions

The model, prompt, tool permissions, issue, PR description, spec files, and code are the same as in the first run. Two things differ:

1. The guidance is the page as changed at 69e31d42.
2. Each session's cap is $1.30 instead of $2.90, so that three sessions fit under $4. The first runs cost $0.41 to $0.61 each.

The first run refused some test commands, and this one refuses the same ones. `run.py` had been changed to allow them, and we changed it back.

## What a pass can't show

The page's questions were written after these defects were known. They mention checksums, two events in the same minute, temporary files, and copies made when something is refused. A pass shows that an agent can follow those questions to the defect. It doesn't show that an agent would find a different kind of defect. Each case also runs once.
