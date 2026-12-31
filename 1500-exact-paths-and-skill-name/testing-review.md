# Testing review: Say that a path is an exact name, and rename the generated file

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 3daafc521d9221d4f4483314a3ab1b635a89c2ee | test plan |
| agreed-scope.md | 658fd25fecad6457807a7154da532b823a7e06a8 | issue #1500, the agreed scope |
| issue #1504 | 12493fce6b90dcc0d83539c9a92b42ec28b6697c | source of O6, O7, and O12 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/developer-confirms-profile-guidance.md | 1f376b69828200edb95ec1208cd9acdd9ebea4e9 | accepted record |
| exceptions/spec.md | 9247d8f8e187072dd083441bd9206881b4bc9347 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of 6ffb9d419fcc651fde2eee4a8265bc5d948902bf after the refinement
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O12; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · MAJOR · fixed

- About: O2, C1, P2
- Evidence: test-plan.md § Obligations O2 said that `--name-only` lists the
  names, "including a deleted file's, which then select the file", and C1 had
  no history with a merge. `log` with the exact name of a file that was added
  and deleted on a merged branch printed nothing and exited 0.
- Why it matters: an agent could look up a deleted formatter setting by its
  exact name, get an empty answer, and conclude that the project never had one.
- Response: C1 now has "a file that was added and deleted on a merged branch",
  and says "With `-m`, each name selects its file". O2 now states the outcome
  with `-m`. I ran it again on Git 2.43.0 with a file from a merged branch, one
  from a branch merged into another branch, and one that a merge dropped.
  Without `-m`, all three gave an empty answer, and with it, each one was found.

### TR-002 · MAJOR · fixed

- About: O7, C4, C5, P2, P4
- Evidence: test-plan.md § Failure families P4 left out the run step in
  `tests/history_analysis_example.py`, which still looked for
  `profile/SKILL.md`, and no case read it.
- Why it matters: after the rename, that step would always pass, so a run where
  the agent saved the text before the developer's yes would look like a good one.
- Response: C4 now checks that the run step "names the same file", and the P4
  row lists the run step.

### TR-003 · MINOR · fixed

- About: O1, C6
- Evidence: test-plan.md § Cases C6 didn't say what the reader records for O1,
  O4, O7, and O9, or where the page's commands write.
- Why it matters: someone could record that C6 ran and miss that a statement
  AC1 asks for is absent.
- Response: C6 now says what to record for each of them, and runs "in a made-up
  home folder".

### TR-004 · MINOR · fixed

- About: Inputs
- Evidence: test-plan.md § Inputs had no row for issue #1504, the source of O6
  and O7.
- Why it matters: a change to #1504's text wouldn't have shown that the
  obligations were out of date.
- Response: `Inputs` now has the row, and its identity matches the issue today.

### TR-005 · MAJOR · open

- About: O12, C6
- Evidence: test-plan.md § Obligations O12 adds something the agent does in a
  correction, which is to tell the developer to replace or delete a copy. Its
  one case is C6, a walkthrough whose `Fails before` cell in test-plan.md §
  Cases is blank. testing-policy.md § Rules says "A change that alters behavior
  commits a failing test before the code that makes it pass. For a bug, the
  test reproduces the bug", and test-plan.md § Policy "claims no exemption".
  The other walkthroughs differ. AC1 and AC4 name reading as their check, and
  O9 is behavior the change keeps. No source gives O12 a reading as its check.
- Why it matters: if a later edit drops the reminder or moves it after item 4
  of the correction, where the agent may stop, every committed test still
  passes. An agent that reads the copy would then keep following an entry that
  came out because the decision wasn't the developer's.
- Response: add a case marked `yes` that reads the correction's steps and checks
  that the step that takes an entry out also mentions a copy. C3 already checks
  the page's order in the same way. The page's text for O12 is already
  committed, so the case is a late one, and the test-planning skill's
  `references/implementing-the-plan.md` says how to show its failure and that
  the maintainer decides on its order.

### TR-006 · MINOR · open

- About: O12, C6
- Evidence: test-plan.md § Obligations O12 ends with "and the guide says so
  too". For O12, test-plan.md § Cases C6 says only to "record which step
  mentions a copy", and only the page has steps. C4 reads the guide's paths and
  C5 its use of one word, so neither would notice the missing sentence.
- Why it matters: someone could complete C6 as written while the guide says
  nothing about a copy. The guide is what a developer reads before they make
  one.
- Response: have C6 record what the guide says about a copy too, or have the
  case from TR-005 read both files.

### TR-007 · MINOR · open

- About: O11, C10, the no-spec reason
- Evidence: test-plan.md § Cases marks C10 `yes` under `Fails before`, so O11
  changes what a scan can list in a partial clone. exceptions/spec.md says
  "what a scan reads, asks, refuses, and saves stays the same", then names the
  differences one by one, including the reminder in O12. It doesn't name O11.
  I ran the page's current options in a partial clone, and `log` stopped with
  "unable to read" and exit code 128 after 3 of the 10 names. With renames
  turned off, it listed all 10.
- Why it matters: no test misses anything. The maintainer reads that reason to
  judge whether the change needed a spec, and it leaves out one of the
  behaviors the plan shows.
- Response: record the reason again so that it names O11, and leave the plan as
  it is.

## Disagreements

1. O6 cites the maintainer's decision for the folder's name. #1504 decides what
   the file is called, that it's "an ordinary private skill", and that the
   evidence stays on the machine. It doesn't name a folder. I read the matching
   folder name as following from "an ordinary private skill", so I didn't call
   it an outcome with no source.
2. The agreed scope for #1500 covers the text around the reading commands and
   one line in #1438's spec, and it doesn't mention the rename. I took #1504 as
   the rename's source, as the plan does. Whether the rename belongs in this
   change isn't a testing question.
3. Neither source of O12 says that the agent tells the developer about a copy.
   #1504 allows the copy, and the record says that the entry "comes out". I read
   the reminder as following from the two together, since the agent can't take
   an entry out of a copy it doesn't know about. So I didn't call it an outcome
   with no source.
4. O11 says that the options list every name in a partial clone, "even when file
   content is missing". That isn't true of a clone that also left out folder
   listings (`--filter=tree:0`), where `log` stopped at once with exit code 128.
   I read O11 as covering missing file content only, and its second sentence,
   which C6 records, as covering the rest.
5. O11 cites FR-004 in #1438's spec, and `Inputs` has no row for that spec. The
   change edits it for O5, and the plan's contract gives an edited file no row,
   so I didn't report it.
