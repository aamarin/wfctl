# Testing review: Files listed through a variable pass the worktree guard

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 8ea6c64e94aa3e029f86148bd86c465941a2e8f7 | test plan |
| agreed-scope.md | 9fd3f206ba729b5bc7882161385365abfd4dc0a4 | issue |
| design.md | 07f6b711197136d89b5b4ac8d08ef5fd83aa5330 | design |
| spec.md | 41c4c3fff32ccc0c195f031ca84f9d6e54944cf9 | requirements |
| plan.md | a4c0c6decc6b7cf4575bc09a574d9c4b5bafdc92 | plan |
| research.md | 529f40f4bfec61fe56a70deb2e35c433fa19cc89 | research |
| docs/architecture/prompt-approves-person-commands.md | 372e5138f9bd82269b54132c62cf613f82a65b49 | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/guard-skips-fixed-file-paths.md | a7dceb9eccdeacb8769d3a01e092b3efbe2c3e01 | proposed record, with no row in the plan's Inputs |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 5efe3bc82968b70fe9c42de49f5cfb82f49f09e3
- Context: fresh
- Rubric: every part

Every row of the plan's `Inputs` table matches the file on disk. The reviewer read the plan, its inputs, the proposed record, and the tests the `reused` cases name. The reviewer also printed a list of the top-level definitions in `wfctl/_review_gate.py`, but read no function, and no finding rests on that list. The reviewer ran no guard, test, or command form, so this report doesn't confirm what the guard answers today.

## Findings

### TR-001 · BLOCKER · fixed

- About: O3, O17, C3, C16
- Evidence: in the first round, test-plan.md § Cases had no case for a path inside a substitution that holds an earlier command. The plan now has E9 in C3 for `;`, and rows 4 - 6 of C16 for `&&`, a newline, and the backtick spelling.
- Why it matters: code that forgot the substitution at a separator would have passed every case while letting through a form the user said must stay refused.
- Response: E9 and C16 rows 4 - 6 cover all four forms. FR-003 now says the text holds a substitution "anywhere", and the maintainer's answer to PR-001 chose this stricter rule.

### TR-002 · MAJOR · fixed

- About: P6
- Evidence: in the first round, test-plan.md § Failure families P6 cited C2 for a behavior that no command in C2 could show. P6 now cites C16 and says a substitution "keeps today's answer for the whole text, including the commands before and after it".
- Why it matters: no case separated a rule that covers one command from a rule that covers the whole text.
- Response: C16 rows 1 and 2 hold a closed substitution before and after the paths. FR-003 and the Edge Cases in spec.md state the same outcome.

### TR-003 · MAJOR · fixed

- About: O16, C15
- Evidence: in the first round, test-plan.md § Cases tested no allowed character except letters and a dot. C15 now has rows for `-`, `_`, digits, capital letters, `@`, `%`, `+`, `,`, and `:`, and for `$K/wfctl/a.txt`.
- Why it matters: a pattern that left out one of these would have passed every test and still refused an ordinary path.
- Response: C15 covers each kind of character FR-001 lists, plus the folder named `wfctl`, and it has to fail before the code.

### TR-004 · MAJOR · fixed

- About: O5, C6
- Evidence: in the first round, test-plan.md § Cases C6 didn't say which program reads the paths. The section "Rows for C6" now says "`cat` reads the paths, so only the narrowed condition can refuse them".
- Why it matters: with the path as the program, the rows that name `wfctl` would pass whatever the helper answered.
- Response: C6 now sends every row to `cat`, including `$K/wfctl.log` and `$K/a.WFCTL`, so the rule on the file name has a test that can fail.

### TR-005 · MAJOR · fixed

- About: O5, C6, P3
- Evidence: in the first round, test-plan.md § Cases C6 had one row that varied how the word starts. Row 5 of "Rows for C6" now holds `${K:-x}/a.txt`, `x$K/a.txt`, `$K$W/a.txt`, and `$@/a.txt`.
- Why it matters: a pattern not tied to the start of the word would have passed every case.
- Response: C6 row 5 covers text before the variable, two variables in a row, and `$@`.

### TR-006 · MINOR · fixed

- About: O5, C6
- Evidence: in the first round, test-plan.md § Cases had no row for `$K//a.txt`, and spec.md and plan.md disagreed on it. FR-001 now says each part is "a slash followed by at least one" allowed character, and plan.md § The helper says `$K//a.txt` and `$K/a.txt/` stay refused.
- Why it matters: a later reader couldn't tell whether the refusal was meant.
- Response: row 4 of "Rows for C6" holds both forms, and all three files give the same answer.

### TR-007 · MINOR · fixed

- About: O3, O5, C3, C6
- Evidence: in the first round, test-plan.md § Cases said only that the hook refuses. The section now opens by saying every new case that expects a refusal checks for exit code 2 and a message that starts with `✗ wfctl `.
- Why it matters: a refusal from another check could have passed for the person-only one.
- Response: the opening rule of § Cases covers C3, C6, C16, and C17, in the same way as the test C4 names.

### TR-008 · MINOR · fixed

- About: O14, C14
- Evidence: in the first round, test-plan.md § Cases C14 didn't list the simpler versions or say how it kept the installed wfctl out of reach. The section "The accepted forms in C14" now has a table with one simpler version for each of E15 - E22, and sets `PATH`, `HOME`, and the stand-in's path.
- Why it matters: a reader couldn't check the walkthrough, and a form could have run the installed wfctl.
- Response: the table and the isolation paragraph close both parts. TR-012 covers a narrower gap in the same setup.

### TR-009 · MAJOR · open

- About: O13, C13, P10
- Evidence: test-plan.md § Obligations O13 says "A command the guard can't split into words is handled as it is today", from spec.md Edge Cases and constraint 3 in agreed-scope.md. Its only case, C13, reuses `test_an_accept_the_shell_cant_split_is_refused`, which reads the literal words of an accept with an unclosed quote. That text holds no variable and no path, so the narrowed condition can't change its answer. plan.md doesn't say whether the condition also applies to text the guard failed to split.
- Why it matters: C13 passes whether or not the new condition loosens the guard for text it can't split. If it does, a list of variable paths with an unclosed quote could change from refused to allowed, against O13, and no test would fail. The first round's report read C13 as enough, because it assumed the change doesn't reach such text. No input states that.
- Response: add a new case that sends three variable paths with an unclosed quote through the hook, and expects the answer the guard gives at the base commit.

### TR-010 · MAJOR · open

- About: O6, C7, P2
- Evidence: test-plan.md § Cases C7 lists "by id every command whose answer changed", and § Completion criteria asks only that "C7 lists no must-refuse command that newly passes". Neither asks how many commands were read from each saved set, or how many of them the guard refuses at the base commit. P2 names only C1 and C3. The 68 harmless commands have a known count before the change, but research.md R5 gives no size for any of the seven sets.
- Why it matters: C7 is the only case for the saved sets in AC2, FR-005, and SC-002. If a set is empty or only partly read, C7 lists no changed command from it, and that reads as a pass.
- Response: have C7 report, for each of the seven sets, how many commands it read and how many the guard refused before and after. Say that a set with no refusal at the base commit fails the walkthrough, and add C7 to the P2 row.

### TR-011 · MAJOR · open

- About: O9, O10, C10, C11
- Evidence: test-plan.md § Cases C10 repeats a short word 20,000 times, and C11 lists 20,000 paths. Both have many short words. spec.md Edge Cases says of a very long command that the guard "still answers in time that grows in step with the command's length". plan.md § The helper adds a new pattern and says it "reads a long path in linear time". No case holds one long path.
- Why it matters: a pattern with repeated parts usually becomes slow on one long word that almost matches, not on many short words. A helper with that fault passes C10 and C11, and then stalls a hook that runs before every command.
- Response: add two rows with the same CPU limit. One is a single path with thousands of parts. The other is the same path ending in a character outside the set, such as `=`, so the pattern has to fail at the end.

### TR-012 · MINOR · open

- About: O14, C14
- Evidence: test-plan.md § The accepted forms in C14 says "Each form runs in its own empty folder", and O14 says each form reaches a stand-in. The plan gives no values for the variables the forms leave unset: `K` in E16, E18, and E21, and `A` and `C` in E16 and E20. E18 and its simpler version change into a folder `d`, which an empty folder doesn't hold. C14 also doesn't say which commit's guard reads the simpler versions, although O14 says each one "is allowed today".
- Why it matters: run as written, E16, E18, and E21 shouldn't reach the stand-in, since an unset `K` turns `$K/x` into `/x`. Whoever runs the walkthrough has to choose the values, so two runs could show different things.
- Response: give the value of each variable the forms leave unset, create `d` for E18, and say that the guard at the base commit reads the simpler versions.

### TR-013 · MINOR · open

- About: O18, C17, P1
- Evidence: test-plan.md § Failure families P1 says the cases cover "each way of writing a substitution or a redirect". Every redirect in C17, and E12 in the record, has a space before its target, as in `$W > $K/log $A $C`. None is attached to the target, as in `$W >$K/log $A $C` or `$W 2>$K/err.log $A $C`. spec.md Edge Cases covers any path that "is the target of a redirect".
- Why it matters: the attached form is a common way to write a redirect, and FR-003 describes only "the word before the path". C6 shows that text before the variable keeps the refusal, but no case shows it for a redirect between wfctl and its words.
- Response: add the attached form of `>` and `2>` to C17.

### TR-014 · MINOR · open

- About: O17, C3, C16
- Evidence: test-plan.md § Cases says "E10 in C3 covers text inside another command", and E10 is the inside of a substitution. The Decision section of guard-skips-fixed-file-paths.md names two kinds of such text: "the inside of a substitution or a quoted script". No case holds a path under a variable inside a quoted script.
- Why it matters: the record tells the user that a quoted script keeps today's answer, and no test checks it.
- Response: add a row to C16 with the path, and the words that follow it, inside a script that `bash -c` runs.

### TR-015 · MINOR · open

- About: Assumptions, C1, C3, C14
- Evidence: test-plan.md § Assumptions says that if the record's lists change, C1 and C3 read the new lists, "and their expected counts fail until this plan is refined". The counts catch a form that is added or removed, but not one that is reworded or replaced. No case catches a change under "Accepts", since C14 copies the simpler versions of E15 - E22 by hand and holds no count.
- Why it matters: leaving the record out of `Inputs` is sound, because the plan contract gives no row to a file the change edits, and accepting the record edits it. As a result, this assumption is the only protection against a changed list, and it protects less than it says.
- Response: give the record's current id in the assumption, a7dceb9eccdeacb8769d3a01e092b3efbe2c3e01, and say that the plan is refined if any list differs from that version when the user accepts it.

## Disagreements

- design.md § MVP Scope puts "tests that read the record's three lists" in scope. The plan reads two lists in committed tests and covers "Accepts" with C14, a walkthrough. The reviewer doesn't call this a gap, since spec.md asks for no test that pins what the guard gives up.
- agreed-scope.md has the code review group and the maintainer both verify that no other shell reading is added. C9 names only the code review group. The reviewer reads the maintainer's part as the merge approval, which the scope keeps separate.
- C15 varies the characters in the last part of the path only. The reviewer reads that as enough, since FR-001 and plan.md use one set of characters for every part, and a mistake in a folder's part could only refuse more.
