# Test plan: Say that a path is an exact name, and rename the generated file

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 658fd25fecad6457807a7154da532b823a7e06a8 |
| issue #1504 | 12493fce6b90dcc0d83539c9a92b42ec28b6697c |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/developer-confirms-profile-guidance.md | 1f376b69828200edb95ec1208cd9acdd9ebea4e9 |

## Policy

`docs/architecture/testing-policy.md` applies. An agent follows `history_analysis/SKILL.md`, so the change affects agents and claims no exemption. Each case marked `yes` below is committed failing before the page changes.

`history_analysis/` is outside `wfctl/agents/`, so no install step applies. The author still follows the page by hand (C6), since the tests can't show that it reads well.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1500, AC1 | Item 2 under the reading commands says that a path is an exact name, that a pattern finds nothing and gives no error, and that `--name-only` lists the names | walkthrough | planned | C6 |
| O2 | issue #1500, AC1 and Decisions | What item 2 says is true of the page's own commands: a pattern prints nothing and exits 0 when matching files exist, and `--name-only` lists the names, including a deleted file's, which then select the file. With `-m`, as the page says to add, that includes a file that a merge dropped, so an empty answer means that the file was never in the history | integration | planned | C1 |
| O3 | issue #1500, AC2 | With `GIT_GLOB_PATHSPECS` or `GIT_ICASE_PATHSPECS` set, both reading commands work when they name a path, and the path still selects only the file with that exact name | integration | planned | C2 |
| O4 | issue #1500, AC3 | The check for Git variables comes before anything the page has the agent ask the developer | integration | planned | C3, C6 |
| O5 | issue #1500, AC4 | The edge cases in #1438's spec say that a scan stops when one of the variables from the check is set | walkthrough | planned | C7 |
| O6 | issue #1504, the maintainer's decision on 2026-12-31 | The page's own commands save the approved text in a folder with the same name as the skill, `personal-coding-skill`, and the evidence folder is outside it, so copying the skill's folder takes no evidence | integration | planned | C4 |
| O7 | issue #1504, the maintainer's decision on 2026-12-31 | The page and its guide call the generated file a personal coding skill, and neither calls it a profile | integration | planned | C5, C6 |
| O8 | issue #1500, Decisions | An exact name selects only its own file, as before | integration | reused | C8 |
| O9 | docs/architecture/developer-confirms-profile-guidance.md | The page still saves nothing until the developer approves the exact text, and says that a correction takes an entry out right away | walkthrough | planned | C6 |
| O10 | `test_a_scan_reads_only_the_repository_the_developer_named`, from #1438 | The check still stops a scan for each variable in Git's own list, and for no other | integration | reused | C9 |
| O11 | issue #1500, Goal and AC1, and FR-004 in #1438's spec, which has the scan report what a clone can't show | In a partial clone, the options the page gives for listing names list every name, even when file content is missing. The page also says that a list that ends in an error is incomplete | integration | planned | C10, C6 |
| O12 | issue #1504, the maintainer's decision on 2026-12-31 that the approved skill can be kept in a private repository, and docs/architecture/developer-confirms-profile-guidance.md, which says that an entry comes out when a decision behind it isn't the developer's | A correction has the agent tell the developer, as soon as it takes an entry out, to replace or delete any copy of `SKILL.md`, and the guide says so too | walkthrough | planned | C6 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: with the page's commands, `'*.toml'` and `'CONTRIBUTING*'` print nothing and exit 0 in a made-up repository that has both files, one of them deleted later. The options the page gives for listing names list both, and a file that was added and deleted on a merged branch. With `-m`, each name selects its file | O2 | |
| C2 | new: with each of the two settings on, and with both, `log` and `show` read a file by its name, and a file whose name differs only in capitals or matches as a pattern isn't selected | O3 | yes |
| C3 | new: the page's check for Git variables comes before the first step, which is where the page first has the agent ask something | O4 | yes |
| C4 | new: run the page's own `mkdir` and `cp` commands in a made-up home folder. The saved `SKILL.md` is in a folder named for the `name` in the page's opening example, no evidence is in that folder, no other folder has that name, and every path the guide gives exists. The run step in `tests/history_analysis_example.py` that checks that nothing is saved yet names the same file | O6 | yes |
| C5 | new: neither the page nor the guide holds the word "profile" | O7 | yes |
| C6 | walkthrough: read the page from the top as an agent would, run every command in it on the made-up repositories in the order given, and follow every path it names, for a scan and for a correction, in a made-up home folder. Record, for O1 and O11, what item 2 says. For O4, record where the check is and what it prints with `GIT_DIR` set. For O7, record any second name for the generated file. For O9, record whether `SKILL.md` exists before the yes, and when a correction takes an entry out. For O12, record which step mentions a copy | O1, O4, O7, O9, O11, O12 | |
| C7 | walkthrough: read the edge cases in #1438's spec | O5 | |
| C8 | tests/test_history_analysis.py::test_a_file_name_selects_only_that_file | O8 | |
| C9 | tests/test_history_analysis.py::test_a_scan_reads_only_the_repository_the_developer_named | O10 | |
| C10 | new: in a partial clone where a renamed and edited file's content is missing, the options the page gives for listing names still list every name, including a deleted file's | O11 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2: each setting alone and both together. C5 ignores capitals and finds "profiles" |
| P2 silence reads as success | C1: an empty answer with exit code 0 is the failure that the page now warns about. C10: a list that stops early reads as a complete one |
| P3 presence stands in for the condition | C4 compares the folder's name with the `name` in the page's example, and checks more than that a file was written |
| P4 two components disagree | C4: the page's layout, its commands, the guide's paths, and the run step have to agree |
| P5 gate trusts an input the actor can change | no: the page is instructions, and no program enforces it |
| P6 fallback inherits another's state | C2: the settings come from the developer's shell, and the commands don't use them |
| P7 shipped step can't be invoked | C4 and C6 run the page's own commands |
| P8 second host behaves like the first | no: the change adds two variable assignments in front of a command, which bash and zsh read the same way |
| P9 install leaves state behind | no: nothing installs, and no scan has written a file under the old name |
| P10 hand-edited value crashes | no: the page parses no file |
| P11 instructions contradict the code | C4 and C6 |

## Escalations

None.

## Assumptions

- The tests run the commands with the Git on the machine, which is 2.43.0 here.
- Accepted records, scans, and release notes written before this change keep the words "coding profile", since the maintainer said that they stay as they are.

## Completion criteria

- C2 to C5 and C10 fail on an assertion before the page changes, and pass after it.
- C1, C8, and C9 pass.
- C6 and C7 ran at the final version of the page and the spec.

## Assessment

Verdict: gaps

- TR-005 (MAJOR) O12 adds something the agent does in a correction, and its only case is a walkthrough, so no failing test shows it as the testing policy asks.
- TR-006 (MINOR) C6 doesn't say to record what the guide says about a copy, which O12 also promises.
- TR-007 (MINOR) The no-spec reason lists what the change alters and leaves out O11, the name list in a partial clone.

Reviewed: test-plan.md (planned part) 3daafc521d9221d4f4483314a3ab1b635a89c2ee on 2026-12-31T18:16Z

## Open clarifications

None.

## Implementation

Coverage: none: the change edits no Python outside `tests/`, so the decisions were read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_history_analysis.py::test_an_exact_name_finds_a_file_that_a_pattern_misses | can't fail before: it shows how the page's own commands already behave. It also covers TR-001, a file that a merge dropped, which an exact name finds only with `-m`. The last sentence of O2 is too broad, so the page now says that an empty answer is about the commits that were listed (C12); passes at 889b295e |
| C2 | tests/test_history_analysis.py::test_a_shell_that_changes_how_git_reads_paths_does_not_stop_a_read | failed at 8b7c48b3: `assert [(('GIT_GLOB_PATHSPECS',), "fatal: global 'literal' pathspec setting is incompatible with all other global pathspec settings"), …] == []`; passes at 889b295e |
| C3 | tests/test_history_analysis.py::test_the_check_for_git_variables_comes_before_any_question | failed at 8b7c48b3: `assert 22643 < 1936`; passes at 889b295e |
| C4 | tests/test_history_analysis.py::test_a_saved_skill_can_be_copied_without_its_evidence | failed at 8b7c48b3: `AssertionError: assert 'profile' == 'coding-profile'`. It also covers TR-002, the run step that checks that no `SKILL.md` exists yet; passes at 889b295e |
| C5 | tests/test_history_analysis.py::test_the_pages_use_one_name_for_what_a_scan_writes | failed at 8b7c48b3 for both pages: `AssertionError: assert ['# Get a cod…', …] == []`; passes at 889b295e |
| C6 | walkthrough: the page from the top, on the made-up repositories, in a made-up home folder | ran at 11e86e7f. O1 and O11: item 2 says all three things. It adds that `log` needs `-m` with a path, and that an empty answer is only about the commits that were listed, so a shallow clone or an error leaves it open. O4: the check is in "Before you start", ahead of step 1, and it printed `GIT_DIR=` when that was set. O7: the page and the guide use one name throughout. O9: `SKILL.md` didn't exist until the copy that follows the yes, and the correction still takes entries out in its step 2, before the check can stop it. O12: that same step 2 has the agent tell the developer to replace or delete a copy, and the guide's section on corrections says so too. With both settings on, the page's commands listed all 15 and 49 commits, `'*.md'` found nothing in the repository that has `CONTRIBUTING.md`, and the name list showed that file. Every path in the guide existed after a save |
| C7 | walkthrough: the edge cases in #1438's spec | ran at 11e86e7f. The spec has the edge case since f89de1ab on `specs-trunk` |
| C8 | tests/test_history_analysis.py::test_a_file_name_selects_only_that_file | reused, unchanged; passes at 889b295e |
| C9 | tests/test_history_analysis.py::test_a_scan_reads_only_the_repository_the_developer_named | reused, unchanged; passes at 889b295e |
| C10 | tests/test_history_analysis.py::test_a_partial_clone_still_lists_every_name | failed at 9800b4a8: `AssertionError: assert {'fatal: unable to read e98d195a…'} == {'costs.py', 'prices.py', 'ruff.toml'}`; passes at 889b295e |
| C11 | tests/test_history_analysis.py::test_a_correction_mentions_copies_when_it_takes_an_entry_out, for O12 | failed before 4c745445: `AssertionError: assert ['SKILL.md', 'README.md'] == []`, from a run on its parent, 519f14cf. It came after its text, when the testing review asked for it (TR-005); escalated: the testing policy asks for a failing commit and grants no exemption for a late case. Accepted by the maintainer (Andre A. Marin) on 2026-12-31, in the session's chat, as a documented exception for this delivery only, because the test fails against the commit before the text and passes against the current one. It sets no general exception to writing the failing test first; passes at 889b295e |
| C12 | tests/test_history_analysis.py::test_an_empty_answer_is_only_about_the_commits_that_were_listed, for O2 and O11 | failed at a18d080a, under an earlier name: `AssertionError: assert ['shallow', 'error'] == []`. Failed again at 0f3b49bf, which added a file that's only in a stash: `AssertionError: assert ['none of the commits you listed'] == []`. A review asked for it after the plan was assessed; passes at 889b295e |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
