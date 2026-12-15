# Plan review round 2: what was decided

Evidence for #1183, #1038, and #1062. The reports beside this file are unchanged
copies. `plan-review.plan.md` and `test-plan.md` are the versions round 2 read,
with the testing reviewer's assessment added.

## Result

Round 2 left 9 findings open: 0 BLOCKER, 4 MAJOR, and 5 MINOR. All 35 from round 1
are closed. Eight of the nine become tasks, and one is deferred.

The plan and the test plan stay as round 2 read them. Editing either one would need a
third review, which the maintainer ruled out. The tasks carry the corrections
instead, and the code and security reviews check the result.

## Decisions

| ID | Testing ID | Priority | Requirement or consequence | Disposition | Correction |
| --- | --- | --- | --- | --- | --- |
| PR-036 | TR-028 | MAJOR | FR-011 and the maintainer's instruction: sign-off reports what succeeded and what failed | task | A `✗` line when the sign-off isn't saved, and a test where the file is saved and the event isn't |
| PR-037 | TR-029 | MAJOR | `spec.md` § Edge Cases: an invalid file doesn't crash wfctl | task | Invalid `sign-off.json` in C54, checked through `status` and `start` |
| PR-038 | TR-030 | MAJOR | FR-006: the rounds belong to the named branch | task | A test of `sign-off --branch` from the `main` checkout |
| PR-039 | TR-031 | MINOR | Two tests had no rule for sorting | task | C22 leaves out the tests that pass `pinned=True` |
| PR-040 | none | MAJOR | FR-007 and FR-011: a cap bypass after both merges | task, after #1207 merges | #1207's `earlier` count applies only when the ID matches, with a rename test |
| PR-041 | none | MINOR | The shipped contract would leave out two fields | task | A fixture state with an approval that has no ID |
| PR-042 | none | MINOR | Old merge order in `spec.md` and `design.md` | deferred | `plan.md` and `tasks.md` carry the maintainer's later decision. Editing the spec would make the test plan's review out of date for a wording change |
| PR-043 | none | MINOR | Two accepted records would disagree | task, after #1207 merges | Add the line to `review-round-window.md` and ask the maintainer to accept it |
| PR-044 | none | MINOR | FR-019: status would offer a sign-off wfctl refuses | task | Apply the old rounds check where status offers the sign-off, and cover it in C12 |

The agent that wrote the plan made these decisions. No independent reviewer has
checked them.

## How the round ran

| Fact | Testing reviewer | Plan reviewer |
| --- | --- | --- |
| Model requested | opus | opus |
| Context | Fresh subagent | Fresh subagent |
| Tokens, as the host reported them | 268,044 | 325,551 |
| Time | 229 s | 298 s |
| Tool calls | 100 | 161 |
| New open findings | 4 | 5, plus the 4 carried |

- Trigger: the maintainer asked for this round on 2026-12-15, after the triage.
- The plan reviewer judged that 6 of the 9 findings came from fixes to round 1:
  PR-036, PR-037, PR-039, PR-040, PR-041, and PR-042. The other 3 are gaps round 1
  missed.
- The plan reviewer agreed with all three round 1 rejections. It corrected the reason
  for PR-004: `get_repo_root` stops the command, not the branch lookup that round 1's
  table cites.

Recorded 2026-12-15T15:12Z.
