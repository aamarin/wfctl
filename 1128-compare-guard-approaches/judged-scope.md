Worktree guard command matching needs a lasting fix

## Goal

The maintainer picks one lasting way for the worktree guard to decide what to block, so a new spelling of a guarded command stops needing its own fix and its own review rounds.

## Context

The worktree guard blocks the PR create and merge commands in `gh`, any `git notes` write, and the wrapped or chained forms of the person-only `wfctl` commands (`arch accept`, `review sign-off`). To decide, it reads the text of each shell command the agent runs. It splits that text with hand-written shell parsing (`_commands`, `_word` and shlex in `wfctl/guard/_guard.py`, plus the checks in `wfctl/_review_gate.py`). Shell has more ways to write a command than a hand-written parser covers, so every round of review finds a form the last fix missed.

The history shows how this goes. About 87 commits on `main` mention the guard, and open issues such as #685, #716, #795, #802, #803, #805, #850, #917, #938 and #1016 each report one form the guard refuses by mistake or lets through. Two examples:

1. #937 stopped the guard from refusing a `$(wfctl state-dir)` substitution. Security run 015 then found four forms the fix let through (0eb800cb): `$(wfctl spec-root wfctl)` and `$(wfctl arch-root)` print a path the user can choose, a quote or backtick in the body hid where it ended, an escaped backslash before a newline hid a second command, and `bash -c`, `eval` or `| sh` re-read the output.
2. The next fix (0fdf564a) kept a list of commands that make the shell read the text again. Security run 016 found `ssh`, `flock -c`, `su -c` and `watch` missing from it, and code run 005 found `/bin/sh -c`, `e\val` and an `eval` one level further out. The fix was reverted (077d7e33), because each round added commands and the next round found more.

This means a form the guard doesn't recognize is either refused when it is harmless, which blocks the agent's work, or let through when it runs a command only a person should run. Every fix costs several review rounds, and none of them shrinks the set of forms still to find.

On #1109 the same pattern hit the PR-body reader (`_sections.visible`). The user chose to replace its hand-written markdown parser with markdown-it-py, and that is the precedent for this issue.

## Visualization

No drawing: the options are three short prose items, and a drawing would repeat the list below.

## Scope

In scope: choosing how the guard decides what to block, and the first step of carrying it out. The maintainer picks from these options, which can be combined:

1. **Use a real shell parser instead of hand parsing.** The candidate is tree-sitter-bash (MIT, accurate). It ships compiled wheels, so it is a heavier dependency than anything wfctl has now, and wfctl has no runtime dependencies beyond `typer` and `rich`. bashlex is pure Python but GPLv3, and wfctl is MIT, so it is ruled out. A parser gives the exact structure of the text, but it can't see commands built at run time (variables, `eval`, aliases). It narrows the gap and doesn't close it.
2. **Enforce at the point of action instead of matching command text.** Today CI trusts every review note it finds, and the guard refuses any way of writing to the notes ref (`git notes`, a push naming the ref, `update-ref`, a wildcard refspec). If CI instead checked that a note was one wfctl could have written, the guard wouldn't have to catch every spelling of a `git notes` write. The same idea may apply to the sign-offs and to opening or merging a PR, where the review check on GitHub already recounts from the notes. Which actions have a checkable result at the point they take effect is part of the open question.
3. **Allowlist rather than denylist where it fits.** The guard lists what it refuses, so any form it didn't think of passes. For some commands, such as a read-only verb with fixed arguments, the guard could list what it accepts and refuse the rest. This fits only where the set of safe commands is small and known.

### Steps

The work goes in steps, each with its own issue. The maintainer stopped step 1 on 2026-12-31. #1418's design goes next, and every other change to the guard, step 2's design included, waits until the maintainer accepts it ([decision](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8267709897)).

Today's guard refuses all 68 harmless commands in the baseline (measured). Each projection below changes one thing on today's guard, and nothing in it is built:

| Step | Still refused, of 68 | Status |
| --- | --- | --- |
| 1. Files listed through a variable (#1499) | 68 | Stopped. It delivers nothing |
| 2. Another worktree, for reads of the spec folder | 58 (projection) | Paused |
| 3. PRs (#900) | 66 at best (projection) | Not started |
| 4. Approvals (#1418 designs it, #1425 builds it) | 22 (projection) | Design in progress |
| Review settings, now part of step 4 | 66 (projection) | #1418 designs how a person approves a change |

Only step 4 can reach the target of 34. If the worktree, PR, review note, and review settings checks were all removed, 48 would still be refused. [The reassessment](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8259935249) has the method, the assumptions, and the options.

1. **Files listed through a variable.** Stopped, with no change to the guard. #1499 tried to narrow the rule that mistakes paths such as `$K/a.txt` for a person-only command, and both plan reviews found a way past the new rule. [`closeout.md`](https://github.com/aamarin/wfctl/blob/1a9a5c0d3e99498aa121fca2a7c2d05c510b314f/1499-variable-file-paths/closeout.md) has the research and the test forms.
2. **Another worktree.** The guard recognizes reads of the spec folder. It needs its own design, and 12 existing guard tests fail in the trial. #1011 belongs here.
3. **PRs, through #900.** Once wfctl opens and merges PRs itself, the guard has to refuse only the raw commands. It still reads command text for those.
4. **Approvals, through #1418 and #1425.** Once each person-only command refuses to run without a person, the guard's text rules for it can go. Removing them is part of this issue, since #1418 leaves the guard's matching out of its scope. The remaining #937 cases belong here: the guard tests for the forms in security run 015 pass without a hand-written list of commands that read their text again. So do the other false refusals of person-only commands, such as #802, #803, #804, #807, #938, and #981.

Out of scope: patching another single form while this is open, which stays with its own issue.

Dependencies: none. #1109's choice of markdown-it-py is a precedent only.

## Decisions and constraints

The maintainer selected the Parable-derived direction on 2026-12-12 and retired it on 2026-12-30, so the implementation plan below is historical. wfctl should now enforce a protected action where it takes effect whenever that's practical, and the maintainer decides each responsibility separately. Today's guard stays in place until then. No replacement is approved.

Verified: the guard parses shell with its own functions (`_commands`, `_word`, `_SEPARATORS` in `wfctl/guard/_guard.py`, 990 lines, with `wfctl/_review_gate.py` at 2325 lines), 2026-12-10.
Verified: #937's fix was reverted after security runs 015 and 016 and code run 005 each found more forms (`git show 077d7e33`), 2026-12-10.
Verified: `AGENTS.md` says CI trusts every note it finds, and that the guard refuses note writes, notes pushes, `update-ref` and `fetch` into `refs/notes/`, 2026-12-10.
Assumed: tree-sitter-bash's wheels exist for every platform wfctl supports. Not checked; a platform with no wheel would show it's wrong.
Assumed: a parser can't close the class of run-time-built commands. A parser that resolved `eval` or an alias would show it's wrong.

Any change has to hold in the main checkout and in a linked worktree, under attended and unattended runs. The agent can edit its own branch, so the check can't read its rules from the branch. If the parser or a list fails to load, that has to read as a refusal and not as success. `prompt-approves-person-commands.md` already lists forms it accepts as not caught, and an option can keep or narrow that list.

### Architectural direction (2026-12-30)

1. wfctl enforces a protected action where it takes effect whenever that's practical. This decision isn't reopened.
2. Parable is no longer the preferred foundation for the whole guard. Retiring it doesn't mean we maintain our own shell parser indefinitely.
3. wfctl owns its governance policies and approval rules. For reading shell syntax, we prefer established software wherever that's practical.
4. Before anyone recommends more custom shell parsing, evidence has to show that existing software isn't enough.
5. wfctl doesn't adopt a shell parser for now, as the parser evaluation recommends (decided 2026-12-31).

### Evaluation before more custom shell parsing

This evaluation comes before any custom shell parsing. It's part of this issue.

1. Identify which of the guard's responsibilities still need to read shell commands after planned changes such as #1418 and #900.
2. Determine which responsibilities can stop reading shell commands altogether.
3. Evaluate existing parsers for the rest, including Parable, Tree-sitter Bash, and `shfmt`.
4. Separate the problems caused by shell parsing from the ones caused by wfctl's governance rules.
5. Compare the options on correctness, false refusals, missed protections, maintenance burden, licensing, portability, startup overhead, and integration complexity.
6. For each viable option, identify how much of today's custom parsing code we could remove.

The evaluation reuses the research merged in #1474 and #1482, and repeats a measurement only when more evidence is needed. [`1128-comparison.md`](https://github.com/aamarin/wfctl/blob/main/docs/architecture/scans/1128-comparison.md) already covers part of it:

- **Items 3 and 5:** it compares the three parsers on agreement with Bash, time per decision, license, and distribution (finding 3).
- **Item 4:** with `shfmt` in place of the guard's own word splitting and the rules unchanged, the guard refused 22 of 80 harmless commands, against 20 today. The rules caused those refusals, not the splitting (finding 3).
- **Item 6:** it gives an upper limit of 1,078 of 2,478 lines removed for one design that checks how a command was launched (finding 4). It has no such figure for each parser.

Limits:

1. Adopting a parser or adding a dependency needs the maintainer's approval.
2. A new research issue is filed only when a distinct deliverable needs one.

## Acceptance criteria

The baseline is the 70 commands the guard refused, out of 1,193 shell calls, in the sessions on this issue's branch up to 2026-12-30. By our reading, 68 of them were harmless. The guard is the one on `main` at c8b2bc82.

- [x] The maintainer records the chosen direction in this issue. Final design remains subject to approval and verification.
- [ ] The issues for the chosen option exist, one per verifiable outcome. Verified by `wfctl issue search` for each.
- [ ] The guard refuses at least 50% fewer harmless commands than the baseline, so at most 34 of the 68. Verified by running those 68 commands through the guard.
- [ ] Every command the guard has to refuse, and refuses at the baseline, is still refused. Verified by the guard tests and the saved must-refuse sets.
- [ ] Each step reports its results before and after the change on the same commands. Verified by reading each step's PR.
- [ ] Each step that changes what the guard refuses is also tested on commands written by a person or an agent that hasn't seen the change. The number of commands fits the size of the change, and the results are reported separately from the 68-command baseline. Verified by reading each step's PR.
- [ ] Results from other representative worktrees are reported when they're available, and each figure says whether it's measured or estimated. Verified by reading each step's PR.
- [ ] A document says which of the guard's responsibilities belong to enforcement where the action takes effect, which to existing shell parsing software, and which to wfctl's own governance rules. Verified by reading it.
- [ ] Any shell parsing that's still needed has a recommendation backed by evidence. Verified by the maintainer reading the evaluation.
- [ ] Any custom parsing logic we keep or add has an explicit justification, with evidence that existing software isn't enough. Verified by the maintainer reading the evaluation.
- [ ] The outcome keeps the existing protections and the original target of at most 34 of the 68 harmless refusals. Verified by the checks that the criteria above name for each.

This issue stays open until all of these are met.

## References

- #937, #997: guard substitution false refusals, and the merge that took the fix out (0eb800cb, 0fdf564a, 077d7e33).
- #1109: the PR-body reader replaced its hand-written markdown parser with markdown-it-py.
- `docs/architecture/prompt-approves-person-commands.md` and `docs/architecture/guard-catches-literal-accept.md`: what the guard promises today.
- `docs/architecture/review-record-in-git-notes.md`: how CI reads review notes.

## Maintainer direction and implementation plan (2026-12-12)

This plan is historical. "Architectural direction (2026-12-30)" above replaces it.

We will evaluate a self-contained shell analyzer derived from Parable. We reuse the grammar, build our own command analyzer, and keep the guard policies in their existing owners. Dippy is an architectural reference, not a dependency. This selects option 1 as the first step, with options 2 and 3 retained for operations that static analysis cannot resolve. No new runtime package or separate parser product.

### Research

- [Parable source at 5b23c838](https://github.com/ldayton/Parable/blob/5b23c838111f1c9c2cb3ef5f1e8170ebc2ce9abe/src/parable.py) is MIT-licensed, pure Python, and has no runtime dependencies. Its 11,077 lines include 5,949 lines of lexer and parser. Static reference analysis found 858 lines (7.7%) of conservative removal candidates, or 2,682 (24.2%) if formatting is separated from parsing first. These are untested estimates, not reduction targets.
- [Dippy](https://github.com/ldayton/Dippy/tree/2edad4a48d616a191c83417552ddc60eb79b526a) vendors an identical copy of Parable at commit 9f7e15734bd3e5bb9fe252d2491d6f61572f0e57, pins its checksum, and uses a 752-line command analyzer. Its [CI run](https://github.com/ldayton/Dippy/actions/runs/27410125941) and Python 3.11 test configuration support evaluating that revision. They do not establish WFCTL compatibility or security.
- Do not copy Dippy's manual scanning of raw expansions, quote stripping, or empty-result error handling. Its [#116](https://github.com/ldayton/Dippy/issues/116) documents lossy token reserialization. Parable's raw expansion operands, heredoc completeness, and [reported parser hang](https://github.com/ldayton/Parable/issues/420) require verification.
- Retain relevant differential testing against Bash and upstream regression cases as development-only verification. Check individual corpus licenses. Discard transpilation, standalone publishing, and unrelated tooling. Do not write a grammar from scratch. Tree-sitter-bash remains a fallback requiring a separate dependency decision.

### Proposed design

```mermaid
flowchart TD
 P["Parable: pinned upstream grammar"] --> V["Private vendored source"]
 D["Dippy: architectural reference"] -.-> A
 V --> A["WFCTL-owned command analyzer"]
 A --> C["Shared structured command facts"]
 C --> W["Worktree guard"]
 C --> R["Review and approval guards"]
 C --> F["Config guard where applicable"]
 T["Regression and provenance checks"] -.-> V
 T -.-> A
```

### Delivery

1. Establish a dedicated worktree and baseline for existing guard tests and hook latency. Inspect the record gate and #1154 config-command work; coordinate rather than duplicate.
2. Prototype both pinned Parable revisions on Python 3.11. Start with unchanged source apart from attribution. Select on observed correctness, termination, compatibility, and startup cost.
3. Implement a narrow WFCTL-owned adapter returning command identities, literal or unresolved arguments, nested executable constructs, quoting and expansion context, command relationships, redirections, and completeness. Do not reserialize or add a second handwritten parser. Unknown or failed analysis must not authorize a protected operation; preserve the documented threat boundary.
4. Migrate relevant guard consumers through core's lazy public contract. Keep trusted installed code and rules separate from agent-editable branches. Do not skip necessary parsing based on a raw-text prefilter. Preserve policy boundaries for attended and unattended operation in main and linked worktrees.
5. Remove unused upstream functionality only in separate changes with passing regression evidence. Keep serializers when they aid verification. No arbitrary line-count target.
6. Track remaining point-of-action enforcement and selective allowlist outcomes separately where needed. Static parsing cannot establish all runtime-generated operations or substitute for trusted evidence and authorization.

### Vendored source provenance

Extend the accepted `docs/architecture/vendor-upstream-skills.md` convention to Python runtime source. It already requires attribution, inventory, shipped notices, and layering over upstream files. Do not create a competing convention.

Proposed placement, subject to architecture checks:

```text
wfctl/core/
    _vendor_parable.py  # upstream-derived source
    _shell.py           # WFCTL-owned adapter
    NOTICES.md          # upstream copyright and full MIT permission text
```

- Use the existing attribution format in the Python header, naming ldayton/Parable, its URL, MIT, and copyright holder (2025 Parable authors). Preserve upstream notices. Distinguish an unchanged vendored file from a locally modified derived file.
- Add an inventory entry and a machine-readable provenance record with upstream repository, full commit, source path, blob ID, original SHA-256, local SHA-256, and local modification history. Keep a single canonical home for pin/checksum facts.
- Commit the initial import separately from local modifications. Keep a reproducible diff from the pinned original, with reasons and regression tests for changes. No downloads or patch application at install or hook execution time.
- Only the adapter imports the private vendor module. Other contexts use core's lazy public contract. No new shared package or map edge is intended. Obtain human approval through the existing architecture process if protected changes are needed.
- Include full notices in the wheel and source distribution and inspect built artifacts. Extend attribution checks or add targeted checks for missing/duplicate provenance, unexpected checksum changes, missing notices, and direct vendor imports. Any lint/type exceptions must be narrowly scoped; do not exclude vendor source from security review.
- Cite Dippy as inspiration; if code is copied, attribute it separately. Attribute copied test fixtures according to their own licenses.
- Review upstream revisions only for relevant correctness, security, or compatibility fixes. Compare local changes against the pinned upstream version, run regression tests, and update the provenance record. No automatic updates or feature parity.

Research was source-level only; no prototype or native tests were run.

## Coordination with live scenarios · 2026-12-29

A guard must decide whether to allow a command. A scenario reviewer needs to know what actually changed and in what order. Both can use facts about shell syntax. Only the second question needs the history of the edits.

**Evidence from #1245.** The [offline probe of the earlier checker](https://github.com/aamarin/wfctl/issues/1245#issuecomment-7983299707) missed writes and flagged a backup that only read the file. The [saved-attempt design](https://github.com/aamarin/wfctl/blob/main/docs/architecture/design/1245-checks-read-saved-attempts.md) rejected enumerating every shell form. A refused command leaves text about an attempt. A recorded invocation and exit status alone do not establish that an approval took effect or when a file changed.

**Evidence from #1424, scenario 5.** Two edits shown as one can make a reassessment appear simultaneous with the fix. The worktree agent reports that two reviewers reproduced a missing uncertainty warning for background commands, including an apostrophe in a comment. Treating every `&` as background work can also cast doubt on later edits when it was only quoted text. The agent reports four examples passed with a scratch correction. These are offline results, not a live observation or an accepted fix. A script can start background work without exposing that fact in the calling command.

**Coordinate before adding another command reader**

- #1128 owns the guard baseline and evaluation of the two pinned Parable revisions. Include sanitized #1245 and #1424 cases in that comparison. Identify which facts are supported, including literal versus operator `&`, comments, and incomplete analysis. Keep guard policy local. Unknown analysis cannot authorize a protected action.
- #1424 owns offline replay and edit ordering. First check what saved file versions, tool calls and timing can establish without interpreting command text. Where the available evidence cannot distinguish orders, show the uncertainty. Preserve the maintainer’s judgment.
- Compare results on the same examples, including a hidden background writer. Record whether any remaining question needs shared syntax facts, stronger capture, or an explicit limitation. Check runner independence before proposing reuse. Do not make the runner import the checkout under test.

This adds evidence and a coordination point. It does not require #1424 to wait for the full guard migration, approve a parser revision, or change either issue’s acceptance criteria.


## Changes since filing

2026-12-30: the maintainer retired the Parable direction, and each responsibility is now decided separately. No acceptance criterion changed ([decision](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8232839720), [merged research](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8234835891)).

2026-12-30: the maintainer replaced the Parable acceptance criteria with outcomes for harmless refusals, existing protection, and measured results. The remaining #937 cases moved from a criterion here to step 4, and #1499 was approved as step 1.

2026-12-30: the maintainer set the direction for shell parsing: prefer established software, and evaluate it before adding custom parsing beyond #1499. Four acceptance criteria were added, and no existing one changed ([decision](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8238114742)).

2026-12-31: the maintainer added the criterion on commands written without seeing the change, decided not to adopt a shell parser for now, and approved the design of step 2 for reads of the spec folder. No existing criterion changed ([decision](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8259729325)).

2026-12-31: the maintainer stopped #1499, which was step 1, so no projection for this issue counts on it anymore. No acceptance criterion changed ([outcome](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8259875695)).

2026-12-31: the maintainer paused every remaining change to the guard, step 2's design included, until the order of #1128 and #1418 is settled. The steps now give each projection on its own against today's guard. No acceptance criterion changed ([reassessment](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8259935249)).

2026-12-31: the maintainer settled the order. #1418's design goes first and now covers changes to the review settings, and every other guard change waits until it's accepted. No acceptance criterion changed ([decision](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8267709897)).
