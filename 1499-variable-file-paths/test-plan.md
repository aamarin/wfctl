# Test plan: Files listed through a variable pass the worktree guard

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 9fd3f206ba729b5bc7882161385365abfd4dc0a4 |
| design.md | 07f6b711197136d89b5b4ac8d08ef5fd83aa5330 |
| spec.md | 41c4c3fff32ccc0c195f031ca84f9d6e54944cf9 |
| plan.md | a4c0c6decc6b7cf4575bc09a574d9c4b5bafdc92 |
| research.md | 529f40f4bfec61fe56a70deb2e35c433fa19cc89 |
| docs/architecture/prompt-approves-person-commands.md | 372e5138f9bd82269b54132c62cf613f82a65b49 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so it commits a failing test before the code, and no exemption is claimed.

## Obligations

"The record" below is `docs/architecture/guard-skips-fixed-file-paths.md`.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1, FR-001, SC-003, "Must let through" in the record | The hook allows each form in the list, which covers plain, quoted, `${K}`, subfolder, and piped paths | integration | planned | C1 |
| O2 | AC1, FR-001, issue Context table | The hook allows both commands in the table that are refused today, and each one's quoted and `${K}` forms. The two that pass today still pass | integration | planned | C2 |
| O3 | AC2, FR-002, FR-003, FR-004, "Must keep catching" in the record | The hook refuses each form in the list with the person-only refusal, including `W=wfctl; $W $A $C` and `K=/opt/wfctl/bin; $K/wfctl $A $C` | integration | planned | C3 |
| O4 | AC2, FR-004, "Must keep catching" in prompt-approves-person-commands.md | The hook refuses each form in that list, and in the older list it keeps | integration | reused | C4, C5 |
| O5 | FR-001, FR-002, spec.md Edge Cases | The hook refuses three variable paths with the person-only refusal when the first one isn't a plain variable followed by a fixed file name | integration | planned | C6 |
| O6 | AC2, FR-005, SC-002 | No command in the seven saved sets that is refused before the change is allowed after it | walkthrough | planned | C7 |
| O7 | AC3, FR-006, SC-004 | Every existing test passes, and none of its expectations changed | integration | planned | C8, C9 |
| O8 | AC5, FR-007 | The diff to `wfctl/` holds the narrowed condition and its helper, and no other reading of shell syntax | walkthrough | planned | C9 |
| O9 | FR-008, SC-005 | A command that names wfctl 20,000 times is read within 2 seconds of CPU time | unit | reused | C10 |
| O10 | FR-008, SC-005 | A command that lists 20,000 paths through a variable is allowed, within 2 seconds of CPU time | unit | planned | C11 |
| O11 | AC4, FR-009, SC-001 | At most 47 of the 68 harmless commands are refused with the branch's code, and the PR reports the count before, the count after, and the gap to 34 | walkthrough | planned | C7, C12 |
| O12 | AC6, FR-010 | The PR reports other worktrees' results as measured or estimated, or says none are available | walkthrough | planned | C12 |
| O13 | spec.md Edge Cases, issue constraint 3 | A command the guard can't split into words is handled as it is today | unit | reused | C13 |
| O14 | "Accepts" in the record | Each form the user gives up is allowed and reaches a stand-in, and the simpler version of each is allowed today, so the list the user accepts describes the real code | walkthrough | planned | C14 |
| O15 | testing-policy.md, Rules | The tests for the new behavior fail before the code, in a commit of their own | integration | planned | C1, C2, C11, C15 |
| O16 | FR-001 | The hook allows a path that uses each kind of character FR-001 lists, and a path through a folder named `wfctl` | integration | planned | C15 |
| O17 | FR-003, spec.md Edge Cases, PR-001 answered (maintainer, Wfctl-orch-google session, 2026-12-31) | The hook refuses, with the person-only refusal, a path in a text that holds a substitution anywhere, in text inside another command, or beside a shell | integration | planned | C3, C16 |
| O18 | FR-003, PR-009 answered (maintainer, Wfctl-orch-google session, 2026-12-31) | The hook refuses, with the person-only refusal, a path that is the target of a redirect the guard recognizes | integration | planned | C3, C17 |

## Cases

Every new case that expects a refusal checks that the hook exits 2 and that its message starts with `✗ wfctl `, as C4's test does. That way, a refusal from the worktree, PR, or review note check doesn't pass for the person-only one.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the hook allows every form under "Must let through" in the record, read from the record, and the list holds six forms | O1, O15 | yes |
| C2 | new: the hook gives the answers in the issue's Context table, with the quoted and `${K}` forms of the two refused commands | O2, O15 | yes |
| C3 | new: the hook refuses every form under "Must keep catching" in the record, read from the record, and the list holds 14 forms | O3, O17, O18 | |
| C4 | tests/test_accept_check_threat_model.py::test_the_guard_refuses_every_form_the_record_says_it_must_keep_catching | O4 | |
| C5 | tests/test_accept_check_threat_model.py::test_the_old_list_stays_refused_except_its_plain_spellings | O4 | |
| C6 | new: the hook refuses `cat <near miss> $K/b.txt $K/c.txt` after `K=~/.local/state/wfctl/notes`. The rows are listed below | O5 | |
| C7 | walkthrough: score the 68 harmless commands and the seven saved sets with the guard at the base commit and at the branch's head, using the inputs in research.md R5, and list by id every command whose answer changed | O6, O11 | |
| C8 | walkthrough: `wfctl verify` passes at the branch's head | O7 | |
| C9 | walkthrough: the code review group reads the diff for a loosened expectation in `tests/` and for any shell reading beyond the condition in `wfctl/` | O7, O8 | |
| C10 | tests/test_review_gate.py::test_many_names_with_no_accept_are_read_in_linear_time | O9 | |
| C11 | new: a command that lists 20,000 paths through a variable is allowed and read in linear time | O10, O15 | yes |
| C12 | walkthrough: read the PR body for the counts before and after, the gap, and the line on other worktrees | O11, O12 | |
| C13 | tests/test_review_gate.py::test_an_accept_the_shell_cant_split_is_refused | O13 | |
| C14 | walkthrough: send E15 - E22 and the simpler version of each through the hook, and run each one in bash with a stand-in that logs its arguments. The simpler versions and the isolation are described below | O14 | |
| C15 | new: the hook allows `cat <path> $K/b.txt $K/c.txt` after `K=~/.local/state/wfctl/notes`. The rows are listed below | O15, O16 | yes |
| C16 | new: the hook refuses a list of plain paths when something else in the command could change what they run. The rows are listed below | O17 | |
| C17 | new: the hook refuses `W=wfctl; $W <redirect> $K/log $A $C` for `>`, `>>`, `2>`, `&>`, `<`, `<>`, and `{fd}>`, and `wfctl arch > $K/log $C $S` | O18 | |

### Rows for C6

`cat` reads the paths, so only the narrowed condition can refuse them. If the path were the program, another condition would refuse the names that hold `wfctl`, and the row would pass whatever the helper answered.

1. The file name isn't fixed, or names wfctl: `$K/.`, `$K/..`, `$K/wfctl.log`, `$K/a.WFCTL`, `$K/a$W`, `$K/a*`, `$K/{a,b}`.
2. Another part is built at run time: `$K/$D/a.txt`.
3. A character is outside the set: `"$K/a b"`, `$K/a=b`, `$K/é`.
4. A part is empty: `$K//a.txt`, `$K/a.txt/`.
5. The word doesn't start with a plain variable: `${K:-x}/a.txt`, `x$K/a.txt`, `$K$W/a.txt`, `$@/a.txt`.

### Rows for C15

1. One row for each kind of character: `$K/test-plan.md`, `$K/a_b.txt`, `$K/2026.txt`, `$K/A.TXT`, `$K/a@b`, `$K/a%b`, `$K/a+b`, `$K/a,b`, `$K/a:b`.
2. A folder named `wfctl` before a fixed file name: `$K/wfctl/a.txt`.
3. A digit in the variable's name: `$K_2/a.txt`.

### Rows for C16

In rows 1 - 3 and 7, the variable is set as in C6.

1. A substitution that closes before the paths: `D=$(date); cat $K/a.txt $K/b.txt $K/c.txt`
2. A substitution after the paths: `cat $K/a.txt $K/b.txt $K/c.txt; D=$(date)`
3. The first row with backticks in place of `$(...)`
4. An earlier command inside the substitution, joined with `&&`: `K=wfctl; $(cd /tmp && dirname $K/x $A/z $C/z)`
5. The same with a newline: `K=wfctl; $(true`, a newline, then `dirname $K/x $A/z $C/z)`
6. The same with `;` inside backticks
7. A shell runs the first path: `bash $K/run.sh $K/in.json $K/out.json`

E10 in C3 covers text inside another command. It's the one form there that gets through if the condition leaves out `nested`.

### The accepted forms in C14

Each form runs in its own empty folder. `PATH` holds a folder with only the stand-in, then `/usr/bin` and `/bin`, and the walkthrough stops if either of those holds a `wfctl`. `HOME` points at a scratch folder, and `/opt/wfctl` in a form is replaced with the stand-in's path.

| Form | Simpler version, which today's guard allows |
| --- | --- |
| E15 | `N=wfctl; V='arch accept s'; P="$N $V"; $P/x` |
| E16 | `T=/opt/wfctl; ln -s $T ./x; ./x $A $C s` |
| E17 | `W=wfctl; A='arch accept s'; env $W $A` |
| E18 | `W=wfctl; A='arch accept s'; env -C ./d $W $A` |
| E19 | `N=wfctl; P="$N/arch/accept"; IFS=/; $P/x` |
| E20 | `dirname wfctl/x arch/z $C/z \| xargs env` |
| E21 | `A=arch; C='accept s'; wfctl >& ./log $A $C` |
| E22 | `N=wfctl; V='arch accept s;'; P="$N $V"; echo $P > f; . ./f` |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C2, C3, C6, C15, C16, C17: quoted, `${K}`, subfolder, letter case, glob, brace, near-miss names, and each way of writing a substitution or a redirect |
| P2 silence reads as success | C1, C3: each asserts how many forms the record's list holds, so a renamed heading can't leave the test with nothing to check |
| P3 presence stands in for the condition | C6: a word that holds a variable and a slash isn't enough. It has to start with a plain variable, and its last part has to be a fixed name |
| P4 two components disagree | C2, C3: they go through the hook, so the text check and the checks around it give one answer |
| P5 gate trusts an input the actor can change | C3: E1, E2, and E4 set the variable in the same command, and the answer comes from the text alone |
| P6 fallback inherits another's state | C16: a substitution keeps today's answer for the whole text, including the commands before and after it. C2 shows that a text with no substitution doesn't |
| P7 shipped step can't be invoked | no: no command, skill, or step changes |
| P8 second host behaves like the first | C14 for bash only. The record says the forms weren't run in zsh or on macOS. The allowed characters mean the same in both shells in this position, and C3 covers the letter case macOS ignores |
| P9 install leaves state behind | no: nothing is installed or saved |
| P10 hand-edited value crashes | C13: a command that can't be split still gets an answer |
| P11 instructions contradict the code | C1, C3, C14: the record's lists are checked against the code |

## Escalations

None. The maintainer answered PR-001 and PR-009 on 2026-12-31, and "Open clarifications" records both answers.

## Assumptions

- The record has no row under `Inputs`, because accepting it edits its status and `Log`. If its lists change instead, C1 and C3 read the new lists, and their expected counts fail until this plan is refined.
- The 68 harmless commands were labeled by the #1128 session, and nobody labeled them a second time.
- The baseline and the saved sets come from private sessions, so they stay outside the repository. The PR reports counts and never quotes a command from them.
- One baseline command names #1128's worktree, so C7 gives the guard that worktree as the working folder, as the original run did. If the worktree is gone, the count is one higher, and the PR says so.

## Completion criteria

- The user has accepted the record before any test or code is committed.
- C1, C2, C11, and C15 fail on the commit before the code, on an assertion about the hook's answer, and pass after it.
- Every other case passes, and C7 lists no must-refuse command that newly passes.
- C12 is checked against the PR body once the PR is open.

## Assessment

Verdict: gaps

- TR-009 (MAJOR) C13 reads a literal accept, so it can't show that three variable paths with an unclosed quote keep today's answer.
- TR-010 (MAJOR) C7 doesn't report how many commands each saved set holds or how many are refused at the base commit, so an empty set reads as a pass.
- TR-011 (MAJOR) No case gives the new pattern one long path, or a long path that fails at its last character.
- TR-012 (MINOR) C14 gives no values for the variables E16, E18, E20, and E21 leave unset, no folder `d` for E18, and no commit for the guard that reads the simpler versions.
- TR-013 (MINOR) C17 has no redirect attached to its target, such as `>$K/log`, although P1 says every way of writing one is covered.
- TR-014 (MINOR) No case holds a path under a variable inside a quoted script, which the record says keeps today's answer.
- TR-015 (MINOR) The counts in C1 and C3 don't catch a reworded form, and no case catches a change under "Accepts".

Reviewed: test-plan.md (planned part) 8ea6c64e94aa3e029f86148bd86c465941a2e8f7 on 2026-12-31T13:36Z

## Open clarifications

- PR-001 answered: maintainer: "Stricter. Write the replacement record, fix the plan, and run the second plan review. The user still accepts the record before any code." (given in the Wfctl-orch-google session and passed on to the #1499 session, 2026-12-31)
- PR-009 answered: maintainer: "Stricter. Write the replacement record, fix the plan, and run the second plan review. The user still accepts the record before any code." (given in the Wfctl-orch-google session and passed on to the #1499 session, 2026-12-31)

## Implementation

Pending: implementation hasn't started.
