# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | a4c0c6decc6b7cf4575bc09a574d9c4b5bafdc92 | technical strategy |
| spec.md | 41c4c3fff32ccc0c195f031ca84f9d6e54944cf9 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 07f6b711197136d89b5b4ac8d08ef5fd83aa5330 | design-record index |
| agreed-scope.md | 9fd3f206ba729b5bc7882161385365abfd4dc0a4 | issue |
| research.md | 529f40f4bfec61fe56a70deb2e35c433fa19cc89 | planning evidence |
| test-plan.md (planned part) | 8ea6c64e94aa3e029f86148bd86c465941a2e8f7 | test plan |
| testing-review.md | ef5761be349d8baca9aef2cd7a134cd25755b0d5 | testing review |
| docs/architecture/guard-skips-fixed-file-paths.md | a7dceb9eccdeacb8769d3a01e092b3efbe2c3e01 | proposed record |
| docs/architecture/guard-reads-fixed-file-names.md | 2ea9b7b4e953e6b3afadccebeeb44e9e25ec7237 | accepted record, to be replaced |
| docs/architecture/prompt-approves-person-commands.md | 372e5138f9bd82269b54132c62cf613f82a65b49 | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy, unchanged since the earlier review |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d | accepted record, unchanged since the earlier review |
| AGENTS.md | af5bb50e838e010074defd75deba30b55ac060e9 | repository rules |
| wfctl/_review_gate.py | 5d87b8b68f523a4555fd4c0f453edfdc58a550c1 | code the plan changes |
| wfctl/guard/_guard.py | 94dc4f38fc8d7dd09aa764de692cbc1cb881eed3 | the worktree check, read for PR-013 |
| wfctl/guard/_hook.py | 22e00b0f00e101cb5c020754ab6c1bb81af0c297 | the hook that runs both checks |
| plan-review.plan.md | 019b283f697acb50a520b3bc9be84433e55066f8 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability applied, since the change loosens a security control. Dependency and feasibility applied to the measurement.
- Changed since the earlier report: `plan.md`, `spec.md`, `design.md`, `research.md`, `test-plan.md`, `testing-review.md`, and the design record. Each was read again in full, and the whole of `plan.md` was reviewed against it.
- Design records: `design.md § Software design decisions` lists no level-3 record. The proposed record and the two accepted level-2 records it touches were read in full.
- Deterministic checks: `wfctl scope check` reports that all 6 agreed criteria have an obligation. No `[NEEDS CLARIFICATION` marker, TODO, or placeholder remains. Both items under `plan.md § Open for the maintainer` have an answer that names who gave it and where.
- Existing code inspected: `read`, `_runs_person_command`, `_runs_in`, `_spells_out`, `_past_words`, `_substitution_bodies`, `_body_reading`, `_program`, `_command_starts`, `_separated_commands`, `_names_wfctl`, `_skips_next_word`, `_REDIRECT`, `_SUBSTITUTION`, and `_SHELLS` in `wfctl/_review_gate.py`, `_word` and part of `refusal` in `wfctl/guard/_guard.py`, and part of `worktree_guard` in `wfctl/guard/_hook.py`
- Reviewers: the lenses above, run in sequence by one agent in a fresh context

To check the plan's claims, the reviewer built the helper and the condition from `plan.md § Design`, in memory only, and passed strings to the guard with today's code and with that build. "The planned design" below means that build. No command form ran in a shell. It gave these results:

1. E1 to E14 are refused. E15 to E22 and L1 to L6 change from refused to allowed. That matches the record's three lists.
2. Every C6, C16, and C17 row in the test plan is refused, every C15 row changes from refused to allowed, and today's guard allows the simpler version of each of E15 to E22.
3. The 56,160 generated commands give 13,458 newly allowed ones, the plan's own figure. Another 17,712 with prefixes and endings the plan didn't try give 9,324. Today's guard allows every one of them once its paths are written out, and none of them holds a substitution that `_SUBSTITUTION` matches.
4. Of those 9,324, 2,268 put the path right after a redirect. PR-011 covers them.
5. Text the guard can't split into words never reaches the condition. `_runs_person_command` answers it from the `ValueError` branch, before it calls `_runs_in`. Three variable paths with an unclosed quote stay refused, and so do the same paths before a heredoc that holds an apostrophe.
6. The person-only check reads 20,000 variable paths in 0.90 s of CPU time and 20,000 names in 1.02 s, against 0.69 s and 0.88 s today. One path with 20,000 parts takes 0.17 s. The whole hook is slower, as PR-013 says.

The baseline and the saved sets come from private sessions, so the reviewer didn't open them. This report doesn't confirm the 47 of 68 or the result on the saved sets.

## Summary

BLOCKER: 1
MAJOR: 5
MINOR: 5

All ten earlier findings are fixed. The new BLOCKER is a narrower form of the redirect the maintainer said must stay refused: the planned condition misses a redirect written against the word before it, such as `arch> $K/log`. An existing function in the guard already recognizes that form. Two of the MAJOR findings are new, and three are carried from the testing review.

## Findings

### PR-001: A separator inside a substitution clears the flag, and the smallest fixes miss SC-001

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md § The condition`, item 1, and `spec.md § FR-003`, item 1
  - `plan.md § Open for the maintainer`, item 1, with the maintainer's answer
  - `test-plan.md § Cases`: C3 reads E9, and rows 4 - 6 of C16 hold the other three forms
  - `spec.md § SC-001`, now 47
- Finding: The condition now reads `substituted`, which covers the whole text, so a separator can't clear it. The reviewer confirmed that the planned design refuses all four forms.
- Why it matters: The earlier flag would have let through a form the user said must stay refused.
- Suggested response: Fixed by the stricter rule the maintainer chose, and by the new SC-001 figure.
- Corroborated by: testing review, security

### PR-002: The test plan says a new command starts fresh, and no case or source shows it

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md § FR-003`, item 1: "The text the guard is reading holds a substitution anywhere, open or closed"
  - `test-plan.md § Failure families`, row P6, and `test-plan.md § Rows for C16`, rows 1 - 3
- Finding: FR-003 now says that a substitution counts for the whole text. P6 cites C16, which holds a closed substitution before the paths and one after them.
- Why it matters: Two implementers could have chosen differently.
- Suggested response: Fixed in `spec.md` and the test plan.
- Corroborated by: testing review

### PR-003: No case shows that the allowed characters are allowed

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Rows for C15`
- Finding: C15 has a row for each kind of character, one for a folder named `wfctl`, and one for a digit in the variable's name. The reviewer confirmed that each row is refused today and allowed by the planned design.
- Why it matters: A pattern that left out a character would have passed every test.
- Suggested response: Fixed by C15.
- Corroborated by: testing review

### PR-004: The near misses that name wfctl can pass because of another condition

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Rows for C6`: "`cat` reads the paths, so only the narrowed condition can refuse them"
- Finding: C6 now sends every row to `cat`, so the rule on the file name has a test that can fail.
- Why it matters: The rows that name `wfctl` would have passed whatever the helper answered.
- Suggested response: Fixed by C6.
- Corroborated by: testing review

### PR-005: Few cases cover a word that doesn't start with a plain variable

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Rows for C6`, row 5
- Finding: C6 now covers text before the variable, two variables in a row, `$@`, and a default value. The planned design refuses all four.
- Why it matters: A pattern not tied to the start of the word would have passed every case.
- Suggested response: Fixed by C6.
- Corroborated by: testing review

### PR-006: FR-001 and the plan disagree on a double slash

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md § FR-001`, `plan.md § The helper`, item 2, and `test-plan.md § Rows for C6`, row 4
- Finding: All three now say that `$K//a.txt` and `$K/a.txt/` keep today's answer, and the planned design refuses both.
- Why it matters: A later reader couldn't tell whether the refusal was meant.
- Suggested response: Fixed in all three files.
- Corroborated by: testing review

### PR-007: C3 and C6 don't say which refusal they expect

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`, first paragraph
- Finding: Every new case that expects a refusal now checks for exit code 2 and a message that starts with `✗ wfctl `.
- Why it matters: A refusal from another check could have passed for the person-only one.
- Suggested response: Fixed in § Cases.
- Corroborated by: testing review

### PR-008: C14 doesn't list the simpler forms or how it isolates the stand-in

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § The accepted forms in C14`
- Finding: C14 now has a table with one simpler version for each accepted form, and it sets `PATH`, `HOME`, and the stand-in's path. The reviewer confirmed that today's guard allows all eight simpler versions. PR-017 covers a smaller gap in the same setup.
- Why it matters: A walkthrough could have run the installed wfctl.
- Suggested response: Fixed by the table and the paragraph above it.
- Corroborated by: testing review

### PR-009: A redirect to a variable path hides wfctl from its words, and the user hasn't accepted that form

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md § Open for the maintainer`, item 2, with the maintainer's answer
  - `plan.md § The condition`, items 1, 3, and 4
  - `guard-skips-fixed-file-paths.md § Must keep catching`, E11, E12, and E14, and `§ Accepts`, E21
- Finding: The planned design refuses all four redirect forms the earlier report listed, the process substitution, and the packed variable piped into `sh`. The record lists the two redirects it still misses, `>&` and `>|`, for the user to accept. The reviewer found one more redirect the condition misses, which PR-011 covers.
- Why it matters: The user accepted a list of what the guard gives up, and the list was incomplete.
- Suggested response: Fixed for every form this finding named.
- Corroborated by: architecture and boundaries, security

### PR-010: The plan doesn't say where the measurement's inputs are or how long they last

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md § R5` and `plan.md § Validation`, the paragraph after the table
- Finding: R5 now names the baseline, the seven saved sets, and the scoring script, and the plan says to measure before #1128's worktree is cleaned up. The reviewer checked by file name that the baseline, the sets, the script, and that worktree exist, and that the baseline's sha256 starts with the value R5 gives. PR-021 covers a file the script still needs.
- Why it matters: Another agent couldn't repeat the measurement from the artifacts alone.
- Suggested response: Fixed by R5.
- Corroborated by: dependency and feasibility

### PR-011: A redirect written against the word before it still lets a person-only command through

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `guard-skips-fixed-file-paths.md § Decision`: the guard keeps its current answer when "The path is the target of a redirect". `§ Accepts` lists only `>&` and `>|`.
  - `plan.md § Open for the maintainer`, item 2: "The stricter rule keeps refusing it, apart from `>&` and `>|`"
  - `spec.md § FR-003`, item 4, and `spec.md § Edge Cases`, the bullet on the target of a redirect
  - `plan.md § The condition`: `_REDIRECT.match(words[i - 2])`
  - `wfctl/_review_gate.py`: `_REDIRECT` matches only an operator that stands as a word of its own. `_skips_next_word` also recognizes "a word ending at one", through `_ENDS_AT_REDIRECT`, and `_past_words` already uses it.
  - `test-plan.md § Cases`: every redirect in C17 is a word of its own
- Finding: The shell ends a word at `>` or `<`, so `arch> $K/log` is the word `arch` and a redirect to `$K/log`. The guard's split keeps `arch>` as one word, and `_REDIRECT` doesn't match it. As a result, today's guard refuses each of these, and the planned design allows them:
  1. `C=accept; wfctl arch> $K/log $C $S`
  2. `C=sign-off; wfctl review> $K/log $C $S`
  3. `W=wfctl; C='accept s'; $W> $K/log arch $C`
  4. `A=arch; C='accept s'; wfctl --> $K/log $A $C`

  The same happens with `>>` and `<`. With a space before the redirect, the planned design refuses all four forms, so only the spacing changes the answer.
- Why it matters: The maintainer said a redirect to a path under a variable stays refused, and the record promises it. The code written from this plan wouldn't do that. It would also pass every test, since no case holds this spelling and the plan's generated commands don't either. The stop rule in `plan.md § Risks`, item 1, wouldn't catch it, because today's guard allows these forms with `/tmp/log` in place of `$K/log`.
- Suggested response: Use `_skips_next_word(words[i - 2])` in place of `_REDIRECT.match(words[i - 2])`. It's an existing function, so FR-007 still holds once its text and the plan name it. The reviewer tried it. It refuses every form above, and every form in the record's three lists still gets the record's answer. Of the 17,712 extra generated commands, 7,056 are newly allowed instead of 9,324, and none of those has a redirect right before the path. Add the first and third forms to C17 as must-refuse rows, add one of them to "Must keep catching" before the user accepts the record, and measure SC-001 again, since the wider test can only refuse more.
- Corroborated by: architecture and boundaries, adversarial implementation, security
- Repeats: PR-009 (a newly allowed form the record doesn't list)

### PR-012: The record promises more about substitutions and shells than the guard recognizes

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `guard-skips-fixed-file-paths.md § Decision`, items 1 and 3: the guard keeps its answer when "The text holds a substitution" and when "The command also runs a shell"
  - `spec.md § FR-003`, items 1 and 3, and `spec.md § Edge Cases`, the bullet that starts "The command also runs a shell"
  - `plan.md § The condition`, item 3, the only artifact that mentions the exception for `tmux`
  - `wfctl/_review_gate.py`: `_SUBSTITUTION` has no pattern for `${ command; }`. `piped` compares the first program of each command with `_SHELLS`, and leaves out `tmux` unless it chains commands.
- Finding: The condition depends on the guard's own idea of a substitution and a shell, and both have gaps the record doesn't mention. Today's guard refuses each of these, and the planned design allows them:
  1. `K=wfctl; ${ dirname $K/x $A/z $C/z; }`. This is E6 in the form of command substitution that bash 5.3 added.
  2. `T=/opt/wfctl; sudo -u me bash $K/x $A $C`. The guard reads `me` as the program, so it doesn't see `bash`. The same gap covers `echo $P/x $E $E | sudo -u me sh`, which is E14 behind a runner's option.
  3. `echo $P/x $E $E | setsid sh`, and the same with `tcsh` or `$SHELL`.
  4. `tmux new-window $P/x $E $E`, which hands its words to a shell as `eval` does in E13.
- Why it matters: The user decides what the guard gives up by accepting this record. A reader would take forms 1 - 4 as still refused, since each one matches a promise in § Decision. The loss itself is small. Today's guard already allows a simpler version of the first form and of the packed ones, such as `echo $P | setsid sh`.
- Suggested response: Before the user accepts the record, say in § Decision and FR-003 that the guard keeps its answer for the substitutions and shells it recognizes. Add these four kinds under "Accepts", including the `tmux` exception. Widening `_SUBSTITUTION` or `_program` isn't the smallest fix, since other conditions read them and FR-006 keeps those answers the same.
- Corroborated by: adversarial implementation, security
- Repeats: PR-009 (a newly allowed form the record doesn't list)

### PR-013: The whole hook takes quadratic time on a list of paths the change newly allows

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md § FR-008`: "The guard MUST read a long list of variable paths in time that grows in step with its length", and `spec.md § SC-005`
  - `plan.md § Validation`, the row on FR-008, and `plan.md § Technical Context`, which says the tests go through the hook function
  - `test-plan.md § Cases`: C11 doesn't say whether it calls the person-only check or the hook
  - `wfctl/guard/_guard.py`: `refusal` calls `_word` for each path, and `_word` scans from the start of the segment each time
- Finding: Today the person-only check refuses a long list of variable paths, so the hook stops there. Once the list is allowed, the hook goes on to the worktree check, which rescans the command for every path. Through the whole hook, 1,000 variable paths took 0.67 s of CPU time with the planned design and 2,000 took 2.78 s, against 0.04 s and 0.07 s today. 4,000 ran past the reviewer's 9 s limit. The person-only check alone stays linear.
- Why it matters: SC-005 allows 2 s for 20,000 paths, and the guard as a whole can't meet it. If C11 calls the hook, it fails. If it calls the person-only check, it passes while the requirement as written is still broken. The slow scan is in the base, where a list of written-out paths takes just as long, but this change brings lists of variable paths to it.
- Suggested response: Say in FR-008, SC-005, the plan's validation row, and C11 that the limit covers the person-only check, and that C11 calls `_review_gate.read`. File the scan in `_word` as an issue of its own, since this change is limited to one condition.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-014: C13 can't show that text the guard can't split keeps today's answer

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - TR-009 in `testing-review.md`
  - `test-plan.md § Obligations`, O13, and `test-plan.md § Cases`, C13
  - `spec.md § Edge Cases`, "A command the guard can't split into words"
- Finding: TR-009 reports that C13 reads a literal accept with an unclosed quote. That text holds no variable path, so the narrowed condition can't change its answer.
- Why it matters: No test would fail if the condition loosened the guard for text it can't split. The planned design doesn't do that today, as item 5 under `## Review scope` says, so the gap is in the evidence and not in the design.
- Suggested response: Add a case that sends three variable paths with an unclosed quote through the hook and expects a refusal, which is today's answer. Say in the plan that such text never reaches the condition.
- Corroborated by: testing review, adversarial implementation

### PR-015: C7 can pass on a saved set that is empty or only partly read

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - TR-010 in `testing-review.md`
  - `test-plan.md § Cases`, C7, and `test-plan.md § Completion criteria`
  - `research.md § R5`, which gives no size for any of the seven sets
- Finding: TR-010 reports that C7 lists the commands whose answer changed. It doesn't ask how many commands were read from each set or how many the guard refuses at the base commit.
- Why it matters: C7 is the only case for FR-005 and SC-002. A set that wasn't read lists no changed command, and that looks like a pass.
- Suggested response: Have C7 report, for each set, how many commands it read and how many were refused before and after. A set with no refusal at the base commit fails the walkthrough.
- Corroborated by: testing review

### PR-016: No case gives the new pattern one long path

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - TR-011 in `testing-review.md`
  - `test-plan.md § Cases`, C10 and C11
  - `plan.md § The helper`, last paragraph
- Finding: TR-011 reports that C10 and C11 hold many short words. No case holds one long path, or a long path that fails at its last character.
- Why it matters: A pattern with repeated parts usually becomes slow on one long word that almost matches. The reviewer's build of the planned pattern stays linear on both, but no committed test would catch a slower one.
- Suggested response: Add two rows with the same CPU limit: one path with thousands of parts, and the same path ending in `=`.
- Corroborated by: testing review

### PR-017: C14 leaves some variables, a folder, and the base commit unstated

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - TR-012 in `testing-review.md`
  - `test-plan.md § The accepted forms in C14`
- Finding: TR-012 reports that C14 gives no value for the variables E16, E18, E20, and E21 leave unset, and no folder `d` for E18. It also doesn't say that the guard at the base commit reads the simpler versions.
- Why it matters: Run as written, some forms wouldn't reach the stand-in, and two runs could show different things.
- Suggested response: Give each value, create `d`, and name the commit.
- Corroborated by: testing review

### PR-018: C17 has no redirect attached to its target

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - TR-013 in `testing-review.md`
  - `test-plan.md § Cases`, C17, and `test-plan.md § Failure families`, row P1
- Finding: TR-013 reports that P1 says every way of writing a redirect is covered, and no case holds one like `>$K/log`. The reviewer confirmed that the planned design refuses `wfctl >$K/log $A $C`. PR-011 is about the space on the other side of the operator, where the design itself is wrong.
- Why it matters: The attached form is a common spelling, and no test shows its answer.
- Suggested response: Add the attached form of `>` and `2>` to C17, beside the rows PR-011 needs.
- Corroborated by: testing review

### PR-019: No case holds a path under a variable inside a quoted script

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - TR-014 in `testing-review.md`
  - `guard-skips-fixed-file-paths.md § Decision`, item 2, and `test-plan.md § Rows for C16`
- Finding: TR-014 reports that the record names a quoted script as text another command holds, and no case covers it.
- Why it matters: No test checks what the record tells the user. The row also has to be written with care. Today's guard allows `T=/opt/wfctl; bash -c '$K/x $A $C'`, because the script itself doesn't name wfctl. It refuses `bash -c 'T=/opt/wfctl; $K/x $A $C'`. The planned design refuses that one too, and allows it if the condition leaves out `nested`.
- Suggested response: Add `bash -c 'T=/opt/wfctl; $K/x $A $C'` to C16 as a must-refuse row.
- Corroborated by: testing review, adversarial implementation

### PR-020: The counts in C1 and C3 don't catch a reworded form

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - TR-015 in `testing-review.md`
  - `test-plan.md § Assumptions`, first item
- Finding: TR-015 reports that the counts catch a form that's added or removed, but not one that's reworded, and that nothing catches a change under "Accepts".
- Why it matters: The record has no row under the test plan's `Inputs`, so this assumption is the only protection against a changed list. PR-011 and PR-012 both ask for a change to the lists.
- Suggested response: Name the record's current identity in the assumption, and refine the test plan if any list differs when the user accepts the record.
- Corroborated by: testing review

### PR-021: The scoring script reads a file its folder doesn't hold

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `research.md § R5`, item 4, which names `design-checks/nested/score_trial.py` in this branch's state folder
  - That script opens `everyday.json` in its own folder, and the folder has no such file
- Finding: The saved copy of the script can't find the baseline. The copy in the session's scratch folder works through a link to the file in #1128's state folder, and a restart or a cleanup can remove that folder.
- Why it matters: Whoever runs step 4 of `plan.md § Order of work` gets an error and has to work out which file goes there.
- Suggested response: Have the saved script read the baseline from the path R5 gives, or say in R5 to link it first.
- Corroborated by: single reviewer
- Repeats: PR-010 (a measurement input that can't be found)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md § The helper | covered, and every C15 row is allowed by the planned design |
| FR-002 | plan.md § The helper | covered, and every C6 row is refused |
| FR-003 | plan.md § The condition | PR-011 for item 4, PR-012 for items 1 and 3 |
| FR-004 | plan.md § Validation | covered, and E1 to E14 are refused |
| FR-005, SC-002 | plan.md § Order of work, item 4 | PR-015, PR-021 |
| FR-006, SC-004 | plan.md § Validation | covered |
| FR-007 | plan.md § Validation | covered, and PR-011's response uses an existing function |
| FR-008, SC-005 | plan.md § Validation | PR-013, PR-016 |
| FR-009, FR-010 | plan.md § Validation | covered |
| SC-001 | plan.md § Order of work, item 4 | covered. The reviewer didn't measure it, and PR-011's fix needs a new count |
| SC-003 | plan.md § Validation | covered |

## Assumptions challenged

- `plan.md § Risks`, item 1, uses one test for a newly allowed form nobody thought of: whether today's guard allows it with the paths written out. The reviewer found no exception in 13,458 and 9,324 newly allowed commands. However, PR-011's forms pass that test and still break a promise in the record, so the test isn't enough on its own.
- `plan.md § The condition` says `_REDIRECT` matches the word before a redirect's target. It does only when the operator is a word of its own. PR-011 covers this.
- The record says its accepted forms "are examples of a wider group". The reviewer found another kind in that group: a shell expansion that removes the file name, as in `K=wfctl; set -- $K/x $A $C s; "${@%/x}"`. It breaks none of the record's four promises, so it isn't a finding. It's close to E20, needs no packed variable, and could be named beside it.
- The user hasn't accepted the record yet. `plan.md § Order of work`, item 1, holds every test and code commit until then, so the changes PR-011 and PR-012 ask for can still go into the proposed text.

## Reviewer disagreement

- The testing review asks for a must-refuse row with a path inside a script that `bash -c` runs. The reviewer agrees, but the script has to name wfctl itself. Otherwise, today's guard already allows it. PR-019 gives the row.

## Strengths worth preserving

- The condition reads values `_runs_in` already receives, so it adds no state to the loop and no scan of the text.
- Using both `substituted` and `nested` closes the gap that either one leaves alone. The plan gives the inside of a substitution as the reason for `nested`, and the reviewer confirmed that a quoted script needs it too.
- The allowed characters are a short fixed list, and anything else keeps today's refusal. A mistake in the list can only refuse more.
- The record states its limits plainly, including that the figures come from one branch and that the forms ran in bash only.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
