The guide's correction example can't be filled in from the evidence file

## Goal

A developer who has only their personal coding skill and its evidence file can follow the guide's correction example, and the guide says what has and hasn't been tried when a correction runs in a new session.

## Context

Both findings come from #1305's trials of the history analysis skill on made-up history, and both are in `history_analysis/README.md`:

1. **The example asks for something the evidence file doesn't hold.** It has the developer write "A colleague made the decision about "<its commit message>", not me." In #1305's full trial, the evidence file listed commit IDs and numbered decisions but no commit messages, so someone with only that file couldn't fill in the example. Naming the decision's number worked.
2. **A limitation is out of date.** The guide says "Nobody has tried a correction in a new session." #1305 [reports two trials that did](https://github.com/aamarin/wfctl/issues/1305#issuecomment-8263867188), with only the two files. Each time, the right preference and its description were taken out.

The first one matters more. A developer who can't fill in the example can't take out guidance that came from someone else's decision. The maintainer wants both fixed before their first analysis of a private repository.

## Visualization

No drawing: the change edits one example and one limitation in a guide.

## Scope

Covers:

- the correction example in `history_analysis/README.md`, and the sentence around it
- the limitation about corrections in a new session, after the two trials are checked

Doesn't cover:

- how a correction works in `history_analysis/SKILL.md`, unless the check of the trials finds a defect there
- running the analysis or a correction on real history, which needs the maintainer's own authorization on #1305

Dependencies: PR #1516 merges first, since it renames the files the example points to. The first private analysis in #1305 waits for this issue.

## Decisions and constraints

- Decided by the maintainer on 2026-12-31: the example uses the decision's number, so the evidence file alone is enough to complete it.
- Decided by the maintainer on 2026-12-31: the limitation changes only after the two reported trials are verified, and it keeps made-up history apart from real repository history. No correction has been tried on real history.
- Verified: `history_analysis/SKILL.md` requires a commit ID for each decision in the evidence file, puts decision numbers in the coverage list, and doesn't ask for commit messages (read at `7d88cd18`, 2026-12-31).
- Assumed: every evidence file numbers its decisions in the decisions list too. The page implies it and never says so. An evidence file with an unnumbered list would show it's wrong, and the page would then need one more sentence.
- Assumed: the two trials went as #1305 reports. We've read the report and not the trials' files.
- `developer-confirms-profile-guidance` still applies: guidance that rests on someone else's decision comes out right away, and comes back only if the developer confirms it.

## Acceptance criteria

- [ ] The guide's correction example names a decision by its number, and says where in the evidence file to find it. Verified by completing the example with only an evidence file from a made-up scan.
- [ ] Both reported trials are checked against their own files: each correction ran in a new session, had only the two files, and took out the right preference and its description. Verified by a comment here with what was checked for each trial. A trial whose files are gone is repeated on made-up history or reported as unverified.
- [ ] The limitation says what the verified trials showed, that they used made-up history, and that nobody has tried a correction on real history. Verified by reading it against the comment above.

## References

- #1305: the trials, and the private analysis that waits for this.
- #1438: added the skill and first reported that nobody had tried a correction in a new session.
- #1504: puts the approved skill to use.
