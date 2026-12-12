# Writing an issue

Contexts: design-method, trackers, evidence-and-derivation, install-and-drift

## Problem Statement

Every issue an agent files through wfctl gives the reader enough context to understand the problem, why it matters, and what the work should accomplish, at a depth that fits the issue. Before filing, the agent checks whether an existing issue already covers the work, and it never reports a search that found nothing as proof that no duplicate exists.

The #1057 baseline (`docs/architecture/scans/1057-evaluation.md`) shows where today's issues fall short:

1. Escaped defects trace back to an issue that described only one setup, didn't say who controls an input, covered only the success case, or named one example where it meant a whole class (finding 3).
2. Rework most often starts from a premise nobody checked (finding 4).
3. Review and analyze follow-ups rarely say when they're done, and many go stale (finding 5).
4. About 2% of issues are duplicates, and every original could have been found, but wfctl can't search a tracker (finding 6).
5. Later direction lands in comments, and the issue body falls out of date (findings 4 and 10).

## Recommended Direction

We add a first-party `writing-an-issue` skill that every issue an agent files goes through, whether the user asked for it or an agent decided to file it during analyze, decompose, review, or the end of a session. The skill holds the business-engineering method: the shared issue format, guidance per issue type, drawings, checked premises, acceptance criteria scaled to the work, and the judgment about duplicates.

Searching is code, not instructions. A new `search` verb in the tracker config runs a backend script that searches the tracker in its own syntax, and wfctl reports how the search ended. The maintainer chose this so that the behavior that should be the same every time, such as which repository and which states are searched and how a failure looks, runs as a program instead of as prose the agent reinterprets. Each repository can still replace the script.

The skill borrows techniques from three MIT-licensed skills and copies no wording (finding 8): duplicate search first and Must/Should acceptance criteria (tomzx `create-issue`), keeping only information whose removal would change a decision and letting the repository's template win (anyoneanderson `spec-to-issue`), and sizing each issue to fit one fresh context (Matt Pocock `to-tickets`).

### What the user sees

These are the six states an agent can be in when it files an issue, and what it reports in each. They're in the agent's reply, not in the issue.

1. The user asked for the issue, and the search found nothing like it.

   ```
   Filed #1234: Budget amounts take cents
   https://github.com/<owner>/<repo>/issues/1234
   Searched open and closed issues for "budget cents rounding": no match for these words.
   ```

2. The search found an existing issue that covers the work.

   ```
   #1335 (open) already covers this: "Budget amounts take cents".
   I didn't file. Want me to add the new detail to #1335 as a comment?
   ```

   Under auto-approve, the agent adds the comment itself and reports its link.

3. The search couldn't run, failed, or was incomplete. The agent still files, and says so.

   ```
   Duplicate search didn't run: this repo's tracker config has no search verb.
   Run `wfctl install-skills --tracker github` to add it.
   ```

   ```
   Duplicate search was incomplete: the matches filled the limit of 10.
   I searched again with narrower words: "budget line cents".
   ```

4. The agent decided to file on its own, in an attended session.

   ```
   <the full draft>
   File this? yes / change it / skip
   ```

   Under auto-approve, it files without asking. Decompose keeps its own flow, since the user approves the delivery plan first.

5. The permission prompt refused the filing.

   ```
   Not filed: the permission prompt refused it. I recorded the block, and the draft is above.
   ```

6. The work is a security finding, and the repository hasn't turned on filing them.

   ```
   Not filed: this is a security finding, and this repo doesn't allow filing them.
   Where should I report it privately?
   ```

Inside the issue body, the shared format adds four kinds of line:

```
Research scope     This issue asks for research and a recommendation. It doesn't approve
                   code changes or new issues until the findings are reviewed.
Premises           Verified: `list` returns at most 20 issues (github.json, 2026-12-08).
                   Assumed: Jira's search accepts free text. Not checked.
No drawing         No drawing: a one-word copy fix, and a drawing would repeat the title.
Later direction    ## Changes since filing
                   2026-12-07: priority moved from freshness to cost (link to the comment).
```

Each state and line generates a lower-level requirement:

1. States 1 and 3 need the search to report "no match" and "couldn't search" differently. Today a missing verb prints a notice and exits 0, so search needs its own outcome codes.
2. State 4 needs the skill to know whether the user asked. Four of the five filing skills are agent-initiated. Decompose counts as the user's, since the user approves the delivery plan that lists each issue, and so does an ad hoc request from the user.
3. The body lines become sections of the shared format, and `speckit-delivery-plan` points at that format.
4. "Changes since filing" means the skill covers editing an existing issue's body as well as filing a new one.

## Boundaries and Ownership

`docs/architecture/backend-tracker-searches-issues.md` (proposed) holds the one boundary this change moves:

1. The tracker backend finds which issues match the words, because only it knows its tracker's query syntax and API.
2. wfctl reports how the search ended (matches, `none`, `incomplete`, `unsupported`, `no-tracker`, `bad-config`, `failed`, or `timeout`). The backend can't report a missing verb, its own crash, or a full limit it was never told about.
3. The skill picks the search words and decides whether a match is a duplicate, because that means reading each match against the business context of the draft.

`docs/architecture/security-findings-filing-opt-in.md` (proposed) holds a second boundary, added at clarify:

1. The repository's maintainer decides whether its tracker may receive security findings, by merging `file_security_findings` into the trunk's `wfctl.json`. It's off by default, and `install-skills` sets it from a flag or by asking.
2. wfctl checks that setting on the trunk each time the skill files, comments, or edits with `--security`, and refuses unless it's on. It never reads the branch's copy, so an agent can't turn it on for itself.
3. The skill decides whether a finding is a security finding before it reads the search results, and marks it with `--security` when it isn't sure.

The record carries a threat model, so the maintainer accepts it in person.

The skills and the PR-body check move no other boundary. The skills gain one skill and point at it. The PR-body check only changes the name of the guidance it cites, which `wfctl arch none --context evidence-and-derivation` records.

## Software design decisions

- docs/architecture/design/1057-issue-guidance-loads-by-type.md — the issue skill keeps a short core and loads one reference file per issue type
- docs/architecture/design/1057-drawing-choice-shared-reference.md — the rules for choosing a drawing move into one reference both the PR and issue skills link

The search function in the tracker package makes no structural choice, which `wfctl step none brainstorm.software-design --context trackers` records.

The level-3 claims, checked and assumed:

| Checked against the code | Assumed |
| --- | --- |
| `_run_verb` turns any non-zero exit into `failed` (`wfctl/tracker/_tracker.py:514`), so exit status 3 needs its own handling | `gh search issues` can report GitHub's own partial results, or the script calls the search API directly |
| A missing placeholder value is `bad-config` (`_tracker.py:499`), so wfctl always passes `{limit}` | Claude Code's permission prompt treats `wfctl issue search` as a read |
| A tracker read times out after 15 seconds (`_tracker.py:507`) | The Jira example query works |
| "Choosing a drawing" is cited in five places (`_shape.py:75` and `:104`, `cli.py:9933`, the PR template, two tests) | The general drawing rules read correctly outside a PR |
| Only `speckit-analyze` among the filing sites is upstream-derived, and its filing rule is in wfctl's own command file | Agents pick the right issue type often enough for per-type files to help |
| `speckit-delivery-plan` is first-party, and its body rules are at `references/issue-grouping-patterns.md:114-127` | |

## Key Assumptions to Validate

- [ ] The skill flags an unchecked premise. Replay #364 and #545 and confirm the draft marks the premise as assumed.
- [ ] The requirement questions scale with the change. Replay #365, #637, and #27, and a trivial bug as a negative control that should answer none of them.
- [ ] Follow-ups get a done condition and a decision owner. Replay #171 and #807.
- [ ] Search finds a known duplicate. Replay #131 against #127.
- [ ] Direction moves into the body. Replay PFMS #1415 and confirm the body names its prerequisites and the changed priority.
- [ ] A research issue states what it doesn't authorize, and drawings stay proportional across the issue types.
- [ ] In normal wfctl and PFMS development, issues filed with the skill lead to fewer of the downstream problems in findings 3 to 6 than the baseline. #1055's periodic review measures this, with no separate improvement process.

## MVP Scope

In:

1. The `writing-an-issue` skill: a core `SKILL.md`, `references/issue-format.md`, and one reference file each for bug, enhancement, research, epic, and follow-up.
2. The `search` verb: the `{query}` and `{limit}` placeholders, `github-issue-search.sh`, `wfctl issue search` with `--limit` (default 10) and its outcome codes, and the `scaffold-tracker` table.
3. The five filing sites point at the skill and say whether the user asked. `speckit-delivery-plan` points at the shared format and keeps Entry Points and Estimate.
4. `design-levels/references/choosing-a-drawing.md`, with `opening-a-change` keeping its PR-only rules, and the five citations and two tests updated.
5. The security findings setting: `--security` on `wfctl issue create`, `comment`, and `edit`, the trunk read, the `install-skills` flag and prompt, and the `check config` validation.
6. A release note, and a real issue drafted with the installed skill but not filed.

Out:

1. SVG drawings in issues. GitHub shows an SVG in an issue only as an upload, which needs push access and a verb that carries files. Issues use mermaid or ASCII for now, and the SVG upload becomes a follow-up issue.
2. A Jira backend for search. The verb contract supports one, and the `scaffold-tracker` skill tells a backend author how to add it.
3. Installing issue templates into consuming repositories. The skill carries the shared format, and a repository's own template wins where one exists.

## Not Doing (and Why)

- **The skill runs `gh` directly.** The behavior that should be the same every time would live in prose the agent reinterprets, and the skill would only work on GitHub.
- **A query option on `list`.** A backend that ignores the query returns the user's open issues, and the agent would read them as search results.
- **A format check in `wfctl issue create`.** It can confirm headings are there but not whether they say anything, and the baseline found that a longer issue isn't a better one.
- **Rules in each filing skill.** Five copies drift apart, which is what the baseline shows happened.
- **One long `SKILL.md`.** A one-line bug would load the epic and research guidance.

## Open Questions

- The maintainer decides the SVG criterion in #1057's acceptance criteria. This design leaves it unchanged.
- The maintainer accepts `backend-tracker-searches-issues.md` and `security-findings-filing-opt-in.md` before the PR opens. In Claude Code's auto mode, that means running `wfctl arch accept <slug>` for each in their own terminal.
- Row G of the baseline waits on #1038's first measurements.
