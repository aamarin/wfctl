# Testing review: Reviews run at least the panel and rubric main asks for

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 331c1c9efb5ec112417839e034cfd0b78419fee9 | test plan |
| design.md | ffb4d2c4d15ebe951ab8cb94d97c087cc5ecef20 | design |
| spec.md | 5e8fc47ac6a9365ca0b568d051b7687c4aae7a5b | requirements |
| plan.md | 055a036b720c83c69ad1dac1b5a9365496ad5cd0 | implementation plan |
| research.md | 458640c02cd8034ba49214ee575a525cd4211924 | research |
| data-model.md | 0dc7cb7c221436b5774fdafbae2be5d859c3e33b | data model |
| quickstart.md | 58cb963b47866d4a2002057fc15c2e404d6b06e4 | walkthroughs |
| contracts/cli.md | 7e0abfc6499f60dbafb2020cd73d4100b1bd3e2e | command output contract |
| agreed-scope.md | f7a5e3b53677ee180a2f5ca64f69363929309f00 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/review-panel-from-trunk.md | 4ca47b08b9e3d18d378a5169b926bc7a90159a40 | accepted record, threat model |
| docs/architecture/review-commands-from-trunk.md | 943c104e9b83e3870bf595b1ed3d9906331a88d5 | accepted record |
| docs/architecture/local-review-overrides.md | 16309318b1c290e733d6abbf33aec7b6af7c99e1 | accepted record |
| docs/architecture/design/1488-minimum-before-overrides.md | 5cb99aad56ff0287fdf59ad85f32210dd2cba1ee | design record |
| docs/architecture/design/1488-run-saves-trusted-skills.md | e2a244422ebeaa5242d615dad269d56c5bbad7fd | design record |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of e91008db6c399ca77e8df4871be0c468de9ac7ce
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O12, C20
- Evidence: test-plan.md § Obligations and § Cases had nothing for a trusted
  rubric that links to a skill with no trusted copy, which spec.md FR-010 and
  `review-panel-from-trunk` refuse.
- Why it matters: code that skips a missing linked skill would pass every case,
  and the reviewer would read the worktree's copy.
- Response: fixed by O38 with C52 and C53. C52 tests both link forms with an
  untracked copy in the worktree, and checks that the message names the rubric,
  the skill, and the file with the link. C53 tests a second link. A linked skill
  that the package ships and can't supply is a separate gap, TR-025.

### TR-002 · MAJOR · fixed

- About: O5, O12, O14, O17, O19, O20, C8
- Evidence: test-plan.md § Cases checked only the refusal in C7 for writing no
  run and using no round. contracts/cli.md states that rule for every refusal.
- Why it matters: a refusal placed after the round is counted would use up the
  branch's rounds.
- Response: fixed by O37 and the "Refuses cleanly" helper, which checks the exit
  code, the runs folder, and the round count. Each refusal from R1 to R14 in
  contracts/cli.md has a case that uses it.

### TR-003 · MAJOR · fixed

- About: O22, C15, C33, C34, P1
- Evidence: test-plan.md § Cases C33 checked only the rubrics' own links, and C34
  didn't check that reports are still counted.
- Why it matters: a second link could still lead to the worktree, and a group
  named `rubric` could lose its reports.
- Response: fixed. C33 checks every file in the copy, including `references/`,
  and the two forms that stay unchanged. C34 includes a group named `rubric`.

### TR-004 · MAJOR · fixed

- About: O9, O12, C14, C19
- Evidence: test-plan.md § Cases had no trunk skill whose text differs from the
  package's, and nothing for replacing a skill as a whole.
- Why it matters: code that prefers the package, or mixes files from both, would
  pass every case.
- Response: fixed by O40 with C55 and C60, and by C14, where the package, the
  trunk, and the branch each have different text. C55 also covers a symbolic
  link beside `SKILL.md`.

### TR-005 · MAJOR · fixed

- About: O35, and the list of existing tests under Cases
- Evidence: test-plan.md § Cases kept a result that contradicts spec.md FR-020,
  and left out tests this change affects.
- Why it matters: an agent that follows the list would change the code to fit an
  outdated test.
- Response: fixed. Every test in the list exists in `tests/test_review_cli.py`.
  Item 1 now expects one reviewer, items 6 and 7 are the two missing tests, and
  C65 keeps the warning that no reviewer can run.

### TR-006 · MAJOR · fixed

- About: O14, C26
- Evidence: test-plan.md § Cases C26 tested the default minimum only when the
  trunk has no `wfctl.json`.
- Why it matters: a branch in a repository with no `review` key could ask for one
  reviewer.
- Response: fixed. C26 now has all three kinds of trunk.

### TR-007 · MAJOR · fixed

- About: Policy, O26, C38, Completion criteria
- Evidence: test-plan.md § Policy named one of the files edited under
  `wfctl/agents/`.
- Why it matters: `testing-policy` requires the author to exercise each one.
- Response: fixed. Policy names the same three files as plan.md, C38 exercises
  them, and quickstart.md gives the steps.

### TR-008 · MINOR · fixed

- About: C23, C34
- Evidence: test-plan.md § Cases marked both `yes`, and part of each already
  passed before the change.
- Why it matters: the completion criteria ask for each `yes` case to be seen
  failing.
- Response: fixed. C23 covers only `review.rounds`, C51 holds the list and isn't
  marked, and C34 first checks that both runs have a `rubric/` folder.

### TR-009 · MINOR · fixed

- About: C1, C2, C3, C10, C31, C37
- Evidence: test-plan.md § Cases left out part of what the sources state in these
  six cases.
- Why it matters: a test written from the case would miss the message the user
  acts on.
- Response: fixed. C1 to C3 check the warning, C10 checks today's warning, C31
  checks that the message names the override, and C37 checks required and
  optional reviewers.

### TR-010 · MINOR · fixed

- About: O9, O15, C38, SC-001, SC-002
- Evidence: test-plan.md § Obligations didn't list C38 under O9 and O15, and no
  obligation named SC-001 or SC-002.
- Why it matters: a reader couldn't find what shows a success criterion.
- Response: fixed. A script compared all 58 obligations with all 77 cases, and
  each reference goes both ways. All 22 requirements, 16 criteria, and 5 success
  criteria appear in `Source`. The only threats that don't are the limits the
  record accepts.

### TR-011 · MAJOR · fixed

- About: O9, O12, O13, O26, C5, C13, C21, C28, C64
- Evidence: test-plan.md § Cases had no automated case that checked the path on
  the `rubric:` line, which spec.md FR-009 and contracts/cli.md define.
- Why it matters: code that saves the right copy and prints the worktree's path
  would pass, and the reviewers would read text the branch can edit.
- Response: fixed by O49. C13 follows the line to the saved copy, C5 checks the
  worktree's path, and C21 and C64 check the plugin's name.

### TR-012 · MAJOR · fixed

- About: O23, C34
- Evidence: test-plan.md § Cases C34 relied on `wfctl store reviews` to list
  reports, and that command only sends review notes.
- Why it matters: the test would pass whether or not `rubric/` is skipped.
- Response: fixed. C34 now checks `ReviewFolders._has_reports` before and after a
  report exists, and the count `wfctl store state` prints with
  `sync_security_findings` on. Both read `is_private_report` today.

### TR-013 · MAJOR · fixed

- About: O42, O43, C24, C25, C56, C57, C58, C62
- Evidence: test-plan.md § Cases never ran `review groups` or `config review` in a
  clone whose trunk can't be trusted. design.md § MVP Scope item 4 says they still
  work there.
- Why it matters: code that puts the new check in `_declared_groups_or_exit`
  would pass, and the user couldn't read the panel in such a clone.
- Response: fixed by O53 with C71. How C24's clone is set up is a separate gap,
  TR-030.

### TR-014 · MAJOR · fixed

- About: O37, Obligations
- Evidence: test-plan.md § Obligations had no row for a start that stops partway,
  which plan.md § How `review start` changes covers in step 8.
- Why it matters: a run could exist whose reviewers have no rubric or part of one.
- Response: fixed by O50 with C67. It checks that there's no `run.json`, that
  `review check` finds no run, and that the next start works.

### TR-015 · MAJOR · fixed

- About: O35, O36, C48, C49, C50
- Evidence: test-plan.md § Cases C48 to C50 checked the panel and not the rubric
  for a group the branch doesn't list.
- Why it matters: code that restores the reviewers and not the rubric would pass.
- Response: fixed. In C48 and C49 the trunk names a rubric other than the default
  for `security`, and both cases check that it's used.

### TR-016 · MINOR · fixed

- About: O6, O20, O46, C31, C65
- Evidence: test-plan.md § Cases had nothing for an override whose model lost its
  command on the trunk, or for an override in a group only the branch lists.
- Why it matters: code could run a smaller panel in the first case and refuse the
  second.
- Response: fixed by O52 with C69, and by C70.

### TR-017 · MINOR · fixed

- About: O4, C6
- Evidence: test-plan.md § Cases marked C6 as failing before the change, and as
  written it already passed.
- Why it matters: the completion criteria ask for C6 to be seen failing.
- Response: fixed. C6 checks that the warning about the replaced count prints
  first, and that the override's warning says "1 claude reviewer instead of 2".

### TR-018 · MINOR · fixed

- About: O19, C30
- Evidence: test-plan.md § Cases C30 could be built so that today's check refuses
  it, and didn't run the other three commands.
- Why it matters: the test could pass before the change.
- Response: fixed. C30 says the branch's file lists only the 9, and runs all four
  commands.

### TR-019 · MINOR · fixed

- About: O16, C28
- Evidence: test-plan.md § Cases C28 didn't say which source `run.json` holds.
- Why it matters: code that records every copy as `package` would pass.
- Response: fixed. C28 uses one run from each source and checks both values.

### TR-020 · MINOR · fixed

- About: O26, C37, and the list of existing tests under Cases
- Evidence: test-plan.md § Cases left out two tests in
  `tests/test_review_fanout_skill.py` that C37 contradicts.
- Why it matters: deleting one of them would lose its check on a Skill named
  `code-review`.
- Response: fixed. The plan lists both tests with their new expectations, and
  says that check stays.

### TR-021 · MINOR · fixed

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria named one of the five commands
  `testing-policy` requires.
- Why it matters: every criterion could be met while a required check fails.
- Response: fixed. The second criterion is that `uv run wfctl verify` passes.

### TR-022 · MINOR · fixed

- About: O9, C15, C16
- Evidence: test-plan.md § Cases C15 and C16 didn't check which skill the warning
  names, and no case edited a skill further away.
- Why it matters: a warning that always names the rubric would pass.
- Response: fixed. C15 checks that the warning names the linked skill and not the
  rubric, C16 expects the same, and C15's last edit is to a skill reached only
  through another one.

### TR-023 · MINOR · fixed

- About: O17, C29
- Evidence: test-plan.md § Cases C29 didn't check the message, and
  contracts/cli.md had none for a package inside the worktree.
- Why it matters: the user could be told that wfctl doesn't ship the skill.
- Response: fixed. contracts/cli.md gives R10 a reason for an editable install,
  and C29 checks that the message names the folder.

### TR-024 · MINOR · fixed

- About: O39, C33, C54, P1
- Evidence: test-plan.md § Cases had no absolute path that contains
  `.agents/skills/<name>`.
- Why it matters: code that searches for that text anywhere could refuse a review
  over a path the record says to ignore.
- Response: fixed. C54 has such a path, and checks that the review starts and the
  copy keeps the path unchanged.

### TR-025 · MAJOR · open

- About: O38, O57, C52, C76
- Evidence: test-plan.md § Cases C76 breaks a file of the rubric, or a file of "a
  skill the rubric doesn't lead to". No case breaks a skill the rubric links to.
  C52 and C53 cover a linked skill that "Neither the trunk nor the package has",
  and in C29 and C75 the package can't supply the rubric either. spec.md FR-010
  refuses when "a skill that its links lead to" has no trusted copy. data-model.md
  § Which text is a link to a skill adds a rule for this situation: "If the
  package ships the skill and can't supply it, and the trunk doesn't track it, any
  path to it is a link with no trusted copy".
- Why it matters: `security-and-hardening` is a linked skill, and T7 names it as a
  file an agent can edit. Code that leaves the changed skill out of the copy and
  then applies only the table's rows passes every case. It ignores a `../` link to
  that skill when the worktree has no copy, so the review starts with
  instructions missing. When the worktree has one, it prints R11's message, which
  tells the user to commit the skill and not to reinstall wfctl.
- Response: add a setup to C76 where a file of a linked skill is changed, the link
  is a `../` path that doesn't end in `SKILL.md`, and the worktree has no copy.
  Check that `review start` refuses with R10's reason, and names the rubric, the
  skill, and the file with the link.

### TR-026 · MAJOR · open

- About: O57, C76
- Evidence: test-plan.md § Cases C76 lists six ways to break the install.
  data-model.md § When the installed package can supply a skill gives two more
  that have no case. The first is "There's no metadata for the wfctl that's
  running". The second is "`direct_url.json` doesn't match its own hash" in
  `RECORD`. C76 tests a `direct_url.json` that isn't valid and one that's gone,
  and not one that's valid and was changed.
- Why it matters: `read` in `wfctl/install/_provenance.py` looks the metadata up by
  name, with `distribution("wfctl")`, and doesn't check that it belongs to the
  code that's running. Code that keeps that lookup passes every case, and can
  judge a copy of wfctl by another copy's metadata. Code that never compares the
  hash of `direct_url.json` passes too, and the check for a package built from the
  branch depends on that file.
- Response: add both to C76. For the first, use a package folder with no metadata,
  and then one beside the metadata of a wfctl installed somewhere else. For the
  second, change the URL in a valid `direct_url.json` and leave `RECORD` as it is.

### TR-027 · MAJOR · open

- About: O17, O56, C29, C75, P1
- Evidence: test-plan.md § Cases C29 and C75 test a folder inside the checkout and
  one outside it, and never a path that goes through a symbolic link.
  data-model.md § When the installed package can supply a skill says "Paths are
  compared after symbolic links are followed". § Failure families P1 lists only
  the cases about links in a skill's text, while the P1 test shape in
  `techniques-and-families.md` includes "a symlinked path".
- Why it matters: `git rev-parse --show-toplevel` returns the real path, and
  `direct_url.json` can hold the path the user typed. If the two are compared as
  text, a wfctl built from the checkout reads as built somewhere else. It then
  supplies the branch's rubric with no warning (T18).
- Response: add a setup to C75 where the source is recorded through a symbolic
  link to the checkout, and one to C29 where the editable folder is. Both refuse.
  Name the two cases in the P1 row.

### TR-028 · MAJOR · open

- About: O56, O57, C72, C75, C76
- Evidence: test-plan.md § Obligations O56 and O57 say that following the message
  "lets the review start". contracts/cli.md § R9 to R12 gives that command several
  forms. "If pip installed this wfctl, the command is `<python> -m pip install
  …`", and for a changed file or a missing record "the address names the commit
  wfctl was installed from, if the metadata gives one". § Cases C75 and C76 don't
  say which installer or source the package has. Their helper restores the files
  "as the printed command would", so a wrong command still passes. C72 runs a
  printed command, and quickstart.md installs with pip and then "with `uv pip
  install`" before the step that breaks a file, so it doesn't say which form runs.
- Why it matters: code that always prints the uv command with the default address
  passes. A user who installed wfctl with pip, as the README allows, may not have
  uv, so the printed fix doesn't work. A project that pins a commit would be moved
  to another version.
- Response: have C76 change a file in an install made by pip and in one made by
  uv, each with a commit in its metadata, and check the exact command. In C72, run
  the printed command for a pip install too.

### TR-029 · MAJOR · open

- About: O55, C73, Completion criteria
- Evidence: test-plan.md § Obligations O55 covers only `docs/reference.md`.
  spec.md FR-021 says "`docs/reference.md` and the release note MUST say when an
  installed wfctl can't supply the rubrics, and MUST give the command that
  reinstalls it". No case or completion criterion reads the release note's text.
  `uv run wfctl verify` checks that the branch adds a note, not what it says.
- Why it matters: the release note is where a user learns, before upgrading, that
  a review can now refuse to start. Every case and criterion passes with a note
  that leaves this out.
- Response: have C47 also read `changes/1488.change.md` and check both points. A
  permanent test wouldn't work, since the release removes the note.

### TR-030 · MINOR · open

- About: O14, O53, C24, C71
- Evidence: test-plan.md § Cases C24 says "the branch's `trunk` names its own local
  branch", which can mean the branch under review. C71 then expects `review
  groups` and `relay` to work "in C24's clone". If the trunk is the branch under
  review, `trunk_refs` in `wfctl/_review.py` refuses today with "the trunk branch
  is …, the branch under review", and both commands exit 1. No source changes
  that. C57 says "a local branch that asks for one reviewer", which is clear.
- Why it matters: read that way, C71 can't pass, and the author could remove a
  refusal that has to stay.
- Response: have C24 say that `trunk` names another local branch, not the one under
  review.

### TR-031 · MINOR · open

- About: O58, C77
- Evidence: test-plan.md § Cases C77 says "The review starts on its rubric, and
  `run.json` holds that version", and leaves `Fails before` blank. No run saves a
  rubric today, so a test that reads the saved copy fails before the change. C74
  checks the same thing and is marked `yes`.
- Why it matters: the blank suggests a test that checks only the start and the
  version. `method.wfctl` already holds the version, so that test passes today and
  doesn't show that the older package supplied the rubric.
- Response: say that the copy holds the older package's text, and mark C77 `yes`.

## Disagreements

1. C75 starts the review when the source is "a folder in another worktree". This
   review reads that as a worktree outside the checkout. A worktree can also sit
   inside the `main` checkout, as `wt/` does in wfctl's own repository. If the
   review runs in that checkout, data-model.md's table refuses any folder inside
   it, while the sentence under the table says another worktree's package "isn't
   built from this branch". A refusal is the safe result there, and the trunk's
   copy avoids it, so this isn't counted as a gap.
