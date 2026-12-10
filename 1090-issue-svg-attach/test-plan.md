# Test plan: An issue or PR filed through wfctl can carry a new SVG drawing

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | fc231461e544e69999394f8d886356338e12c7b9 |
| spec.md | 917f1eb50fd5225e71893360f8d3b95308d544ca |
| plan.md | 3768dfce145b47eb7cc9870e7a0125b8ca493e20 |
| research.md | 9ab22a9c2cc9f6937d9d9358d036afaa3f35d4b9 |
| data-model.md | d8fba8169ae4160e63aa29c215ba9cd39c9b0241 |
| quickstart.md | a9b156cb39db2918016fba460c48516aa4d9d7a4 |
| contracts/cli.md | cf6524eb63206f26dc15bf2c8bac8ad8a25732ad |
| docs/architecture/backend-tracker-attaches-drawings.md | 5f0976bf74762fbf455af524fc56f9a7464b5ea9 |
| docs/architecture/design/1090-attach-after-write.md | 20caad057e03d84360a0676633fb7061597a82ec |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| issue #1090 | 75fafe062f47a20e6332fdeb80d8afa7d30949dd |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so each new case commits a failing test before the code that makes it pass. The change edits `wfctl/agents/`, so the author also runs `uv run wfctl install-skills` and exercises the edited skills. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1090 AC1; design success 1 | An issue filed with `wfctl issue create --attach` shows the SVG inline in its body on GitHub, with its alt text, where the body referenced it | end-to-end | planned | C1 |
| O2 | issue #1090 AC2; backend-tracker-attaches-drawings Owns truth | A backend with no `attach` verb in `verbs` makes `wfctl issue create --attach` exit non-zero with `unsupported`, and the backend's `create` never runs | integration | planned | C2 |
| O3 | issue #1090 AC3 | The `writing-an-issue` drawing rule sends a new SVG to `--attach`, and no longer names a fallback form for it | unit | planned | C3 |
| O4 | FR-003, FR-005, FR-016; spec US1 scenario 3; Clarifications Q1; data-model Drawing | A missing file, a file that isn't an SVG, PNG, GIF, or JPEG (a video included), a file over 10 MB, an empty alt text, an alt text with a newline, `]`, or `#`, a path with `#`, or a body with zero or two matching references is refused as `invalid` by every attaching command, and no backend verb runs. A file of exactly 10 MB, a valid PNG, GIF, or JPEG, an SVG with a leading comment or `DOCTYPE`, and a relative reference resolved against the body file's folder all pass | unit | planned | C4, C5, C24 |
| O5 | backend-tracker-attaches-drawings Owns truth; design state 4 | After `create` succeeds and `attach` exits non-zero, the command exits non-zero with `failed`, prints the new issue's id, and prints the `wfctl issue attach` command that retries it | integration | planned | C6 |
| O6 | backend-tracker-attaches-drawings Owns truth; design state 5 | When `attach` exits 0 but the body read back still references the local file, or no longer holds the alt text, the command reports `not-shown` with the issue's id | integration | planned | C7 |
| O7 | backend-tracker-attaches-drawings Owns truth; design state 1 | When the body read back no longer references the local file and holds the alt text, the command reports `shown` and exits 0 | integration | planned | C8 |
| O8 | backend-tracker-attaches-drawings Consequences | The tracker config accepts `attach` in both `verbs` and `changes`, with the placeholders `{id}`, `{file}`, `{alt}`, and `{body_file}`, and `validate_config` reports an `attach` entry that isn't a list of strings | unit | planned | C9 |
| O9 | design state 6 | `wfctl change attach <id> <file> --alt … --body-file …` runs the `changes` section's `attach` and reports the same codes as the issue side | integration | planned | C10 |
| O10 | backend-tracker-attaches-drawings Consequences; contracts/cli.md Event log | A successful attach is logged as the `issue-attach` or `change-attach` action, a failed one logs no attach action, and a `create` that ran is still logged as `issue-create` | unit | planned | C11 |
| O11 | backend-tracker-attaches-drawings Owns truth | No tracker configured reports `no-tracker`, an unreadable config reports `bad-config`, and a backend that doesn't answer in time reports `timeout` | unit | planned | C12 |
| O12 | backend-tracker-attaches-drawings Consequences; FR-011; research R6 | The GitHub backend maps `attach` in `verbs` to `gh issue edit` and in `changes` to `gh pr edit`, each with `--body-file` and `--attach '{file}#{alt}'`, and maps `changes.content` to `gh pr view` printing the title, a blank line, and the body | unit | planned | C13 |
| O13 | backend-tracker-attaches-drawings Consequences; FR-013 | The `scaffold-tracker` skill's verb table lists `attach` for both sections and `content` for PRs, and states that `create` prints the new item's reference as its first line | unit | planned | C14 |
| O14 | 1090-attach-after-write Decision | `wfctl issue edit --attach` runs the checks first, then `edit`, then `attach` with the same issue id | integration | planned | C15 |
| O15 | design Key Assumptions; issue #1090 AC5 | An SVG attached to a PR with `wfctl change attach` shows inline in the PR body on GitHub with its alt text | end-to-end | planned | C16 |
| O16 | issue #1090 AC4 | The design compares shared publication with separate issue and PR code, records the boundary and its reason, and names the separate PR work | walkthrough | planned | C17 |
| O17 | testing-policy Rules; AGENTS.md | After `uv run wfctl install-skills`, every command the edited skills name for attaching runs as written | walkthrough | planned | C18 |
| O18 | FR-002; spec US2 scenario 2 | `wfctl issue attach <id>` on an existing issue attaches the drawing and reports `shown`, without writing the title or the body first | integration | planned | C19 |
| O19 | FR-009 | Every outcome other than `shown` exits non-zero | unit | planned | C20 |
| O21 | research R4; data-model Order of a `create --attach` | `create --attach` passes the first non-blank line `create` printed, unchanged, as `{id}` to `attach` and `content` | integration | planned | C22 |
| O22 | contracts/cli.md Output | Each attaching command ends with one `attach:` line, and a written item with any code but `shown` gets a `retry:` line before it naming the original file and alt text, shell-quoted | unit | planned | C6, C7, C23 |
| O20 | FR-002; Clarifications Q3 | `wfctl issue attach` and `wfctl change attach` without `--body-file` read the item's current body and attach against it | integration | planned | C21 |
| O28 | contracts/cli.md Output | The `retry:` line carries absolute paths, and `--body-file` when the command was given one | unit | planned | C30 |
| O29 | research R8; data-model Order of a `create --attach` | `content` output with no blank line is `failed` with "content printed no body", and `attach` with no `--body-file` uploads nothing | integration | planned | C31 |
| O30 | research R11 | The temporary body file is created with mode 0600 and removed after every outcome, and `--security` with `--attach` on `create` or `edit` refuses before any backend call | unit | planned | C29 |
| O23 | E1 answered (maintainer, chat 2026-12-09); FR-004 | A backend that maps `attach` but not `content` makes every attaching command report `unsupported`, and `create --attach` files nothing | integration | planned | C25 |
| O24 | FR-014, FR-015 | `create` and `edit` read the body from `--body-file`. `--attach` without `--alt` or the reverse, `--body` with `--body-file`, and `edit --attach` with no body each exit 2 and run nothing | unit | planned | C26 |
| O25 | FR-007, FR-008; spec Edge Cases | After the write, an `attach` that times out, and a read-back that fails or times out, each report their code with the item and a `retry:` line | integration | planned | C27 |
| O26 | research R9; data-model Order of a `create --attach` | A `create` that exits non-zero after printing a first line runs no `attach`, and reports `failed` with that line and a `retry:` line | integration | planned | C28 |
| O27 | research R8; contracts/cli.md What `attach` relies on | The body `attach` sends and the read-back compares are the text after the first blank line of `content`, so the title is never written into the body | integration | planned | C21 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: end-to-end, file a test issue through `wfctl issue create --attach` with a new SVG, open it on GitHub, and check the rendered body's `<img>` and alt text | O1 | yes |
| C2 | new: fake backend with no `attach` verb; `issue create --attach` exits non-zero with `unsupported`, and the fake's `create` log is empty | O2 | yes |
| C3 | tests/test_skill_cross_references.py::test_the_issue_skill_prefers_svg_and_tracks_the_gap_instead_of_banning_it, changed: the skill names `--attach`, no longer names #1090 as the gap, and the drawing rule's text for a new SVG names no table, mermaid, or ASCII fallback | O3 | yes |
| C4 | new: parametrized over the four attaching commands and a missing file, a `.txt` file, a file over 10 MB, an empty alt text, and a body with no reference, each `invalid` with no backend call | O4 | yes |
| C5 | new: an empty `.svg` file, a non-empty `.svg` holding plain text, and a `.png` with SVG text are refused as `invalid` | O4 | yes |
| C6 | new: fake backend whose `create` succeeds and `attach` exits 1; output has the issue id, `failed`, and the retry command | O5, O22 | yes |
| C7 | new: fake `attach` exits 0 and leaves the body unchanged, with the target written as `./drawing.svg`, `drawing.svg`, and an absolute path, then a run where it drops the alt text; all report `not-shown`. A body whose target became a URL ending in `drawing.svg` reports `shown` | O6, O22 | yes |
| C8 | new: fake `attach` rewrites the reference to a URL and keeps the alt text; the command reports `shown` and exits 0 | O7 | yes |
| C9 | new: `validate_config` accepts `attach` in both sections and reports a non-list entry and an unknown placeholder | O8 | yes |
| C10 | new: `wfctl change attach` against a fake `changes.attach`, reporting `shown`, and `unsupported` when only `verbs` maps it | O9 | yes |
| C11 | new: a successful attach appends one `issue-attach` (or `change-attach`) action, and a failed attach after `create` appends `issue-create` and no attach action | O10 | yes |
| C12 | new: no tracker, a malformed config, and a fake `attach` that sleeps past the timeout give `no-tracker`, `bad-config`, and `timeout` | O11 | yes |
| C13 | new: the GitHub backend's `github.json` maps both `attach` entries and `changes.content` as O12 states | O12 | yes |
| C14 | new: the `scaffold-tracker` verb table names `attach` under both sections and `content` for PRs, and the skill states `create`'s first-line rule | O13 | yes |
| C15 | new: `issue edit --attach` against a fake backend runs `edit` then `attach` with one id, and runs neither when a check fails | O14 | yes |
| C16 | new: end-to-end, attach an SVG to this branch's PR with `wfctl change attach`, open it, and check the rendered body | O15 | yes |
| C17 | review: the maintainer reads `design.md` and `backend-tracker-attaches-drawings.md` at the PR | O16 | |
| C18 | walkthrough: `uv run wfctl install-skills`, then run the attach commands `writing-an-issue` and `scaffold-tracker` name, as an agent would | O17 | |
| C19 | new: `wfctl issue attach` against a fake backend runs only `attach` and `content`, with the given id | O18 | yes |
| C20 | new: parametrized over each code but `shown`, the command's exit status is non-zero | O19 | yes |
| C21 | new: `wfctl issue attach` with no `--body-file` against a fake whose `content` prints a title, a blank line, and a body referencing the drawing; the fake's `attach` receives a body file holding that body and not the title, and the read-back compares only the body | O20, O27 | yes |
| C22 | new: a fake `create` that prints a URL and then a board notice; the fake's `attach` and `content` each receive the URL as `{id}` | O21 | yes |
| C23 | new: an alt text with a quote and a space; the `retry:` line round-trips through `shlex.split` to the same file and alt text | O22 | yes |
| C24 | new: `check_drawing` boundaries: exactly 10 MB passes and one byte more fails; alt text with a newline, `]`, or `#` and a path with `#` fail; zero and two matching references fail; valid PNG, GIF, and JPEG pass; an SVG with a leading comment or `DOCTYPE` passes; a relative reference resolves against the body file's folder | O4 | yes |
| C25 | new: fake backend mapping `attach` and no `content`; `issue create --attach`, `issue attach`, and `change attach` each report `unsupported`, and the fake's `create` never runs | O23 | yes |
| C26 | new: CLI usage: `--body-file` feeds `create` and `edit`; each listed usage error exits 2 with the fake's log empty | O24 | yes |
| C27 | new: after a successful `create`, an `attach` that sleeps past its timeout, a `content` that exits 1, and a `content` that sleeps past its timeout each print the item, their code, and a `retry:` line | O25 | yes |
| C28 | new: a fake `create` that prints a URL and exits 1; no `attach` runs, and the output has `failed`, the URL, and a `retry:` line | O26 | yes |
| C29 | new: a fake `attach` that records its body file's mode and path; the mode is 0600 and the file is gone after `shown`, `failed`, and `timeout`. `create --security --attach` with no `file_security_findings` exits 1 with the fake's log empty | O30 | yes |
| C30 | new: `issue attach` run from another folder with a relative `--body-file` and a failing fake `attach`; the `retry:` line names both absolute paths, and run without `--body-file` it names none | O28 | yes |
| C31 | new: fake `content` printing one line with no blank line; `issue attach` with no `--body-file` reports `failed` with "content printed no body", and the fake's `attach` never runs | O29 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C7: the read-back matches the local reference as `./drawing.svg`, `drawing.svg`, and an absolute path, and doesn't match a URL that only ends in `drawing.svg` |
| P2 silence reads as success | C2, C7, C25: a missing `attach` or `content` verb and an `attach` that exits 0 without changing the body each report a failure code |
| P3 presence stands in for the condition | C5: an empty `.svg` and a mislabeled file exist but are refused |
| P4 two components compute the same fact | C4, C15: the four attaching commands call one check function and refuse the same file the same way |
| P5 gate trusts an input the gated actor can change | no: attach is a write wfctl reports on, not a gate, and nothing wfctl decides reads the backend's claim without the read-back |
| P6 fallback inherits other state | no: there is no fallback. A failed attach reports, and nothing retries with another backend |
| P7 shipped step can't be invoked | C18: the commands the skills name run on an installed tree, and the issue skill's `allowed-tools` grants them |
| P8 second host behaves like the first | no: the verb runs as an argv with no shell, the same on every host |
| P9 install leaves state behind | no: the GitHub backend runs from wfctl's package, and the change adds no installed state |
| P10 wrong-typed value crashes | C9, C12: a non-list `attach` entry and a malformed config report `bad-config` without a traceback |
| P11 skill contradicts code | C3, C14, C18: the skills name the flags and verbs the code ships |

## Escalations

- E1  A backend can map `attach` but not `content`, so wfctl can't read the body back. No source says whether that's `unsupported` before the upload, or an attach reported without confirmation. Decides: maintainer. Held: no obligation states the outcome, and the GitHub backend maps both.

## Assumptions

- A dangling reference renders as a broken image, and `gh issue edit --body-file --attach` keeps the alt text and rewrites an absolute-path reference. Both were checked on #1113 (research R2, R3) and aren't retested by a case.
- GitHub's 10 MB image limit applies to SVG.
- A fake backend that records its argv to a file stands in for the tracker in every integration case, as the existing tracker tests do.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` under `Fails before` was seen failing first, as the testing policy requires.
- C1 and C16 ran against GitHub, and their test issue or PR is named in `Implementation`.
- E1 is answered.
- `uv run wfctl tracker-check` passes on the GitHub backend.

## Assessment

Verdict: gaps

- TR-013 (MINOR) No case runs `edit --attach` with a failing `attach`, so FR-008's id and retry line are shown only on the `create` path.

Reviewed: test-plan.md (planned part) 21b7ae83ac4a3fbb3944516130d5eccd0b81b955 on 2026-12-09T23:23Z

## Open clarifications

- E1 answered: maintainer: a backend with `attach` but no `content` is refused as `unsupported` before anything is filed (chat, 2026-12-09)
- TR-009 answered: maintainer: a `#` in the file path or alt text is refused as `invalid` before any upload (chat, 2026-12-09)

## Implementation

The failing tests were committed first at 892a85e7. The code came in 90864ee6, and the refactor pass and supplemental cases in 4a8bdd85. Every test is in `tests/test_tracker_attach.py` unless the row names another file. At 892a85e7, each CLI case failed on its assertion because the command refused `--attach`, `--alt`, `--body-file`, or the file argument with a click usage error (exit 2, last line a box border rather than `attach:`).

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | end-to-end: test issue #1119 | ran at 90864ee6. `uv run wfctl issue create --attach` filed #1119, then the GitHub create script exited 1 because adding it to the board failed (the token lacks project scope), so wfctl printed `attach: failed … may have been filed` and the `retry:` line, as research R9 says. Running that retry line printed `attach: shown`. The issue page renders `<img src="https://private-user-images.githubusercontent.com/….svg…" alt="Test drawing: create, then attach: shown">`. |
| C2 | test_a_backend_without_attach_refuses_before_create_runs | failed at 892a85e7: usage error, no `attach:` line; passes at 4a8bdd85 |
| C3 | tests/test_skill_cross_references.py::test_the_issue_skill_sends_a_new_svg_to_attach_instead_of_a_fallback | failed at 892a85e7: `assert '--attach' in text`; passes at 4a8bdd85 |
| C4 | test_every_attaching_command_refuses_the_same_bad_drawing_before_any_call (20 parameters) | failed at 892a85e7: usage error, no `attach: invalid` line; passes at 4a8bdd85 |
| C5 | test_a_file_that_only_looks_like_a_drawing_is_refused | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C6 | test_a_failed_attach_after_create_names_the_issue_and_the_retry | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C7 | test_a_body_that_still_points_at_the_local_file_is_not_shown, test_a_body_that_lost_the_alt_text_is_not_shown, test_a_url_that_merely_ends_in_the_file_name_is_shown | failed at 892a85e7: usage error; pass at 4a8bdd85 |
| C8 | test_a_shown_drawing_exits_zero | failed at 892a85e7: `assert (2, '╰──…') == (0, 'attach: shown …')`; passes at 4a8bdd85 |
| C9 | test_the_config_takes_attach_in_both_sections_and_content_for_changes | failed at 892a85e7: `validate_config` returned `unknown verb` for `attach`; passes at 4a8bdd85 |
| C10 | test_change_attach_runs_the_pr_verbs, test_change_attach_is_unsupported_where_only_issues_map_it, test_the_retry_after_a_failed_change_attach_names_change_attach | failed at 892a85e7: usage error; pass at 4a8bdd85 |
| C11 | test_a_shown_drawing_is_recorded_and_a_failed_one_is_not | failed at 892a85e7: no `issue-create` or attach action recorded; passes at 4a8bdd85 |
| C12 | test_no_tracker_and_an_unreadable_config_say_so, test_every_outcome_but_shown_exits_non_zero[timeout] | failed at 892a85e7: usage error; pass at 4a8bdd85 |
| C13 | test_the_github_backend_maps_attach_for_issues_and_prs_and_reads_a_pr_back | failed at 892a85e7: `assert None == ['gh', 'issue', 'edit', …]`; passes at 4a8bdd85 |
| C14 | tests/test_skill_cross_references.py::test_the_tracker_scaffold_documents_attach_and_what_it_relies_on | failed at 892a85e7: `assert '| `attach`' in issues`; passes at 4a8bdd85 |
| C15 | test_edit_with_a_drawing_writes_the_body_then_attaches_to_the_same_issue | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C16 | end-to-end on this branch's PR | not run yet: runs once the PR is open (T021) |
| C17 | review at the PR | not run yet: the maintainer reads the design and the record at the PR |
| C18 | walkthrough | ran at 90864ee6: `uv run wfctl install-skills --agent claude --yes`, then the installed `writing-an-issue` names `wfctl issue create` and `wfctl issue edit` with `--attach <file> --alt "<alt text>"`, and the `retry:` line. C1 ran `create --attach` and the `issue attach` retry as written. `scaffold-tracker` names the `gh issue edit` form, which the GitHub backend runs. The walkthrough found `--help` printing `![alt](file)` as `!(file)`, fixed in 4a8bdd85. |
| C19 | test_attach_on_an_existing_issue_writes_nothing_before_the_upload | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C20 | test_every_outcome_but_shown_exits_non_zero (7 parameters) | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C21 | test_attach_without_a_body_file_sends_the_current_body_without_its_title | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C22 | test_create_hands_its_first_line_to_attach_and_content | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C23 | test_the_retry_line_survives_quotes_and_spaces | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C24 | test_the_drawing_check_lets_these_through, test_the_drawing_check_refuses_these, test_a_relative_reference_resolves_against_the_body_files_folder | failed at 892a85e7: usage error; pass at 4a8bdd85 |
| C25 | test_a_backend_that_cannot_read_the_body_back_is_unsupported | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C26 | test_create_and_edit_read_the_body_from_a_file, test_a_usage_error_exits_2_and_calls_nothing (7 parameters) | the `--body-file` test failed at 892a85e7: usage error. The seven usage-error parameters passed at 892a85e7 too, because click refused the unknown options with exit 2, so they show the outcome holds and not that this change made it. All pass at 4a8bdd85 |
| C27 | test_after_create_a_slow_or_failed_upload_or_read_back_names_the_issue | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C28 | test_a_create_that_fails_after_printing_an_id_attaches_nothing | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C29 | test_the_temporary_body_is_private_and_removed, test_a_security_finding_with_a_drawing_is_held_before_any_call | the temporary-body test failed at 892a85e7: usage error. The security test passed at 892a85e7, because click refused `--attach` before the security check; passes at 4a8bdd85 |
| C30 | test_the_retry_line_carries_absolute_paths_and_only_a_given_body_file | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C31 | test_content_with_no_blank_line_uploads_nothing | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C32 | test_a_failed_attach_after_edit_names_the_issue_and_the_retry (TR-013, PR-030), shows O5 and O14 on the edit path | failed at 892a85e7: usage error; passes at 4a8bdd85 |
| C33 | test_a_failed_edit_uploads_nothing_and_names_the_retry, shows O14 | supplemental, can't fail before: its code is in 90864ee6. Passes at 4a8bdd85 |
| C34 | test_a_create_that_fails_silently_reports_nothing_to_retry, test_a_create_that_prints_no_reference_has_nothing_to_attach_to, show O21 and O26 | supplemental, can't fail before: code in 90864ee6. Pass at 4a8bdd85 |
| C35 | test_more_usage_errors_exit_2_and_call_nothing (4 parameters), shows O24 | supplemental, can't fail before: code in 90864ee6. Passes at 4a8bdd85 |
| C36 | test_without_a_body_file_a_missing_content_verb_stops_before_the_read, test_without_a_body_file_a_body_missing_the_reference_uploads_nothing, show O20 and O23 | supplemental, can't fail before: code in 90864ee6. Pass at 4a8bdd85 |
| C37 | test_a_backend_that_cannot_start_is_a_failed_attach, shows O25 | supplemental, can't fail before: code in 90864ee6. Passes at 4a8bdd85 |
| C38 | test_a_body_that_still_holds_the_absolute_path_as_text_is_not_shown, shows O6 | supplemental, can't fail before: code in 90864ee6. Passes at 4a8bdd85 |
| C39 | test_the_body_sent_names_no_folder_of_the_users | supplemental, from security review run 001. Failed before 5fb6bba6 (committed at a546b762) |
| C40 | test_the_retry_without_a_body_file_works_after_the_tracker_kept_the_body_sent | supplemental, from code review run 001. Failed before the fix (committed at 56f70a53) |
| C41 | test_create_and_edit_send_a_body_that_names_only_the_drawings_file_name | supplemental, from code review run 001. Failed before the fix (56f70a53) |
| C42 | test_alt_text_that_would_break_the_image_is_refused | supplemental, from code review run 001. Failed before the fix (56f70a53) |
| C43 | test_a_private_copy_that_cant_be_made_ends_in_failed_not_a_traceback, test_a_temporary_folder_holding_a_hash_uploads_nothing | supplemental, from code review run 001. The first failed before the fix (56f70a53); the second came with the fix |
| C44 | test_alt_without_an_attach_names_the_verb_change_has | supplemental, from code review run 001. Failed before the fix (56f70a53) |
| C45 | test_attach_with_a_body_file_takes_security_and_is_held_like_edit, test_a_drawing_with_a_space_in_its_name_left_in_the_body_is_not_shown | supplemental, from security review run 002. Failed before a7f4eee9 (committed at def9dcdb) |
| C46 | test_a_shown_drawing_is_recorded_as_an_attach_and_any_other_upload_as_unconfirmed, test_an_upload_that_never_started_records_nothing | supplemental, from security review run 002. The first failed before 7a923741 (committed at 00b75227); the second guards the other side and passed before |
| C47 | test_the_retry_after_a_security_finding_keeps_security, test_the_private_copy_names_no_folder_from_tmpdir | supplemental, from security review run 003. Failed before df5607bf (committed at 7875d4f3) |
| C48 | test_the_retry_without_a_body_file_finds_a_drawing_whose_name_has_a_space, test_a_drawing_whose_name_has_parentheses_left_in_the_body_is_not_shown, test_the_retry_after_a_failed_edit_with_an_inline_body_runs_the_edit_again | supplemental, from code review run 002. Failed before 057c78c2 (committed at bfe39318) |
| C49 | test_edit_with_an_inline_body_and_a_drawing_needs_a_body_file, test_a_body_with_another_drawing_of_the_same_name_is_refused, test_an_svg_whose_doctype_declares_entities_is_accepted, test_a_create_that_prints_no_reference_says_the_issue_may_exist | supplemental, from code review run 003. Failed before b9f20bbe (committed at 30ade8b5) |
| C50 | test_a_body_read_back_with_bytes_that_arent_utf8_doesnt_crash, test_create_with_a_drawing_refuses_up_front_when_create_isnt_mapped | supplemental, from code review run 004. Failed before d3b55cbc (committed at 44358555) |

### Gaps

The gap analysis ran over the changed lines with `uv run pytest -q --cov=wfctl --cov-branch --cov-report=term-missing tests/test_tracker_attach.py` at 4a8bdd85. `wfctl/tracker/_attach.py` is at 99% branch coverage.

- `_attach.attach`, the `argv is None` return after the temporary file is written: no test. `preflight` resolved the same template before any call, so it's reached only if the config changes between the two reads.
- `cli.issue_cmd`, the `edit` id and field usage errors: no test added here, since they predate this change and `tests/test_tracker.py` covers them.
- Design question for the maintainer, not a gap in the tests: in a checkout whose token can't add issues to the project board, the GitHub create script always exits 1 after filing, so `create --attach` always stops at the `retry:` line (C1). That's the behavior research R9 chose. Decides: maintainer.
- Research R2 and R11 describe the code before the review fixes. Since 5fb6bba6, wfctl uploads from a copy of the drawing in a private temporary folder, with the body file beside it, and removes the folder afterwards. Since the code review fix, `create` and `edit` send the body with the reference reduced to the drawing's file name, and a retry with no body file finds the reference by that name. `research.md` is an input to this plan, so it's left as the plan review read it, and this entry records the difference.
- FR-010 changed by the maintainer's decision during security review run 002. Once the backend has run, wfctl logs `attach` for a shown drawing and `attach-unconfirmed` for any other outcome, since the upload can have rewritten the body either way. Only `attach` counts as the attach done. `issue attach` also takes `--security` now, and meets the same trunk check as `edit`. `spec.md` and `research.md` are inputs to this plan, so they're left as the plan review read them.
- Since code review run 003, `wfctl issue edit --attach` takes the body only as `--body-file`, so a failed edit's retry stays on one line, and a body may hold only one local image with the drawing's safe name. `contracts/cli.md` still shows `--body` beside `edit --attach`, and is left as the plan review read it.
