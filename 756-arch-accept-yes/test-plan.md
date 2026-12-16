# Test plan: Accept several records with one approval

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | 001abb841673fbd4235168b5c1597bc68d2f98b4 |
| design.md | 291dcca8ec4e8ed1c3b33e2ead00e356e9d72142 |
| plan.md | be930ca84417ef962b044c41965059c546953404 |
| research.md | 3466b723f2f7eefa43457cbe5cb155e0c141d2fd |
| data-model.md | 8bbf24211985105e76982be3dede4da4fb22d053 |
| quickstart.md | d9c1dae07c78b054640e1ac6d35d6a2f266e2512 |
| contracts/cli.md | 209055e91f4b8aa108b0ea2223eb9c2bba7d078d |
| issue #756 | 1d47501672eecf29691c05f1057b2efdc8c6ca15 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/amended-record-needs-new-accept.md | 5706e00703094a127c5c10650345dd5d4ca71367 |
| docs/architecture/accept-supersedes-predecessor.md | 0da9a3721ea6a9b812c1a9d10108d03c69d981dc |
| docs/architecture/agent-accepts-own-records.md | c34a4530aa8ec5c6e60d7f765ed187d53da81cd3 |
| docs/architecture/design/756-accept-checks-before-writing.md | 80c6cb98786a5ac581db36c8a060312a1705801a |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters a command's behavior, so each new behavior commits a failing test before its code. It also edits the `testing-strategy` skill under `wfctl/agents/`, so the author runs `uv run wfctl install-skills` and exercises that skill's closing lines. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-011 | Naming several valid records accepts each one, in the order named, with one new `accepted` line in each `Log` | unit | planned | C1 |
| O2 | FR-003 | If any named record fails a check, no file changes, the output says nothing was accepted, and the exit code is 1. This holds for one name as well as several | unit | planned | C2, C3, C42 |
| O3 | FR-002 | Every failing record's problems print in one run | unit | planned | C3 |
| O4 | FR-012 | A finished run ends with the count, such as `2 of 2 accepted`, for one record as well as several | unit | planned | C1, C4 |
| O5 | FR-013, FR-014, plan.md, What a failed write prints | If a record can't be read or written after its check, the run stops, exits 1, gives the partial count, and lists the accepted and the outstanding records. wfctl writes nothing to the record that failed | unit | planned | C5 |
| O6 | FR-013, FR-014 | The command printed after a failed write accepts only the outstanding records, and no `Log` gains a second `accepted` line | unit | planned | C6 |
| O7 | User Story 3, scenario 3 | Running the original command again after a failed write refuses, says the first record is already accepted, and changes nothing | unit | planned | C7 |
| O8 | FR-001, data-model.md rules 1 and 3 | A name given twice counts once, at its first position, and gets one `accepted` line | unit | planned | C8 |
| O9 | FR-011 | Naming a record and the one that supersedes it leaves the same files as two separate accepts in that order | unit | planned | C9 |
| O10 | FR-005, research R6 | In the user's own terminal, names without `--yes` are refused before any record is checked, the output gives the same command with `--yes`, and nothing changes | unit | planned | C10 |
| O11 | FR-009 | In the user's own terminal, the `Log` line reads `confirmed with --yes at a terminal` | unit | planned | C1, C4 |
| O12 | FR-006, FR-009 | After Claude Code's prompt, the `Log` line reads `approved at the permission prompt`, with or without `--yes` | unit | planned | C11 |
| O13 | FR-004 | No form of the command accepts a record it doesn't name. With no names, it lists, writes nothing, and exits 1, with or without `--yes` | unit | planned | C1, C12 |
| O14 | FR-008 | `--agreed` is refused as an unknown option and writes nothing | unit | planned | C13 |
| O15 | FR-010 | An older citation in a `Log` stays as written when its record is accepted again | unit | planned | C14 |
| O16 | FR-015 | `--dry-run` and `check-accept` check every named record, print the same output as each other, write nothing, and exit 1 if any record fails and 0 otherwise. They run the same with no terminal, with no host that asks, and at a terminal without `--yes` or the `ask` rules | unit | planned | C15 |
| O17 | FR-016 | `agent-accept` takes one record, keeps its refusals, and prints what it prints today | unit | planned | C16, C35, C36 |
| O18 | FR-016 | The guard lets the plain form with several names and `--yes` reach the prompt in a mode that asks, and refuses it in auto mode. It still reads `--agreed` as it does today | unit | planned | C17, C37 |
| O19 | FR-007, plan.md step 6 | With no terminal and no host that asks, the accept refuses, with or without `--yes`, and writes nothing. A failing record's problems still print first | unit | planned | C18 |
| O20 | SC-005 | Claude Code asks before the form with several names runs, and shows every name | walkthrough | planned | C19 |
| O21 | FR-017 | The help text, the listing, `doctor`'s line, the reference page, and the shipped skill and its template all give the new form, none prints `--agreed`, and each command they give works | unit, walkthrough | planned | C12, C20, C21, C22 |
| O22 | spec.md, Edge Cases; research R4 | If a record is accepted and its older record can't be marked, the run stops, exits 1, prints the line to add by hand, counts the record as accepted, and lists the rest as outstanding | unit | planned | C23, C34 |
| O23 | User Story 1, scenario 4 | An amended record and a changed drawing can be accepted in the same run as a proposed record | unit | planned | C24 |
| O24 | FR-009 | A drawing's fingerprint still follows the new `Log` wording, and `doctor` still reads it | unit | planned | C25 |
| O25 | FR-011, Clarifications | An accepted record named after the one that supersedes it is refused before any file changes, and the output says to name it first or leave it out. The dry run refuses it too | unit | planned | C26 |
| O26 | contracts/cli.md, research R5 | Every command wfctl prints for the user to run quotes a name that holds a space and puts a name that starts with `-` after `--`, so pasting it accepts the right records | unit | planned | C27 |
| O27 | research R2 | When two names in a run are related, the dry run says what the real run then does, with the same record names | unit | planned | C28 |
| O28 | research R3, plan.md step 7 | If the older record changes after the checks so that it can no longer be marked, the record that supersedes it isn't written and is listed as outstanding. If the older record was retired instead, the record is accepted and the older one stays as it is | unit | planned | C29 |
| O29 | plan.md, A record that changes during the run | A named record whose text or drawing changed after its check isn't accepted and keeps the edit. The output says it changed, and the run ends like any other failed write. The records accepted before it stay accepted | unit | planned | C30 |
| O30 | plan.md, A record that changes during the run | A record that didn't change is still accepted when it was saved with Windows line endings | unit | planned | C31 |
| O31 | data-model.md, The approval wording | In the user's own terminal with Claude Code's variable set, the accept still needs `--yes` and writes the terminal wording | unit | planned | C32 |
| O32 | contracts/cli.md | After a failed write, an empty accepted or outstanding list reads `none`, and no command is printed when nothing is outstanding | unit | planned | C33, C34 |
| O33 | spec.md, Edge Cases | A run that's killed partway prints no count, and each record's status shows whether it was accepted | unit | planned | C38 |
| O34 | contracts/cli.md | If several names match no record, each one is reported, and the list of records that could be accepted prints once | unit | planned | C40 |
| O35 | plan.md step 1 | The accept refuses when the guard hook or an `ask` rule is missing, as it does today | unit | reused | C39 |
| O36 | contracts/cli.md | A blank name beside a valid one is refused, and nothing is accepted. A run with only a blank name acts as if no names were given | unit | planned | C41, C42 |
| O37 | research R3, plan.md step 7 | A record that only needs its drawing signed off is accepted whatever the state of its older record | unit | planned | C43 |

## Cases

Every case that runs the accept checks three things: the exit code, the closing lines (or that they're absent), and the bytes of every record in the folder. A case below says what each of them is. A case that accepts several records names them out of alphabetical order, since wfctl loads records alphabetically and a test that named them that way couldn't tell the two orders apart.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: two proposed records named with `--yes`, out of alphabetical order, with a third valid record in the folder. Both named records get their `✓` and `Logged` lines in the order named and one new `accepted` line each. The run ends with `2 of 2 accepted` and exits 0, and the third record is unchanged | O1, O4, O11, O13 | yes |
| C2 | new: one valid record beside one that fails, named first and then last. The run prints `✗ <name> cannot be accepted yet.` with the failing record's name and its problem, then `Nothing was accepted.`, exits 1, and leaves both files unchanged. One row uses a record with no drawing, and one uses a misspelled name, where the output gives the misspelled name and suggests the closest record | O2 | yes |
| C3 | new: two records that fail different checks. Both problems print, then `Nothing was accepted.` once, with exit 1 and no file changed | O2, O3 | yes |
| C4 | tests/test_arch_accept.py::test_the_success_line_quotes_the_log_entry_it_wrote, changed to accept with `--yes` and expect the terminal wording, `1 of 1 accepted` as the last line, and exit 0. test_a_revision_with_no_supersedes_writes_only_its_own_two_lines in the same file, changed to expect three lines, the last one the count | O4, O11 | yes |
| C5 | new: three valid records, where the second one can't be read or written. The run prints `✗ wfctl couldn't write record-b.` and `1 of 3 accepted`, lists the first as accepted and the other two as outstanding in the order named, and exits 1. The first file is accepted, wfctl writes nothing to the second, and the third is unchanged. Three rows: replacing the file fails inside `write_atomic`, the file is moved away while the first record is written, and the file is saved with bytes that aren't UTF-8 just before its write | O5 | yes |
| C6 | new: the command printed by C5's first row, parsed from the output and run, names only the other two, accepts them, ends with `2 of 2 accepted`, and exits 0. Each of the three `Log` sections has exactly one new `accepted` line | O6 | yes |
| C7 | new: the original command of C5's first row, run again, says the first record is already accepted, prints `Nothing was accepted.`, exits 1, and changes no file | O7 | yes |
| C8 | new: the names `b a b` accept `b` and then `a`, with one `accepted` line each, `2 of 2 accepted`, and exit 0 | O8 | yes |
| C9 | new: a proposed record and its proposed successor, accepted together and accepted one at a time, end with the same files, in both orders. Each run together ends with `2 of 2 accepted` and exits 0 | O9 | yes |
| C10 | tests/test_arch_accept.py::test_a_missing_citation_is_refused_before_anything_is_written, changed to name several records without `--yes` at a terminal. It prints `✗ Add --yes to accept:` and the command with every name in order, exits 1, and changes no file. One of the names would fail its check, and its problem doesn't print | O10 | yes |
| C11 | tests/test_arch_accept.py::test_with_no_terminal_under_claude_code_the_accept_writes_its_log_line, its rows changed to a run with `--yes` and one without. Both get the prompt wording, end with `1 of 1 accepted`, and exit 0 | O12 | yes |
| C12 | tests/test_arch_accept.py::test_naming_no_record_lists_what_could_be_accepted, changed to run with and without `--yes`, leave every file unchanged, and end with `wfctl arch accept <slug>... --yes`. It already checks the list and exit 1 | O13, O21 | yes |
| C13 | new: `--agreed "x"` beside a valid name gets the option parser's unknown option error, exits 2, and writes nothing, at a terminal and under Claude Code | O14 | yes |
| C14 | tests/test_arch_accept.py::test_accepting_an_amended_record_writes_a_new_accepted_line, changed to start from a `Log` with an older citation and compare every earlier line | O15 | yes |
| C15 | new: a dry run and `check-accept`, run on one valid and one invalid record in both orders, and on two valid ones. They print the same output, with a `would be accepted` line for each valid record and the problems of each invalid one, leave out `Nothing was accepted.` and the count, and write nothing. They exit 1 when the invalid record is named first, 1 when it's named last, and 0 when both are valid. Each runs in two settings, neither with `--yes`: no terminal and no host that asks, and a terminal with Claude Code's variable set and no `ask` rules in the settings. The output and exit codes are the same in both | O16 | yes |
| C16 | tests/test_arch_agent_accept.py, the whole file except its citation test, unchanged apart from its listing test, which also checks that the listing has no `--yes` | O17 | |
| C17 | new: rows for `wfctl arch accept a b --yes` and `wfctl arch accept --yes` in the guard's mode tests | O18 | |
| C18 | tests/test_arch_accept.py::test_with_no_terminal_and_no_claude_code_the_accept_still_refuses, changed to run with and without `--yes`. It already checks the refusal, exit 1, and the unchanged file. One more row names a record that fails its check, and prints its problem and `Nothing was accepted.` in place of that refusal | O19 | yes |
| C19 | walkthrough: with the tool reinstalled from this branch, run the form with two names in a default-mode Claude Code session, and see the prompt show both names | O20 | |
| C20 | new: `doctor`'s line for a changed drawing prints `wfctl arch accept --yes -- <slug>`, and that command, run, signs off on the drawing and exits 0 | O21 | yes |
| C21 | tests/test_testing_strategy_skill.py, its accept-line test changed to expect `--yes` in the skill and in its template | O21 | yes |
| C22 | walkthrough: after `install-skills`, search the installed skills, `docs/reference.md`, and the command's help for `--agreed`, and find none outside the guard's own section. Check that the help shows `--yes`, and that `docs/reference.md` shows the new command, both `Log` wordings, and the output after a failed write. Then follow the installed `testing-strategy` skill's closing lines for a made-up policy name, and run the command they give in C19's session. wfctl reports the name as unknown, which shows that it read the command's options | O21 | |
| C23 | new: two records, where the first is accepted and its older record can't be marked. The run prints the line to add by hand and `1 of 2 accepted`, lists the first as accepted and the second as outstanding, prints the command for the second, and exits 1. The second file is unchanged | O22 | yes |
| C24 | new: a proposed record, an amended one, and one with a changed drawing, named together. They get an `accepted`, an `accepted`, and a `redrawn` line, each with the terminal wording. The run ends with `3 of 3 accepted` and exits 0 | O23 | yes |
| C25 | tests/test_arch_drawing_fingerprint.py::test_the_accepted_line_ends_with_the_svgs_link_and_fingerprint for the `Log` line, and test_accepting_a_changed_record_appends_a_redrawn_line_and_clears_the_warning in the same file for `doctor`, both changed to accept with `--yes` | O24 | yes |
| C26 | new: an amended record, and then one with a changed drawing, named after the record that supersedes it. The real run prints the contract's refusal with both names and `Nothing was accepted.`, and the dry run prints the same refusal. Both exit 1 and change no file | O25 | yes |
| C27 | new: names holding a space and a leading `-`, in two runs. The one without `--yes` at a terminal prints `✗ Add --yes to accept:` and a command, and exits 1. The one whose first write fails prints `0 of 2 accepted` and a command, and exits 1. Neither changes a file. Each printed command, split as a shell would split it and run, accepts both records, ends with `2 of 2 accepted`, and exits 0 | O26 | yes |
| C28 | new: the dry run and the real run say the same about the older record, for a proposed record named before its successor, and for two records that both supersede one accepted record, where the second message names the first. The dry run exits 0 and changes no file. The real run ends with `2 of 2 accepted` and exits 0 | O27 | yes |
| C29 | new: two valid records, where the second supersedes an accepted one that changes while the first is written. If the older record lost its `## Log`, the run gives that reason and `1 of 2 accepted`, lists the second as outstanding, exits 1, and leaves the second file unchanged. If it was retired, the run ends with `2 of 2 accepted` and exits 0, and the older record stays as it is | O28 | yes |
| C30 | new: three valid records, where the second one changes after its check. The run prints `✗ record-b changed after wfctl checked it, so it wasn't accepted.` and `1 of 3 accepted`, lists the first as accepted and the other two as outstanding, and exits 1. The first stays accepted. The second keeps its edit and gets no `Log` line, and the third is unchanged. The rows cover every combination of three things: the second record is proposed or needs only its drawing signed off, the edit is to its text or its drawing, and it lands while the first record is written or just before the second one's own write. Two more rows make the drawing edit just before the write one that another check would refuse: a proposed record's drawing is removed, and a changed drawing is put back to the version already signed off | O29 | yes |
| C31 | new: a record saved with Windows line endings is accepted through the command, ends with `1 of 1 accepted`, and exits 0 | O30 | yes |
| C32 | tests/test_arch_accept.py::test_at_a_terminal_the_citation_is_still_required, changed to leave out `--yes` and be refused, then pass it and get the terminal wording. It already sets Claude Code's variable and checks exit 1 and the unchanged file | O31 | yes |
| C33 | new: the first of two writes fails. The run prints `0 of 2 accepted` and `Accepted: none`, lists both as outstanding, prints the command for both, exits 1, and changes no file | O32 | yes |
| C34 | new: two records, where the last one is accepted and its older record can't be marked. The run prints `2 of 2 accepted`, lists both as accepted, prints `Outstanding: none` and no command, and exits 1 | O22, O32 | yes |
| C35 | new: the full output and exit code of one `agent-accept` that succeeds and one that's refused, compared with what it prints at the base commit | O17 | |
| C36 | new: `agent-accept` with two names is refused, exits 2, and writes neither | O17 | |
| C37 | tests/test_review_gate.py, its `--agreed` rows, unchanged | O18 | |
| C38 | new: an interrupt during the second of two writes leaves the first record `accepted` and the second `proposed`, prints no count, and exits 130 | O33 | yes |
| C39 | tests/test_prompted_needs_ask_rule.py::test_each_command_refuses_under_claude_code_without_the_protections | O35 | |
| C40 | new: two names that match no record and aren't close to one, beside a third record that fails a check. Each gets its own line, the list of records that could be accepted prints once, after all three, then `Nothing was accepted.`, with exit 1 | O34 | yes |
| C41 | new: a blank name beside a valid one, named first and then last. The run prints `✗ No record ''.`, the list of records that could be accepted, and `Nothing was accepted.`, exits 1, and changes no file. The dry run refuses it too | O36 | yes |
| C42 | tests/test_arch_accept_dry_run.py, the four tests that compare a refused dry run with the real run: test_a_dry_run_lists_every_blocker_in_order_and_exits_1, test_a_dry_run_of_a_record_that_is_not_proposed_refuses_as_accept_does, test_a_dry_run_with_no_slug_or_an_unknown_one_refuses_as_accept_does, and test_a_dry_run_refuses_a_predecessor_the_accept_would_refuse. Each names one record. They change to pass `--yes` on the real run and expect the dry run's output followed by `Nothing was accepted.` The blank name row keeps expecting the same output from both, since it acts as no names | O2, O36 | yes |
| C43 | new: an accepted record whose drawing changed and whose older record is gone from the folder. The accept signs off the drawing with one `redrawn` line, ends with `1 of 1 accepted`, and exits 0, and the dry run says the drawing would be signed off | O37 | yes |

### Promised outcomes

An obligation can hold several results, so its ID alone doesn't show that each one is checked. This table splits the sources into single results, and each row has two parts to check:

1. The case states an assertion for the result.
2. The last column names a defect the case must detect, which is something the code could do wrong that would break the result. The case counts only if that defect would show up in the setup it describes.

A result that has to hold on more than one path or setting gets a row for each. A change to a source adds its new results here first.

| Source | Result | Checked by | Fails if the code |
| --- | --- | --- | --- |
| Story 1.1, FR-001 | every named record is accepted | C1 | accepts only the first name |
| Story 1.1, FR-011 | records are accepted in the order named | C1 | goes through the loaded records and picks the named ones |
| Story 1.1 | each `Log` gains one `accepted` line | C1 | writes the status without the line, or writes the line twice |
| Story 1.1, FR-012 | the output ends with the count | C1 | prints the count before the last record's lines, or not at all |
| Contract, row 1 | each record's `✓` and `Logged` lines print | C1 | prints only the count when several records are named |
| Contract, row 1 | a finished run exits 0 | C1 | exits 1 whenever it prints a count |
| FR-012 | a single record gets a count | C4 | prints the count only for two or more names |
| FR-012 | nothing else is added to a single record's output | C4 | prints the accepted and outstanding lists on every run |
| Story 1.2, FR-002, FR-003, SC-003 | a failing record named last leaves every file unchanged | C2 | writes each record as soon as it passes |
| Story 1.2, FR-002, FR-003, SC-003 | a failing record named first leaves every file unchanged | C2 | decides from the last record's result |
| Story 1.2 | the output names the failing record | C2 | prints the problems with no name above them |
| Story 1.2 | the failing record's problem prints | C2 | prints only that nothing was accepted |
| Story 1.2, FR-003 | the output says nothing was accepted, for several names | C2 | leaves the sentence out |
| FR-003 | the output says nothing was accepted, for one name | C42 | prints the sentence only for two or more names |
| Story 1.2, FR-003 | a failed check exits 1 | C2 | prints the problems and exits 0 |
| Story 1.3, FR-002 | every failing record's problems print | C3 | stops at the first failure |
| Contract, row 2 | the sentence prints once, after every problem | C3 | prints it under each failing record |
| Story 1.4 | each kind of record gets its own `Log` line in one run | C24 | writes an `accepted` line for a changed drawing |
| Story 1.4 | three kinds count as three | C24 | leaves a drawing sign-off out of the count |
| Edge case, unknown name | an unknown name beside a valid one accepts nothing | C2 | skips a name it can't find and accepts the rest |
| Edge case, unknown name | the output suggests the closest name | C2 | prints only that there's no such record |
| Contract, unknown names | each unknown name is reported | C40 | stops at the first unknown name, as the code does today |
| Contract, unknown names | the list prints once, after every problem | C40 | prints the list under each unknown name |
| Contract, blank name | a blank name beside a valid one accepts nothing, in either position | C41 | drops blank names and accepts the rest |
| Contract, blank name | the dry run refuses it too | C41 | drops blank names only on a dry run |
| Contract, blank name | a blank name alone acts as no names | C42 | reports a blank name as an unknown record when it's the only one |
| Edge case, same name twice | it counts once | C8 | counts every name typed, for `2 of 3` or `3 of 3` |
| Edge case, same name twice | it gets one `accepted` line | C8 | doesn't remove repeats, so the second one fails its check |
| Data model, rule 1 | it keeps its first position | C8 | keeps the last of each repeated name, or sorts the names |
| FR-004 | a record the command doesn't name stays as it was | C1 | accepts every record that could be accepted |
| FR-004, edge case, no names | it lists what could be accepted | C12 | prints only that a name is needed |
| FR-004, edge case, no names | it changes nothing | C12 | accepts every listed record when `--yes` is given |
| FR-004, edge case, no names | it exits 1 | C12 | exits 0 after the list |
| Story 2.1, FR-009 | the terminal wording is in the `Log` | C4 | writes the prompt wording for every run |
| Story 2.2, FR-005 | a run without `--yes` is refused | C10 | asks for `--yes` only when one record is named, or never |
| Story 2.2, FR-005 | the printed command has every name, in order, and `--yes` | C10 | prints the first name, or a `<slug>` placeholder |
| Story 2.2, FR-005 | nothing changes | C10 | prints the refusal and carries on |
| Contract, row 4 | it exits 1 | C10 | prints the command and exits 0 |
| R6 | the refusal comes before any record's problems | C10 | checks the records first |
| Story 2.3, FR-006 | `--yes` is optional after the prompt | C11 | requires `--yes` on every host |
| Story 2.3, FR-009 | the prompt wording is in the `Log`, without `--yes` | C11 | writes the terminal wording for every run |
| Story 2.3, FR-009 | the prompt wording is in the `Log`, with `--yes` | C11 | picks the wording from the flag rather than from the host |
| Data model, approval wording | at a terminal with Claude Code's variable set, `--yes` is still needed | C32 | looks for Claude Code's variable before the terminal |
| Data model, approval wording | at a terminal with Claude Code's variable set, the terminal wording is used | C32 | picks the wording from the variable |
| Story 2.4, FR-007 | no terminal and no host is refused with `--yes` | C18 | takes `--yes` as a person's approval |
| FR-007 | no terminal and no host is refused without `--yes` | C18 | treats every run with no terminal as approved at a prompt |
| Story 2.4 | nothing changes | C18 | prints the refusal and carries on |
| Plan, step 6 | a failing record's problems print before that refusal | C18 | makes the refusal before the checks |
| Story 2.5, FR-008 | `--agreed` fails as an unknown option at a terminal and under Claude Code | C13 | keeps the option and ignores it |
| Story 2.5, FR-008 | nothing changes | C13 | keeps the option as another way to say `--yes` |
| FR-009 | a drawing's fingerprint follows the wording | C25 | writes the wording and leaves the fingerprint out |
| FR-009, R8 | `doctor` still reads the fingerprint | C25 | changes the text between the wording and the fingerprint |
| FR-010 | every earlier `Log` line stays as written | C14 | rewrites older citations to the new wording |
| FR-011, edge case, related names | the files match two separate accepts, older record first | C9 | marks from the status the older record had before the run |
| FR-011, edge case, related names | the files match two separate accepts, newer record first | C9 | marks a proposed older record superseded |
| FR-011, edge case, older record named second | an amended one is refused | C26 | checks each record against the files alone |
| FR-011, edge case, older record named second | one with a changed drawing is refused | C26 | applies the earlier names only to a proposed or amended record |
| FR-011, edge case, older record named second | the dry run refuses it too | C26 | applies the earlier names only on the real run |
| Edge case, older record named second | the output says to name it first or leave it out | C26 | prints the usual refusal for a superseded record |
| Edge case, older record named second | nothing is accepted | C26 | finds the problem only when that record's turn to be written comes |
| Contract, older record named second | a proposed one is still accepted | C9 | marks every older record superseded in the in-memory copy |
| Story 3.1, FR-013 | a failed write stops the run | C5 | goes on to the third record |
| Story 3.1, FR-014 | a record whose replacement fails is unchanged | C5 | writes into the record's own file |
| Story 3.1, FR-013 | the partial count prints | C5 | counts the record that failed, or prints no count after a failure |
| Story 3.1, FR-013, data model, rule 2 | both lists print, in order, and together hold every name | C5 | leaves the failed record out of the outstanding list, or sorts either list |
| Story 3.1, FR-013 | it exits 1 | C5 | exits 0 after the summary |
| Contract, failure lines | the failure names the record | C5 | prints the system's error with no record name |
| Plan, failed write | a file moved away after its check ends the same way | C5 | reads the file again outside the part that handles errors |
| Plan, failed write | a file that can't be decoded just before its write ends the same way | C5 | handles only `OSError`, or reports every `ValueError` as a changed record |
| Contract, summary | an empty accepted list reads `none` | C33 | prints an empty line, or leaves the line out |
| Contract, summary | an empty outstanding list reads `none` | C34 | prints an empty line, or leaves the line out |
| Contract, summary | no command prints when nothing is outstanding | C34 | always prints the command, with no names in it |
| Story 3.2, FR-013, SC-004 | the printed command accepts the outstanding records | C6 | prints the original command, which refuses |
| Story 3.2, FR-014, SC-004 | each record ends with one new `accepted` line | C6 | accepts an accepted record again |
| Story 3.3 | the original command refuses and names the accepted record | C7 | skips a record that's already accepted and carries on |
| Story 3.3 | no file changes | C7 | accepts the outstanding records beside the refusal |
| R5 | a missing `--yes` prints a command that works for any name | C27 | joins the names with spaces and no quoting, or leaves out `--` |
| R5 | a failed write prints a command that works for any name | C27 | builds that command separately, with no quoting |
| Edge case, older record can't be marked | the run stops and lists the rest as outstanding | C23 | goes on to the next record |
| Edge case, older record can't be marked | the line to add by hand prints | C23 | prints only that the older record couldn't be marked |
| Edge case, older record can't be marked | the record counts as accepted | C23 | counts it as a failed write |
| Edge case, older record can't be marked | the rest stay unchanged | C23 | writes the next record before it stops |
| Contract, older record can't be marked | it exits 1 even when every record was accepted | C34 | exits 0 when the count is complete |
| Edge case, killed partway | no count prints | C38 | prints the summary from a `finally` block |
| Edge case, killed partway | each status shows whether the record was accepted | C38 | saves every record at the end of the run |
| R3 | an older record that can no longer be marked stops the write | C29 | uses the older record as it was before the run |
| R3 | the record that supersedes it is outstanding | C29 | accepts the record and then fails to mark the older one |
| R3 | a retired older record doesn't stop the write, and stays retired | C29 | refuses any older record that changed, or marks it superseded |
| R3 | a drawing sign-off passes its check whatever the older record's state | C43 | checks the older record for every kind of record |
| R3, plan, step 7 | a drawing sign-off is written whatever the older record's state | C43 | checks the older record before every write, though its own check skipped it |
| Plan, changed record | a proposed record's text, changed while the first is written, is refused | C30 | compares the text only with a copy read just before the write |
| Plan, changed record | a proposed record's drawing, changed while the first is written, is refused | C30 | takes the fingerprints just before the write rather than at the check |
| Plan, changed record | a drawing sign-off's text, changed while the first is written, is refused | C30 | compares only records that get an `accepted` line |
| Plan, changed record | a drawing sign-off's drawing, changed while the first is written, is refused | C30 | skips the drawing comparison for a record whose drawing is expected to differ |
| Plan, changed record | a proposed record's text, changed just before its write, is refused | C30 | doesn't pass `expect` to `accept` |
| Plan, changed record | a proposed record's drawing, changed just before its write, is refused | C30 | doesn't pass `expect_drawings` to `accept`, or `accept` ignores it |
| Plan, changed record | a drawing sign-off's text, changed just before its write, is refused | C30 | doesn't pass `expect` to `redraw` |
| Plan, changed record | a drawing sign-off's drawing, changed just before its write, is refused | C30 | doesn't pass `expect_drawings` to `redraw`, or `redraw` ignores it |
| Plan, changed record | a drawing removed just before the write is reported as a change | C30 | `accept` compares the fingerprints after its other checks |
| Plan, changed record | a drawing put back to the signed-off version just before the write is reported as a change | C30 | `redraw` compares the fingerprints after its other checks |
| Plan, changed record | the edit stays, and no `Log` line is added | C30 | writes the checked text back over the edit |
| Contract, failure lines | the output says the record changed | C30 | prints the line for a file that couldn't be written, or `agent-accept`'s message |
| Plan, changed record | the records accepted before it stay accepted | C30 | restores the earlier records when a later one fails |
| Plan, changed record | the run ends with the summary and exit 1 | C30 | exits from the refusal before the summary |
| Plan, changed record | a record with Windows line endings that didn't change is accepted | C31 | compares the file's own text with text read with its line endings converted |
| Story 4.1, FR-015 | the check reports on every named record | C15 | stops at the first failure |
| Story 4.1, contract | it exits 1 when the first record fails and the last one passes | C15 | returns the last record's result |
| Story 4.1, contract | it exits 1 when the last record fails | C15 | returns the first record's result |
| Contract | it exits 0 when every record passes | C15 | exits 1 whenever nothing was written |
| Story 4.1, FR-015 | it changes nothing | C15 | applies a passing record's result to its file |
| Story 4.2, FR-015 | the dry run prints the same output | C15 | builds the output separately for each command |
| FR-015, contract | neither needs a terminal or a host that asks | C15 | refuses a dry run with no terminal |
| FR-015 | neither needs `--yes` at a terminal | C15 | makes the missing `--yes` refusal before it looks at `--dry-run` |
| Plan, step 1 | neither needs the `ask` rules | C15 | checks the settings before it looks at `--dry-run` |
| Contract, dry run | neither `Nothing was accepted.` nor a count prints | C15 | ends every run the way the accept ends |
| R2 | the dry run and the real run agree about a record named before its successor | C28 | checks the successor against the files alone |
| R2 | both name the same successor for a shared older record | C28 | changes the older record's status in the copy without adding its `superseded` line |
| FR-016 | `agent-accept` keeps its refusals | C16 | skips a check only the agent's accept makes |
| FR-016 | its output and exit codes don't change when it accepts | C35 | prints a count for `agent-accept` |
| FR-016 | its output and exit codes don't change when it refuses | C35 | prints `Nothing was accepted.` for `agent-accept` |
| FR-016 | it takes one record | C36 | gives `agent-accept` the same list of names |
| FR-016 | the guard lets the new form reach the prompt | C17 | allows only one name after the command |
| FR-016 | the guard refuses the new form in auto mode | C17 | lets a command with `--yes` through in every mode |
| FR-016, R7 | the guard still reads `--agreed` | C37 | drops the flag from the guard's list |
| Plan, step 1 | a missing protection is still refused | C39 | drops the settings check from the accept |
| FR-017 | the listing gives the new form | C12 | keeps `--agreed` in the listing's last line |
| FR-017 | `doctor`'s line gives a command that works | C20 | keeps `--agreed` in the line, or puts `--yes` after `--` |
| FR-017 | the skill and its template give the new form | C21 | updates one of the two files |
| FR-017 | the help and the reference page give the new form | C22 | leaves `--agreed` in either one |
| Testing policy | the installed skill's closing lines work | C22 | gives a command the option parser refuses |
| SC-001, SC-005 | Claude Code asks once, and shows every name | C19 | puts several names behind a new command or option order that the `ask` rule doesn't match |
| SC-002 | accepting needs no typed explanation, in either setting | C4, C11 | still asks where the user agreed |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C17 |
| P2 silence reads as success | C5: a run that stops early gives a partial count and exits 1. C38: a killed run prints no count |
| P3 presence or a count stands in for the condition | C1, C5: each test reads the record files as well as the count |
| P4 two components compute the same fact and disagree | C28 for the dry run and the accept, C15 for the dry run and `check-accept`, and C20 for the command `doctor` prints |
| P5 a gate trusts an input the gated actor can change | C18: an agent can type `--yes`, so `--yes` alone must not stand in for the terminal or the prompt. C30: an agent can edit a record after its check, so the accept compares it again |
| P6 a fallback inherits state that belongs to something else | C29: the older record is read again before each write, not taken from before the run |
| P7 a shipped step can't be invoked by the agent told to run it | C19, C22 |
| P8 a second host behaves like the first | C11, C18, and the existing Codex and Bob Shell cases in tests/test_prompted.py |
| P9 install leaves state behind across versions | no: the change installs no new file or rule, and the `ask` rule's text stays the same |
| P10 a hand-edited or wrongly typed value crashes | C2, C40: an unknown name prints a message beside the other record's problems. C41: a blank name from an unset shell variable is refused. C5: a file saved with bytes that aren't UTF-8 ends the run with the summary |
| P11 a skill's instructions contradict the code | C21, C22 |

## Escalations

None.

## Assumptions

- A test can make one write fail by making `os.replace` raise for one record's file, as `tests/test_io.py` does. The write itself still runs, so the test also shows that the record is left whole.
- A test can change a file after every check has passed by making the edit inside a wrapper around the first record's write. For an edit just before a record's own write, it makes the edit inside a wrapper around `accept` or `redraw`. The edit then lands after the command's comparison and before the one those functions make. Wrapping the function that reads the record's lines would be too late for a drawing, since the fingerprints are compared first.
- The existing accept tests move from `--agreed "<text>"` to `--yes` without changing what each one checks, except where a case above says so. C4, C10, and C42 name the ones whose expected output changes because of the count, the missing `--yes` refusal, or `Nothing was accepted.` The tests about a blank, placeholder, multi-line, or flag-shaped citation go away with the option, since there's no citation left to check.
- `docs/architecture/prompt-approves-person-commands.md` has no row under `Inputs`, since this branch edits it and the user's accept adds a `Log` line to it. O11 to O13 and O18 show its rules. If its `Decision` changes before the accept, this plan has to be refined.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` was committed failing before its code.
- Each row of `Promised outcomes` has an assertion in the test its case names, and a reviewer can point to it.
- For the rows checked by C5, C15, C30, C41, and C43, the author made the named defect once (using `wfctl fault run`) and saw the case fail. Those rows cover the paths where the reviews kept finding gaps. The results are recorded under `Implementation`.
- C19 and C22 have run, and their results are recorded under `Implementation`.
- `wfctl verify` passes on the final commit.

## Assessment

Verdict: gaps

- TR-026 (MAJOR) No case shows that `agent-accept` still refuses when the guard hook or an `ask` rule is missing.
- TR-027 (MAJOR) No case saves a named record with bytes that aren't UTF-8 while the first record is written, so only the second of the two later reads is covered.
- TR-028 (MINOR) Three `Promised outcomes` rows, for C5, C6, and C38, name a defect their case wouldn't detect.
- TR-029 (MINOR) Two results in the contract, which C22 and C29 check, have no `Promised outcomes` row.

Reviewed: test-plan.md (planned part) 9b947a1dd5f62eaf9baccebfd86dc19512316cc1 on 2026-12-16T10:27Z

## Open clarifications

None.

## Implementation

Coverage: branch, `pytest --cov --cov-branch` on the twelve test files below, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_arch_accept_many.py::test_every_named_record_is_accepted_in_the_order_named | failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 0`; passes at fc5832f4 |
| C2 | tests/test_arch_accept_many.py::test_one_failing_record_accepts_none_of_them | failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 1`; passes at fc5832f4 |
| C3 | tests/test_arch_accept_many.py::test_every_failing_record_prints_its_problem_in_one_run | failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 1`; passes at fc5832f4 |
| C4 | tests/test_arch_accept.py::test_the_success_line_quotes_the_log_entry_it_wrote and ::test_a_revision_with_no_supersedes_writes_only_its_own_two_lines | reused, changed for O4 and O11: `--agreed` became `--yes`, and the count is now the last line. Failed at 4640d08a: `No such option: --yes`, with `assert 2 == 0`. Failed at 1e309fea: no `1 of 1 accepted`; passes at fc5832f4 |
| C5 | tests/test_arch_accept_many.py::test_a_failed_write_says_what_was_accepted_and_what_was_not | failed at b4599fe0: no `1 of 3 accepted` in the output. Changed after the code review to expect the reason under the first line, and failed at 01484780: no `disk full`; passes at fc5832f4 |
| C6 | tests/test_arch_accept_many.py::test_the_printed_command_accepts_the_outstanding_records | failed at b4599fe0: `assert ['arch', 'accept', 'again.'] == [...]`, since the output named no command for the rest; passes at fc5832f4 |
| C7 | tests/test_arch_accept_many.py::test_running_the_original_command_again_changes_nothing | failed before afccdb9d, whose code already did this, so it passed when it was committed in b4599fe0. Run F70 replays it against the code before afccdb9d: `assert 2 == 1`; passes at fc5832f4 |
| C8 | tests/test_arch_accept_many.py::test_a_name_given_twice_counts_once_at_its_first_position | failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 0`; passes at fc5832f4 |
| C9 | tests/test_arch_accept_many.py::test_a_record_and_its_successor_end_as_two_separate_accepts_would | failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 0`; passes at fc5832f4 |
| C10 | tests/test_arch_accept.py::test_without_yes_the_refusal_prints_the_command_for_every_record_named | reused, changed for O10: a missing citation became a missing `--yes`, with several names. Failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 1`; passes at fc5832f4 |
| C11 | tests/test_arch_accept.py::test_with_no_terminal_under_claude_code_the_accept_writes_its_log_line | reused, changed for O12: its rows are now with and without `--yes`. Failed at 4640d08a: `No such option: --yes`, with `assert 2 == 0` on the `--yes` row. Failed at 1e309fea: no `1 of 1 accepted`; passes at fc5832f4 |
| C12 | tests/test_arch_accept.py::test_naming_no_record_lists_what_could_be_accepted | reused, changed for O13 and O21: the last line names `--yes`. Failed at 4640d08a: the listing ended with `--agreed`; passes at fc5832f4 |
| C13 | tests/test_arch_accept.py::test_the_removed_citation_option_is_refused_and_accepts_nothing | failed at 4640d08a: `assert 0 == 2`, since `--agreed` was still accepted; passes at fc5832f4 |
| C14 | tests/test_arch_accept.py::test_accepting_an_amended_record_writes_a_new_accepted_line | reused, changed for O15: it starts from an older citation and compares every earlier line. Failed at 4640d08a: `No such option: --yes`, with `assert 2 == 0`; passes at fc5832f4 |
| C15 | tests/test_arch_accept_many.py::test_checking_several_records_reports_on_each_and_accepts_none | failed before afccdb9d, whose code already did this, so it passed when it was committed in b4599fe0. Run F70 replays it against the code before afccdb9d: `assert 2 == 1`; passes at fc5832f4 |
| C16 | tests/test_arch_agent_accept.py, the whole file | reused. Its citation test is gone with `--agreed`, and its listing test also checks that no `--yes` shows. Can't fail before: the agent's command keeps its behavior; passes at fc5832f4 |
| C17 | tests/test_review_gate.py::test_several_names_and_yes_reach_the_prompt_only_in_a_mode_that_asks | can't fail before: the guard's behavior doesn't change; passes at fc5832f4 |
| C18 | tests/test_arch_accept.py::test_with_no_terminal_and_no_claude_code_the_accept_still_refuses and ::test_with_no_terminal_a_failing_record_prints_its_problem_first | reused, changed for O19: it runs with and without `--yes`. Failed at 4640d08a: no `needs a person` in the output. The failing record's test failed at 1e309fea: no `Nothing was accepted.`; passes at fc5832f4 |
| C19 | walkthrough | passes: ran on 2026-12-16 in a Claude Code session in accept-edits mode, with wfctl installed from this branch at fc5832f4. The maintainer saw the prompt and confirmed that it listed both made-up names. An earlier run the same day doesn't count, since they missed its prompt |
| C20 | tests/test_arch_drawing_fingerprint.py::test_the_command_the_warning_prints_signs_off_the_drawing | failed at 4640d08a: the line printed `--agreed`; passes at fc5832f4 |
| C21 | tests/test_testing_strategy_skill.py::test_every_accept_command_the_skill_prints_works_at_a_terminal | reused, changed for O21: `--agreed` became `--yes`. Failed at 4640d08a: the skill printed `--agreed`; passes at fc5832f4 |
| C22 | walkthrough | ran at 77477ba1, except its last part. No installed skill names `--agreed`, and neither does the help, which shows `--yes`. `docs/reference.md` names it in the guard's section and in one sentence saying the option is gone, which the case didn't expect. The page shows the new command, both `Log` wordings, and the output after a failed write. The last part ran on 2026-12-16 in a live session: the skill's command, with the made-up name `made-up-policy`, was refused because no record has that name |
| C23 | tests/test_arch_accept_many.py::test_an_older_record_that_cant_be_marked_stops_the_run | failed at b4599fe0: no `1 of 2 accepted` in the output; passes at fc5832f4 |
| C24 | tests/test_arch_accept_many.py::test_each_kind_of_record_gets_its_own_log_line_in_one_run | failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 0`; passes at fc5832f4 |
| C25 | tests/test_arch_drawing_fingerprint.py::test_the_accepted_line_ends_with_the_svgs_link_and_fingerprint and ::test_accepting_a_changed_record_appends_a_redrawn_line_and_clears_the_warning | reused, changed for O24: `--agreed` became `--yes`. Failed at 4640d08a: `No such option: --yes`, with `assert 2 == 0`; passes at fc5832f4 |
| C26 | tests/test_arch_accept_many.py::test_an_accepted_record_named_after_its_successor_is_refused | failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 1`; passes at fc5832f4 |
| C27 | tests/test_arch_accept_many.py::test_a_printed_command_works_for_any_record_name | the failed write's row failed at b4599fe0: no `0 of 2 accepted`. The row without `--yes` failed before afccdb9d, whose code already did this, so it passed when it was committed in b4599fe0. Run F70 replays it against the code before afccdb9d: no `✗ Add --yes to accept:` line for both names; passes at fc5832f4 |
| C28 | tests/test_arch_accept_many.py::test_the_dry_run_says_what_the_accept_will_do_to_the_older_record | failed before afccdb9d, whose code already did this, so it passed when it was committed in b4599fe0. Run F70 replays it against the code before afccdb9d: `Got unexpected extra argument`, with `assert 2 == 0`; passes at fc5832f4 |
| C29 | tests/test_arch_accept_many.py::test_an_older_record_that_changed_during_the_run_is_read_again | the row that loses its `Log` failed at b4599fe0: no `1 of 2 accepted`. The retired row failed before afccdb9d, whose code already did this, so it passed when it was committed in b4599fe0. Run F70 replays it against the code before afccdb9d: the older record's text wasn't the changed text, since the run wrote nothing; passes at fc5832f4 |
| C30 | tests/test_arch_accept_many.py::test_a_record_that_changed_after_its_check_is_not_accepted | failed at b4599fe0. Eight rows accepted the changed record and exited 0. The two rows that remove or put back a drawing refused, with no `1 of 3 accepted`; passes at fc5832f4 |
| C31 | tests/test_arch_accept_many.py::test_a_record_with_windows_line_endings_is_accepted | failed before afccdb9d, whose code already did this, so it passed when it was committed in b4599fe0. Run F70 replays it against the code before afccdb9d: no `1 of 1 accepted`; passes at fc5832f4 |
| C32 | tests/test_arch_accept.py::test_at_a_terminal_yes_is_still_required | reused, changed for O31: it leaves out `--yes` rather than the citation. Failed at 4640d08a: the output said `--agreed is required`, not `✗ Add --yes to accept:`; passes at fc5832f4 |
| C33 | tests/test_arch_accept_many.py::test_a_first_write_that_fails_lists_no_accepted_record | failed at b4599fe0: no `0 of 2 accepted` in the output. Changed with C5, and failed at 01484780: no `disk full`; passes at fc5832f4 |
| C34 | tests/test_arch_accept_many.py::test_a_full_count_still_fails_when_an_older_record_cant_be_marked | failed at b4599fe0: no `2 of 2 accepted` in the output; passes at fc5832f4 |
| C35 | tests/test_arch_agent_accept.py::test_a_successful_agent_accept_prints_these_two_lines_and_no_more and ::test_a_refused_agent_accept_prints_the_problem_and_no_more | can't fail before: the agent's command keeps its output; passes at fc5832f4 |
| C36 | tests/test_arch_agent_accept.py::test_the_agents_accept_still_takes_one_record | can't fail before: the agent's command already took one name; passes at fc5832f4 |
| C37 | tests/test_review_gate.py, its `--agreed` rows | reused, unchanged; passes at fc5832f4 |
| C38 | tests/test_arch_accept_many.py::test_an_interrupt_partway_prints_no_count | failed before afccdb9d, whose code already did this, so it passed when it was committed in b4599fe0. Run F70 replays it against the code before afccdb9d: `assert 2 == 130`; passes at fc5832f4 |
| C39 | tests/test_prompted_needs_ask_rule.py::test_each_command_refuses_under_claude_code_without_the_protections | reused, with `--yes` in place of `--agreed` and the same expectation; passes at fc5832f4 |
| C40 | tests/test_arch_accept_many.py::test_several_unknown_names_print_the_listing_once | failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 1`; passes at fc5832f4 |
| C41 | tests/test_arch_accept_many.py::test_a_blank_name_beside_a_valid_one_accepts_nothing | failed at 1e309fea: `Got unexpected extra argument`, with `assert 2 == 1`; passes at fc5832f4 |
| C42 | tests/test_arch_accept_dry_run.py, the four tests the case names | reused, changed for O2: the real run ends with `Nothing was accepted.` Failed at 1e309fea: that line was missing; passes at fc5832f4 |
| C43 | tests/test_arch_accept_many.py::test_a_drawing_sign_off_ignores_a_missing_older_record | failed before afccdb9d, whose code already did this, so it passed when it was committed in b4599fe0. Run F70 replays it against the code before afccdb9d: no `1 of 1 accepted`; passes at fc5832f4 |
| C44 | tests/test_prompted_needs_ask_rule.py, a row for `agent-accept`, for O17 and O35 | can't fail before: the plan review asked for it (TR-026), and the agent's command already made the check; passes at fc5832f4 |
| C45 | tests/test_arch_accept_many.py::test_a_failed_write_says_what_was_accepted_and_what_was_not[undecodable], for O5 | failed at b4599fe0: no `1 of 3 accepted` in the output. The plan review asked for it (TR-027); passes at fc5832f4 |
| C46 | tests/test_arch_agent_accept.py::test_an_unknown_name_gets_the_agents_own_help, for O17 | can't fail before: the gap analysis added it after the code was committed (G1); passes at fc5832f4 |
| C47 | tests/test_arch_accept_many.py::test_a_retired_older_record_reads_the_same_to_both_of_its_successors, for O27 | can't fail before: mutation testing added it after the code was committed (F34). F69 shows it fails with the defect; passes at fc5832f4 |
| C48 | tests/test_arch_agent_accept.py::test_a_testing_policy_is_refused_as_one_even_when_the_trunk_is_unknown, for O17 | can't fail before: the agent's command keeps this behavior. Mutation testing added it (F74). F100 shows it fails with the defect; passes at fc5832f4 |
| C49 | tests/test_arch_accept_many.py::test_the_older_records_path_prints_as_it_is, for O22 | failed at 01484780: the output had `docs/\\[wip]/old.md`. The code review asked for it. The system-error case came from the second review, and failed at 8c7475d3: the output had the temporary file's path; passes at fc5832f4 |
| C50 | tests/test_amendment_skill.py::test_opening_a_change_accepts_every_agreed_record_with_one_command, for O21 | failed at 01484780: the skill still ran the accept once for each record. The code review asked for it; passes at fc5832f4 |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/cli.py, `_agent_accept_record`, the branch where no record has the name | supplemental case C46 |

The analysis ran again at 61537a7c, and at dfbf099a and fc5832f4 after the code review's fixes. It found no other uncovered branch in the changed lines.

contracts/cli.md changed after the plan was reviewed. The code review asked for the reason a write failed, so the contract now shows that line, and its row in `Inputs` no longer matches. The user had ruled out another plan review, so the reviewed part of this plan stays as it was.

With coverage on, two timing tests in tests/test_review_gate.py fail: test_a_long_case_substitution_is_read_in_linear_time and test_many_names_with_no_accept_are_read_in_linear_time. Coverage slows the guard past their two-second limit. Both pass without it, and this branch doesn't change the guard.

### Mutation testing

`wfctl fault run` applied each defect to a copy of the commit and never to the worktree. It ran 110 times: 100 runs were caught, and 10 survived. Two more runs, F70 and F101, aren't defects. They put back the code before afccdb9d and before c5b3aad2, to check how the cases above fail on it.

| Survivor | Defect | Ran at | What came of it |
| --- | --- | --- | --- |
| F1 | agent-accept skips the settings check | 5aa59aed | Closed by C44. F4 is the same defect, and C44 caught it at f2235c7f. F75 caught it again at 0ea11321 |
| F3 | the first read handles only `OSError` | 5aa59aed | Closed by C45. `first-read-only-oserror` is the same defect on the finished code, and C45 caught it |
| F34 | older-always-marked | 4528d2d9 | Closed by C47. F69 is the same defect, and C47 caught it |
| F73 | agent-passes-drawings | 0ea11321 | No test. Passing the drawings to the agent's write is the fix #925 asks for, so a test that refused it would lock in a known gap. The user kept `agent-accept` unchanged in #756 |
| F74 | agent-policy-not-checked | 0ea11321 | Closed by C48. F100 is the same defect, and C48 caught it |
| F79 | dry-drops-placement-note | 0ea11321 | Already covered. tests/test_arch_records.py owns the note and wasn't in this run. F98 caught it there |
| F82 | kind-refusals-ignored | 0ea11321 | Already covered. tests/test_arch_diagram_kinds.py owns these refusals and wasn't in this run. F95 caught it there |
| F94 | write-drops-placement-note | 0ea11321 | Already covered, as for F79. F99 caught it in tests/test_arch_records.py |
| F96 | dry-drops-placement-note | 0ea11321 | The wrong test files again. F98 caught it in tests/test_arch_records.py |
| F97 | write-drops-placement-note | 0ea11321 | The wrong test files again. F99 caught it in tests/test_arch_records.py |

Each caught run names the first test that failed:

| Run | Defect | Ran at | Caught by |
| --- | --- | --- | --- |
| F2 | nobody-checks-settings | 5aa59aed | test_prompted_needs_ask_rule::test_each_command_refuses_under_claude_code_without_the_protections[args2], and 1 more |
| F4 | agent-skips-settings-check | f2235c7f | test_prompted_needs_ask_rule::test_each_command_refuses_under_claude_code_without_the_protections[args3], and 1 more |
| F5 | accept-compares-drawings-last | 4528d2d9 | test_arch_accept_many::test_a_record_that_changed_after_its_check_is_not_accepted[proposed-drawing-removed-just-before] |
| F6 | accept-ignores-drawings | 4528d2d9 | test_arch_accept_many::test_a_record_that_changed_after_its_check_is_not_accepted[proposed-drawing-just-before], and 1 more |
| F7 | blanks-dropped | 4528d2d9 | test_arch_accept_many::test_a_blank_name_beside_a_valid_one_accepts_nothing[first], and 1 more |
| F8 | command-always | 4528d2d9 | test_arch_accept_many::test_a_full_count_still_fails_when_an_older_record_cant_be_marked |
| F9 | command-names-all | 4528d2d9 | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[replace-fails], and 16 more |
| F10 | copy-not-updated | 4528d2d9 | test_arch_accept_many::test_the_dry_run_says_what_the_accept_will_do_to_the_older_record[older-named-first], and 1 more |
| F11 | copy-without-log-line | 4528d2d9 | test_arch_accept_many::test_the_dry_run_says_what_the_accept_will_do_to_the_older_record[shared-older] |
| F12 | dash-name-no-separator | 4528d2d9 | test_arch_accept_many::test_a_printed_command_works_for_any_record_name[no-yes], and 1 more |
| F13 | drawing-change-is-valueerror | 4528d2d9 | test_arch_accept_many::test_a_record_that_changed_after_its_check_is_not_accepted[proposed-drawing-just-before], and 3 more |
| F14 | drawing-checks-older | 4528d2d9 | test_arch_accept_many::test_a_drawing_sign_off_ignores_a_missing_older_record |
| F15 | dry-run-checks-settings | 4528d2d9 | test_arch_accept_many::test_checking_several_records_reports_on_each_and_accepts_none[broken-last-terminal-without-ask-rules], and 2 more |
| F16 | dry-run-needs-person | 4528d2d9 | test_arch_accept_many::test_a_drawing_sign_off_ignores_a_missing_older_record, and 4 more |
| F17 | dry-run-needs-yes | 4528d2d9 | test_arch_accept_many::test_an_accepted_record_named_after_its_successor_is_refused[amended], and 9 more |
| F18 | empty-list-blank | 4528d2d9 | test_arch_accept_many::test_a_first_write_that_fails_lists_no_accepted_record |
| F19 | empty-outstanding-blank | 4528d2d9 | test_arch_accept_many::test_a_full_count_still_fails_when_an_older_record_cant_be_marked |
| F20 | every-valueerror-changed | 4528d2d9 | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[undecodable-late] |
| F21 | failed-one-counted | 4528d2d9 | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[replace-fails], and 18 more |
| F22 | failed-write-leaves-log | 4528d2d9 | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[replace-fails], and 4 more |
| F23 | failures-skipped | 4528d2d9 | test_arch_accept_many::test_one_failing_record_accepts_none_of_them[no-drawing-first], and 12 more |
| F24 | first-name-only | 4528d2d9 | test_arch_accept_many::test_every_named_record_is_accepted_in_the_order_named, and 44 more |
| F25 | first-read-only-oserror | 4528d2d9 | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[undecodable] |
| F26 | full-count-exits-0 | 4528d2d9 | test_arch_accept_many::test_a_full_count_still_fails_when_an_older_record_cant_be_marked |
| F27 | goes-on-after-failure | 4528d2d9 | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[replace-fails], and 20 more |
| F28 | interrupt-caught | 4528d2d9 | test_arch_accept_many::test_an_interrupt_partway_prints_no_count |
| F29 | last-repeat-kept | 4528d2d9 | test_arch_accept_many::test_a_name_given_twice_counts_once_at_its_first_position |
| F30 | line-endings-not-folded | 4528d2d9 | test_arch_accept_many::test_a_record_with_windows_line_endings_is_accepted |
| F31 | listing-per-name | 4528d2d9 | test_arch_accept_many::test_several_unknown_names_print_the_listing_once |
| F32 | loaded-order | 4528d2d9 | test_arch_accept_many::test_every_named_record_is_accepted_in_the_order_named, and 27 more |
| F33 | names-unquoted | 4528d2d9 | test_arch_accept_many::test_a_printed_command_works_for_any_record_name[no-yes], and 1 more |
| F35 | older-not-reread | 4528d2d9 | test_arch_accept_many::test_an_older_record_that_changed_during_the_run_is_read_again[lost-its-log], and 1 more |
| F36 | older-refusal-ignored | 4528d2d9 | test_arch_accept_many::test_an_older_record_that_changed_during_the_run_is_read_again[lost-its-log] |
| F37 | record-changed-is-valueerror | 4528d2d9 | test_arch_accept_many::test_a_record_that_changed_after_its_check_is_not_accepted[proposed-text-just-before], and 1 more |
| F38 | redraw-compares-drawings-last | 4528d2d9 | test_arch_accept_many::test_a_record_that_changed_after_its_check_is_not_accepted[redrawn-drawing-put-back-just-before] |
| F39 | redraw-ignores-drawings | 4528d2d9 | test_arch_accept_many::test_a_record_that_changed_after_its_check_is_not_accepted[redrawn-drawing-just-before], and 1 more |
| F40 | repeats-kept | 4528d2d9 | test_arch_accept_many::test_a_name_given_twice_counts_once_at_its_first_position |
| F41 | sentence-missing | 4528d2d9 | test_arch_accept_many::test_one_failing_record_accepts_none_of_them[no-drawing-first], and 10 more |
| F42 | sentence-on-dry-run | 4528d2d9 | test_arch_accept_many::test_an_accepted_record_named_after_its_successor_is_refused[amended], and 7 more |
| F43 | stop-at-first-failure | 4528d2d9 | test_arch_accept_many::test_every_failing_record_prints_its_problem_in_one_run, and 3 more |
| F44 | text-not-compared | 4528d2d9 | test_arch_accept_many::test_a_record_that_changed_after_its_check_is_not_accepted[proposed-text-during], and 1 more |
| F45 | unmarked-not-counted | 4528d2d9 | test_arch_accept_many::test_an_older_record_that_cant_be_marked_stops_the_run, and 1 more |
| F46 | waiting-ignored | 4528d2d9 | test_arch_accept_many::test_an_accepted_record_named_after_its_successor_is_refused[amended], and 1 more |
| F47 | waiting-only-amended | 4528d2d9 | test_arch_accept_many::test_an_accepted_record_named_after_its_successor_is_refused[redrawn] |
| F48 | write-drawings-unchecked | 4528d2d9 | test_arch_accept_many::test_a_record_that_changed_after_its_check_is_not_accepted[proposed-drawing-just-before], and 3 more |
| F49 | write-oserror-escapes | 4528d2d9 | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[replace-fails], and 3 more |
| F50 | write-text-unchecked | 4528d2d9 | test_arch_accept_many::test_a_record_that_changed_after_its_check_is_not_accepted[proposed-text-just-before], and 1 more |
| F51 | count-missing | 4528d2d9 | test_arch_accept::test_the_success_line_quotes_the_log_entry_it_wrote, and 3 more |
| F52 | no-names-accepts-all | 4528d2d9 | test_arch_accept::test_naming_no_record_lists_what_could_be_accepted[yes] |
| F53 | no-person-allowed | 4528d2d9 | test_arch_accept::test_accept_without_a_terminal_refuses_before_writing[False], and 4 more |
| F54 | variable-before-terminal | 4528d2d9 | test_arch_accept::test_at_a_terminal_yes_is_still_required[claudecode-set] |
| F55 | wording-from-flag | 4528d2d9 | test_arch_accept::test_with_no_terminal_under_claude_code_the_accept_writes_its_log_line[yes] |
| F56 | wording-from-variable | 4528d2d9 | test_arch_accept::test_at_a_terminal_yes_is_still_required[claudecode-set] |
| F57 | yes-after-checks | 4528d2d9 | test_arch_accept::test_a_slug_resembling_nothing_falls_back_to_the_listing, and 1 more |
| F58 | yes-asked-everywhere | 4528d2d9 | test_arch_accept::test_with_no_terminal_under_claude_code_the_accept_writes_its_log_line[bare], and 2 more |
| F59 | yes-asked-for-one-only | 4528d2d9 | test_arch_accept::test_without_yes_the_refusal_prints_the_command_for_every_record_named |
| F60 | yes-counts-as-person | 4528d2d9 | test_arch_accept::test_accept_without_a_terminal_refuses_before_writing[False], and 2 more |
| F61 | sentence-for-many-only | 4528d2d9 | test_arch_accept_dry_run::test_a_dry_run_lists_every_blocker_in_order_and_exits_1, and 7 more |
| F62 | agent-drawing-not-compared | 4528d2d9 | test_arch_agent_accept::test_a_drawing_changed_after_the_checks_isnt_signed_off |
| F63 | agent-failure-exits-0 | 4528d2d9 | test_arch_agent_accept::test_a_record_changed_after_the_checks_isnt_accepted, and 4 more |
| F64 | agent-failure-silent | 4528d2d9 | test_arch_agent_accept::test_a_record_changed_after_the_checks_isnt_accepted, and 4 more |
| F65 | agent-lists-as-user | 4528d2d9 | test_arch_agent_accept::test_an_unknown_name_gets_the_agents_own_help[unlike-any] |
| F66 | agent-prints-sentence | 4528d2d9 | test_arch_agent_accept::test_a_refused_agent_accept_prints_the_problem_and_no_more |
| F67 | doctor-dash-order | 4528d2d9 | test_arch_drawing_fingerprint::test_the_warning_quotes_a_slug_a_person_would_paste, and 3 more |
| F68 | fingerprint-left-out | 4528d2d9 | test_arch_drawing_fingerprint::test_the_accepted_line_ends_with_the_svgs_link_and_fingerprint, and 1 more |
| F69 | older-always-marked | 0ea11321 | test_arch_accept_many::test_a_retired_older_record_reads_the_same_to_both_of_its_successors |
| F71 | agent-blockers-ignored | 0ea11321 | test_arch_agent_accept::test_a_branch_record_with_a_threat_model_refuses[## Threat model], and 5 more |
| F72 | agent-grant-not-checked | 0ea11321 | test_arch_agent_accept::test_auto_approve_off_refuses, and 5 more |
| F75 | agent-settings-not-checked | 0ea11321 | test_prompted_needs_ask_rule::test_each_command_refuses_under_claude_code_without_the_protections[args3], and 1 more |
| F76 | agent-trunk-not-checked | 0ea11321 | test_arch_agent_accept::test_a_proposed_record_from_the_trunk_refuses, and 10 more |
| F77 | agent-unknown-name-no-listing | 0ea11321 | test_arch_agent_accept::test_an_unknown_name_gets_the_agents_own_help[unlike-any] |
| F78 | close-names-not-suggested | 0ea11321 | test_arch_accept::test_a_near_miss_slug_suggests_the_record_it_resembles, and 3 more |
| F80 | dry-left-alone-not-said | 0ea11321 | test_arch_accept_dry_run::test_a_dry_run_says_why_a_predecessor_that_is_not_accepted_stays, and 3 more |
| F81 | dry-mark-not-said | 0ea11321 | test_arch_accept_dry_run::test_a_dry_run_says_the_predecessor_would_be_marked_and_writes_nothing, and 2 more |
| F83 | left-alone-not-said | 0ea11321 | test_arch_accept::test_a_predecessor_that_is_not_accepted_stays_as_it_is[proposed-- 2026-03-14  proposed    \u2014 x-old is proposed, so it stays as it is.], and 7 more |
| F84 | listing-shows-all | 0ea11321 | test_arch_accept::test_naming_no_record_lists_what_could_be_accepted[bare], and 6 more |
| F85 | older-failure-is-done | 0ea11321 | test_arch_accept::test_a_mark_that_fails_keeps_the_acceptance_and_prints_the_line_to_add[oserror], and 3 more |
| F86 | older-not-marked | 0ea11321 | test_arch_accept::test_accepting_a_revision_marks_the_accepted_record_it_supersedes, and 9 more |
| F87 | older-oserror-escapes | 0ea11321 | test_arch_accept::test_a_mark_that_fails_keeps_the_acceptance_and_prints_the_line_to_add[oserror], and 2 more |
| F88 | older-refusal-not-checked | 0ea11321 | test_arch_accept::test_the_revisions_own_blocker_prints_before_the_supersedes_refusal, and 1 more |
| F89 | older-valueerror-escapes | 0ea11321 | test_arch_accept::test_a_mark_that_fails_keeps_the_acceptance_and_prints_the_line_to_add[valueerror] |
| F90 | record-blockers-ignored | 0ea11321 | test_arch_accept::test_a_record_with_no_log_section_gets_a_sentence_not_a_traceback, and 26 more |
| F91 | redraw-checks-older | 0ea11321 | test_arch_accept::test_a_redraw_of_the_revision_leaves_the_predecessor_alone, and 1 more |
| F92 | status-not-checked | 0ea11321 | test_arch_accept::test_accepting_twice_refuses_and_names_when_the_first_one_happened, and 15 more |
| F93 | user-settings-not-checked | 0ea11321 | test_prompted_needs_ask_rule::test_each_command_refuses_under_claude_code_without_the_protections[args2], and 1 more |
| F95 | kind-refusals-ignored | 0ea11321 | test_arch_diagram_kinds::test_a_missing_drawing_is_refused_with_the_kind_and_the_fix, and 5 more |
| F98 | dry-drops-placement-note | 0ea11321 | test_arch_records::test_a_record_with_markers_that_passes_prints_the_placement_note[check-accept], and 1 more |
| F99 | write-drops-placement-note | 0ea11321 | test_arch_records::test_a_record_with_markers_that_passes_prints_the_placement_note[accept] |
| F100 | agent-policy-not-checked | 61537a7c | test_arch_agent_accept::test_a_testing_policy_is_refused_as_one_even_when_the_trunk_is_unknown |
| F102 | agent-prints-cause | dfbf099a | test_arch_agent_accept::test_a_record_moved_before_the_reread_refuses, and 1 more |
| F103 | cause-carries-path | dfbf099a | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[moved-away] |
| F104 | cause-needs-strerror | dfbf099a | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[replace-fails], and 1 more |
| F105 | older-path-escaped-twice | dfbf099a | test_arch_accept_many::test_the_older_records_path_prints_as_it_is |
| F106 | read-cause-dropped | dfbf099a | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[moved-away], and 1 more |
| F107 | refusal-detail-dropped | dfbf099a | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[undecodable-late] |
| F108 | write-cause-dropped | dfbf099a | test_arch_accept_many::test_a_failed_write_says_what_was_accepted_and_what_was_not[replace-fails], and 1 more |
| F109 | older-escaped-twice | fc5832f4 | test_arch_accept_many::test_the_older_records_path_prints_as_it_is[refusal], and 1 more |
| F110 | older-path-dropped | fc5832f4 | test_arch_accept_many::test_the_older_records_path_prints_as_it_is[system-error] |
| F111 | older-raw-error | fc5832f4 | test_arch_accept_many::test_the_older_records_path_prints_as_it_is[system-error] |
| F112 | older-refusal-absolute-path | fc5832f4 | test_arch_accept_many::test_the_older_records_path_prints_as_it_is[refusal] |
