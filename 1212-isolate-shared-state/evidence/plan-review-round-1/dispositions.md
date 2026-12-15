# Plan review round 1: what was decided

Evidence for #1183, #1038, and #1062. The reports beside this file are unchanged
copies of round 1's output, and `plan-review.plan.md` is the plan that round read.

## Result

Round 1 raised 35 findings: 1 BLOCKER, 18 MAJOR, and 16 MINOR. Of these, 27 are
corrected, 5 are nonmaterial text edits, and 3 are rejected. No finding needed new
behavior or a change to an accepted record.

Each finding was checked by the agent that wrote the plan. No independent reviewer
has checked these dispositions, so they aren't adjudicated findings in #1038's sense.

## Decisions

| ID | Testing ID | Priority | Requirement or consequence | Disposition | Evidence or change |
| --- | --- | --- | --- | --- | --- |
| PR-001 | none | MAJOR | #1212 Scope: no merge that permits a cap bypass | corrected | #1207 is a merge prerequisite; C57 |
| PR-002 | none | MAJOR | Every approval fix waited on unrelated work | corrected | Measurement work uses the contract on `main` |
| PR-003 | none | MINOR | Accepted record `pipeline-state-is-one-payload` | corrected | Payload field; C58 |
| PR-004 | none | MINOR | None reachable | rejected | In a scratch repo with an unreadable `.git/config`, `git branch --show-current` exits 128, and wfctl reads the branch the same way (`core/_paths.py:74`), so it stops before it reads an ID. A hung lookup is C48. Removed `branch_id_problem`, `settings-unreadable`, and C59 |
| PR-005 | none | MINOR | FR-012: two lines contradicted each other | corrected | Output contract; C60 |
| PR-006 | none | MINOR | None: C23 already tested it | nonmaterial, text kept | Two lines added to the plan |
| PR-007 | none | MINOR | Verify figures would drop after upgrading | corrected | research R12; C55 |
| PR-008 | none | MINOR | Limit already accepted as T2 | rejected | No behavior change. The `_in_window` comment still gets corrected, since it would be false |
| PR-009 | TR-001 | BLOCKER | FR-010, FR-011 | corrected | C53, strengthened on the maintainer's instruction |
| PR-010 | TR-002 | MAJOR | FR-002: the test could pass without the fix | corrected | C2, C11, C28, C30 |
| PR-011 | TR-003 | MAJOR | FR-009, FR-019: another refusal passed the test | corrected | C12, C35 |
| PR-012 | TR-004 | MAJOR | FR-010: the case contradicted it | corrected | C34 |
| PR-013 | TR-005 | MAJOR | FR-017: old runs could read as 0 rounds | corrected | C9, C10 |
| PR-014 | TR-006 | MAJOR | FR-006: two different IDs were never compared | corrected | C32 |
| PR-015 | TR-007 | MAJOR | #1212 criterion: both setups | corrected | C33 |
| PR-016 | TR-008 | MAJOR | FR-007: a `null` ID could match a missing one | corrected | C54 |
| PR-017 | TR-009 | MAJOR | FR-012: the sign-off reason was untested | corrected | C41 |
| PR-018 | TR-010 | MAJOR | FR-024: the reused tests weren't named | corrected | C22 |
| PR-019 | TR-011 | MAJOR | FR-018 and FR-023: two changed callers were untested | corrected | C55, C56 |
| PR-020 | TR-012 | MAJOR | FR-025 | corrected | C43 |
| PR-021 | TR-013 | MAJOR | `AGENTS.md`: exercise each changed skill | corrected | C45 |
| PR-022 | TR-014 | MAJOR | FR-006: correct code would fail the test | corrected | C36 |
| PR-023 | TR-015 | MAJOR | #1212 criterion: both kinds of old folder | corrected | C11, C16 |
| PR-024 | TR-016 | MAJOR | FR-011: the refusal was untested | corrected | C50 |
| PR-025 | TR-017 | MAJOR | FR-018: the riskiest writers were left out | corrected | C16 |
| PR-026 | TR-018 | MINOR | FR-020: the line must say it grants nothing | corrected | C17, C18 |
| PR-027 | TR-019 | MINOR | FR-015: both commands could agree on a wrong count | corrected | C26 |
| PR-028 | TR-020 | MINOR | The test would never reach the ID lookup | corrected | C48 |
| PR-029 | TR-021 | MINOR | FR-011: the test could pass with no lock | corrected | C47 |
| PR-030 | TR-022 | MINOR | FR-004 and #1132: half of the second scan | corrected | C5 |
| PR-031 | TR-023 | MINOR | None | nonmaterial, text kept | Three cross-references |
| PR-032 | TR-024 | MINOR | None | nonmaterial, text kept | C7 reuses an existing test, so there's one fewer to write |
| PR-033 | TR-025 | MINOR | None after the three files change | rejected | On `main`, only three shipped lines mention the variable, and all three change. A test listing every mention would fail on any later, correct one. C44 is now a check inside C45 |
| PR-034 | TR-026 | MINOR | None: `AGENTS.md` already requires `wfctl verify` | nonmaterial, text kept | One completion criterion |
| PR-035 | TR-027 | MINOR | None | nonmaterial, text kept | Two entries restored |

## How the round ran

| Fact | Value | Source |
| --- | --- | --- |
| Trigger | The pipeline's `/plan-review` step, after `/speckit.plan` | session |
| Reviewers | A testing reviewer, then a plan reviewer, each in its own context | session |
| Testing report written | 2026-12-15T14:36Z | file time |
| Plan report written | 2026-12-15T14:41Z | file time |
| Review type | Full, with no earlier report | report |
| Reviewer start times, tokens, and model versions | unknown here | not recorded in this file; `wfctl measure` may recover some from transcripts |

## What happened between the rounds

1. The orchestrator asked for all 35 findings to be fixed, and the agent applied a
   change for every one.
2. A second testing review started at 2026-12-15T14:58Z. The agent stopped it at
   14:59Z, before it wrote a report, because the maintainer had asked for the
   findings to be triaged first. It isn't a completed round.
3. The triage then removed the changes for PR-004 and PR-033. This avoided one
   function, one status value, and two tests. PR-008 needed no behavior change.
4. The stopped review's tokens are rework caused by that order of events, not review
   yield.

Recorded 2026-12-15T15:02Z.
