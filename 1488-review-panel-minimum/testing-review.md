# Testing review: Reviews run at least the panel and rubric main asks for

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 0661d6b766f31934b017704704299d2f976d4d7b | test plan |
| design.md | ffb4d2c4d15ebe951ab8cb94d97c087cc5ecef20 | design |
| spec.md | 65cda9afbcbfc6cdec12283caa6d3e555f6fa04c | requirements |
| plan.md | 349642a487aee04a824bf16a2dc2795202d47058 | implementation plan |
| research.md | 54cceff80b9cf37593c7a24ee56bee81e38adab8 | research |
| data-model.md | 62a0c3ab9312dce5e4a660008a7ccbbd491b351b | data model |
| quickstart.md | 3bcae1ba16f35d590aace5c4b25539a60ddcbf1e | walkthroughs |
| contracts/cli.md | 0cb322e7c29a53a483009bc532acf6758cffa14a | command output contract |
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
- Review type: re-review of 331c1c9efb5ec112417839e034cfd0b78419fee9
- Context: fresh
- Rubric: every part, limited as the next lines say
- Limit: the maintainer limited this round to the check on the installed wfctl
  package, and it's the last planning round. This review read spec.md FR-010,
  FR-021, FR-022, SC-002, and User Story 4 scenarios 4 and 5; data-model.md
  "When the installed package can supply a skill"; R10 and its commands in
  contracts/cli.md; research.md R14; the third walkthrough in quickstart.md; and
  in test-plan.md, O17, O38, O54 to O58, C24, C29, C47, C71 to C78, and the
  "Refuses cleanly" list.
- Not judged again: every other obligation, case, and section. A script checked
  the references between all 58 obligations and all 78 cases, and each one goes
  both ways. Every input's hash was computed again, and each matches the plan's
  `Inputs` table. TR-001 to TR-024 keep the status the earlier reviews gave them.
- Not checked by running: no install or repair command was run in this review.
  research.md R14 records the planner's 24 repairs. This review read the metadata
  of one existing uv install, and it has the form data-model.md describes.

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
- Response: fixed. Each reference between an obligation and a case goes both
  ways. All 22 requirements, 16 criteria, and 5 success criteria appear in
  `Source`. The only threats that don't are the limits the record accepts.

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

### TR-025 · MAJOR · fixed

- About: O38, O57, C52, C76
- Evidence: test-plan.md § Cases had no case that breaks a skill the rubric links
  to. data-model.md § Which text is a link to a skill says any path to a skill the
  package ships and can't supply is "a link with no trusted copy".
- Why it matters: code that drops the changed skill and ignores the link would
  start the review with instructions missing.
- Response: fixed. C76 changes a file in a linked skill. The link is a `../` path
  that doesn't end in `SKILL.md`, and the worktree has no copy. The review
  refuses, and the message gives the reason about the changed file and names the
  rubric, the skill, and the file with the link. O38 lists C76.

### TR-026 · MAJOR · fixed

- About: O57, C76
- Evidence: test-plan.md § Cases C76 left out two failures data-model.md lists: no
  metadata for the wfctl that's running, and a `direct_url.json` that doesn't match
  its hash in `RECORD`.
- Why it matters: code that looks the metadata up by name could judge one copy of
  wfctl by another copy's metadata.
- Response: fixed. C76 now has a valid `direct_url.json` with a changed URL, a
  running package with no metadata, and one with none while another wfctl on
  Python's path has it.

### TR-027 · MAJOR · fixed

- About: O17, O56, C29, C75, P1
- Evidence: test-plan.md § Cases had no path through a symbolic link, and
  data-model.md compares paths "after symbolic links are followed".
- Why it matters: code that compares the paths as text would accept a wfctl built
  from the checkout.
- Response: fixed. C29 names the editable folder through a link outside the
  checkout, and C75 does the same for the source folder. Both refuse, and P1 names
  both.

### TR-028 · MAJOR · fixed

- About: O56, O57, C72, C75, C76
- Evidence: test-plan.md § Cases had nothing that showed the printed command fits a
  pip install, or names the commit in the metadata.
- Why it matters: a user who installed wfctl with pip could be given a command that
  doesn't run, or be moved to another version.
- Response: fixed by C78, which checks the exact commands for each installer, for a
  missing `INSTALLER`, and for a damaged record. C72 now runs the printed commands
  for a pip install and a uv install. Which commands C78 checks for a wfctl built
  from the branch's commit is a narrower gap, TR-033.

### TR-029 · MAJOR · fixed

- About: O55, C73, Completion criteria
- Evidence: test-plan.md § Obligations O55 covered only `docs/reference.md`, and
  spec.md FR-021 also covers the release note.
- Why it matters: the release note is where a user learns, before upgrading, that a
  review can now refuse to start.
- Response: fixed. O55 names the release note, and C47 reads
  `changes/1488.change.md` for both points. The completion criteria require C47.

### TR-030 · MINOR · fixed

- About: O14, O53, C24, C71
- Evidence: test-plan.md § Cases C24 could be read as naming the branch under review
  as the trunk, and C71 can't pass in that clone.
- Why it matters: the author could remove a refusal that has to stay.
- Response: fixed. C24 says the branch's `trunk` names "another local branch, not
  the one under review".

### TR-031 · MINOR · fixed

- About: O58, C77
- Evidence: test-plan.md § Cases C77 didn't say that the saved copy is checked, and
  left `Fails before` blank.
- Why it matters: a test that checks only the version passes today.
- Response: fixed. C77 checks that the saved copy holds the older package's text,
  and is marked `yes`.

### TR-032 · MAJOR · open

- About: O56, C75
- Evidence: test-plan.md § Obligations O56 covers a package "whose metadata names
  the checkout, a folder, file, or Git repository inside it". § Cases C75 lists five
  sources: "a folder inside the checkout", the same folder through a symbolic link,
  a wheel inside it, a commit, and a Git repository in `vendor/wfctl`. None is the
  checkout itself. C29 covers only editable installs, and C72 uses `vendor/wfctl`.
  spec.md FR-022 says the package can't supply a skill if its metadata names "the
  checkout, a folder or file inside it". T18's example is `uv tool install .`, and
  the first three rows of the table in research.md R14 give "The checkout" as the
  source.
- Why it matters: a check such as `checkout in source.parents` is true for a folder
  inside the checkout and false for the checkout itself. data-model.md also says
  that for "the checkout's own repository, only the commit decides", so code could
  treat a source equal to the checkout as a case with no commit to refuse. Either
  one passes every planned case and accepts `uv tool install .`, with the branch's
  text and no warning. It matters only when the checkout holds wfctl's source and
  the trunk doesn't track the skill. wfctl's own repository tracks every skill it
  has today, so there it would take a skill the trunk doesn't have yet.
- Response: add one more source to C75, the checkout itself, as `uv tool install .`
  records it. If that checkout's path has a space, the test also shows that the
  address in `direct_url.json` is decoded before it's compared. contracts/cli.md
  shows this reason only with a folder's name, "at vendor/wfctl", so decide the
  words for the checkout itself when the test is written.

### TR-033 · MINOR · open

- About: O56, C75, C78
- Evidence: test-plan.md § Cases C78 checks the address for "a damaged record", "a
  changed file", and "a source in the checkout". It doesn't clearly include a wfctl
  built from the branch's commit, whose metadata does give a commit. contracts/cli.md
  § R9 to R12 item 4 says the address then names no commit, since the metadata
  "names the branch's own build". C75 has that setup. Its helper compares the
  message, but the plan says "C78 checks the text of the commands" and the helper
  restores the package without running them.
- Why it matters: code that names the commit whenever the metadata gives one, except
  for a damaged record, prints a command that installs the branch's build again. The
  user runs it, and `review start` refuses for the same reason.
- Response: have C78 say "for each of the three reasons about the checkout", and
  name the branch's commit as one of them.

## Disagreements

1. C75 starts the review when the source is "a folder in another worktree". This
   review reads that as a worktree outside the checkout. A worktree can also sit
   inside the `main` checkout, as `wt/` does in wfctl's own repository. If the
   review runs in that checkout, data-model.md's table refuses any folder inside
   it, while the sentence under the table says another worktree's package "isn't
   built from this branch". A refusal is the safe result there, and the trunk's
   copy avoids it, so this isn't counted as a gap.
2. This review reads "a commit that isn't on the trunk" as one that isn't on the
   trunk's branch on `origin`, since R10's message says "a commit that isn't on
   origin/main". `trunk_refs` in `wfctl/_review.py` also returns the local `main`
   when it exists, so the code should check only the `origin` ref. No case has a
   commit that's only on the local `main`. This isn't counted as a gap, since
   contracts/cli.md is clear, and wfctl already leaves commits on the local `main`
   out of a review.
