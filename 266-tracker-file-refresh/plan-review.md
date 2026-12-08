# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 73a851103ad0d655fa1d1f9f42e0eadb929f6125 | technical strategy |
| spec.md | 17ae3e14093e001955ea4307ee8f9e36209323cf | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 788df702a9a9cab01d624370c3c6fcd01dc88794 | design-record index |
| docs/architecture/design/266-backend-dir-placeholder.md | 1b37fed645346f2dcb00700b40a7df02622e1049 | design record |
| docs/architecture/design/266-github-copies-retired.md | b6e610634aea19cf59aac9eb7837df45ec2bd7ec | design record |
| docs/architecture/github-backend-is-built-in.md | 4bd779cc69f753ad5aba25a728efa5c59b9adb99 | design record (level 2) |
| docs/architecture/deletion-follows-recorded-files.md | a6e185379f41b0e5b462eb91c28a04f6c21522d9 | design record (level 2) |
| research.md | eb717869e1675ab391bf57d0e4d2cda94387d0e0 | planning evidence |
| data-model.md | af37ff726222814bcead7f263fd9992c75f4e8b8 | planning artifact |
| quickstart.md | 1e656f762081f2426e7a2b81b6a0e923025352c4 | planning artifact |
| contracts/cli.md | 0a19c51ad1aaa5360ebfac0e1e022c98cf7a85d2 | planning artifact |
| test-plan.md | 362cde5c7c646f0b8a742d01e62f7c551b2d4d05 | test plan |
| plan-review.plan.md | 21b93a1e15dbdb525f504ec847041945c05151e2 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md` row (21b93a1e…), so the copy was diffed against `plan.md`.
- Changed since the earlier report: `plan.md §Source Code` (new `__init__.py` export, `builtin_backend_dir`, all five scripts 100755, board ⚠ on stdout, shipped-versions constant, uninstall rule, gitignore skip, prompt text, more skills, `AGENTS.md`, `tests/conftest.py` fixture, five more test files), `§Phase 0 and Phase 1` (six research choices) and `§Complexity Tracking` (the blob-id constant). Reviewed together with every section that refers to them.
- Inputs re-read in full because their identity changed or the invoking command named them: `spec.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `test-plan.md`, `docs/architecture/design/266-github-copies-retired.md` (revised and committed), and `docs/architecture/github-backend-is-built-in.md`, whose identity changed during this review by one `accepted` Log line (commit 9eb9d7da) and no text change. The whole of `plan.md` was reviewed against each. `design.md`, `quickstart.md`, `266-backend-dir-placeholder.md` and `deletion-follows-recorded-files.md` match the earlier report.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification (test plan read against the spec with the verification lens)
- Conditional lenses: security and reliability applied, since the change deletes and moves files in a consuming repository on an unattended install, changes what `uninstall-skills` restores, and changes which scripts a verb executes
- Accepted records in force: `wfctl arch context` for contexts install-and-drift and trackers; `contexts-are-packages`, `deletion-follows-recorded-files`, `a-rule-is-expressed-as-a-check`, `layer-model` and `github-backend-is-built-in` read against the plan
- Existing code inspected: `wfctl/tracker/_tracker.py` (`_run_write` stdout and stderr handling, module docstring), `wfctl/tracker/__init__.py` (`_LAZY`, `__getattr__` caching into `globals()`), `wfctl/cli.py` (`--tracker` help text, first-install prompt and skip message, GitHub copy loop, carry-forward, orphan diff and prune, `gitignore_targets`, `uninstall_skills_cmd`, `tracker-check` help, `issue` and `change` help), `wfctl/agents/trackers/*` with `git ls-files -s`, `wfctl/agents/trackers/github-board.sh`, `wfctl/agents/skills/opening-a-change/SKILL.md:694`, `wfctl/agents/skills/start-session/SKILL.md:77` and `references/rationale.md:132`, `.workmux.yaml:85-90`, `.github/workflows/ci.yml` (test job checkout), `git log` over `wfctl/agents/trackers/`, and the tests that name a `github` tracker (`tests/test_issue_check.py`, `test_change_cli.py`, `test_review_rename.py`, `test_pipeline_payload_snapshot.py`, `test_spec_root.py`, `test_install_skills.py`, `test_bundle.py`)
- Reviewers: the lenses above, run in sequence by one agent in a fresh context
- `test-plan.md` identity is the one read before this review replaced its `## Assessment` section, so the file's identity differs after this run

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 9

No BLOCKER findings identified in this review. Of the 15 earlier findings, 13 are fixed, including the BLOCKER PR-001 and all four MAJOR findings; PR-007 and PR-011 stay open in narrower form. Seven findings are new. The one open MAJOR, PR-016, is that the case guarding the shipped-versions constant reads full `git log` history, while CI's test job checks out one commit. The other new findings are about that constant's test contradicting "never grows", existing tests the plan doesn't inventory, `design.md` still describing the old backup rule, the test seam's lazy-export cache, the board warning's order against the closed-issue rule, and `doctor`'s rename advice.

## Findings

### PR-001: `uninstall-skills` deletes the original the retirement restored

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-009`: uninstall moves a kept backup back "when nothing is there", and "MUST leave both files and print a warning naming the backup when something is"; `§Edge Cases`, the answered bullet, now ends the same way
  - `data-model.md §Manifest item` rule 5 and `research.md §4 Uninstall`: a `retired` item whose path exists (`os.path.lexists`) skips `_remove_recorded` and prints the warning
  - `contracts/cli.md §wfctl uninstall-skills` gives the line; `plan.md §Source Code` "uninstall: retired record never overwrites its path"
  - `test-plan.md` O29 and C19 now run `uninstall-skills` after the answered edge case and assert both files and the warning
- Finding: The earlier plan let uninstall unlink the restored original. Uninstall now leaves an occupied path alone for a `retired` item.
- Why it matters: It was the one path that lost a file wfctl didn't write.
- Suggested response: Fixed by FR-009, data-model rule 5, research §4 Uninstall and C19.
- Corroborated by: architecture and boundaries, adversarial implementation, verification

### PR-002: Every real upgrade takes the "differs" branch

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-009`: "edited" means matching no version wfctl ever committed; `§SC-003`: a past release's bytes leave zero backups
  - `266-github-copies-retired §Decision` step 1 and `§Considered`, last bullet; `research.md §4` step 4; `data-model.md §Shipped versions`; `plan.md §Complexity Tracking`
  - `test-plan.md` C10 now writes each file from an earlier commit, and C23 checks the constant against `git log`
- Finding: Comparison is now against every committed blob id, so a past release's unedited copy is deleted without a backup.
- Why it matters: It removed the stale-backup outcome the 2026-10-08 amendment of `deletion-follows-recorded-files` turned down.
- Suggested response: Fixed. PR-016, PR-017 and PR-019 cover what the fix left behind.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-003: The board warning goes to stderr, which `wfctl issue start` discards on exit 0

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md §5`: the ⚠ line goes to stdout "because `_run_write` passes stdout through and prints stderr only on a non-zero exit", which `wfctl/tracker/_tracker.py` `_run_write` confirms
  - `contracts/cli.md §wfctl issue start|stop`: "On stdout"; `plan.md §Source Code`: "⚠ line on stdout"
  - `test-plan.md` C26 runs `wfctl issue start` through dispatch and asserts the line in its output
- Finding: The warning now reaches the user, and a case observes it through the command.
- Why it matters: SC-005's line was invisible where the spec places it.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation, verification

### PR-004: Test fixtures that name the tracker `github` will start running the real backend

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §6` names the six test files and a `stub_github_backend` fixture in `tests/conftest.py` that patches `wfctl.tracker._tracker.builtin_backend_dir`
  - `plan.md §Source Code` lists `tests/conftest.py` and the five extra test files; `test-plan.md §Assumptions` relies on the fixture
  - `grep` over `tests/` for a `github` tracker finds the same six files plus `test_tracker.py` and `test_bundle.py`, both already in the plan
- Finding: The affected tests are named and given one seam, so none reaches a real `gh`.
- Why it matters: It was suite breakage in files the plan didn't list.
- Suggested response: Fixed. PR-018 covers the `test_install_skills.py` tests that depend on the copy itself, and PR-020 a hazard in the seam.
- Corroborated by: adversarial implementation, dependency and feasibility

### PR-005: No case runs the retirement under `--prune`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O26 and C24: C11's setup under `install-skills --prune --yes`, asserting the backup and the `retired` record
- Finding: The flag that would lose an edit now has a case.
- Why it matters: It is the failure `266-github-copies-retired` exists to prevent.
- Suggested response: Fixed.
- Corroborated by: verification

### PR-006: FR-015 asks every script to be executable, and two are not

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §2`: the move sets 100755 on `github-change-branch.sh` and `github-issue-parent.sh` (both `100644` in `git ls-files -s` today); `plan.md §Source Code` "all five scripts 100755"
  - `test-plan.md` O15 and C27 assert 100755 for all five in `git ls-files -s`
- Finding: The plan sets the bit, and C27 catches a script committed without it.
- Why it matters: The requirement and its case now agree.
- Suggested response: Fixed.
- Corroborated by: verification

### PR-007: A kept below-symlink item has no stated place in the new manifest

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §Edge Cases`, `research.md §4` steps 1 and 2, `data-model.md §State transitions` and `test-plan.md` C20 now separate a path that is a symlink (link removed) from one below a symlink (left, ⚠), which fixes the first half of the earlier finding
  - `research.md §4` step 1: "keep the item unchanged, so the next install tries again"; the closing paragraph: "It removes the handled paths from `prior_layer_items`"
  - `wfctl/cli.py` orphan diff: an item left in `prior_layer_items` whose path isn't in `items` is an orphan, marked `orphaned` without `--prune`; `items` is rebuilt from the plan
- Finding: Nothing says the kept item is appended to `items`. If it's taken out of `prior_layer_items` and not appended, the record is lost. If it's left in `prior_layer_items`, the orphan diff marks it `orphaned` and `doctor` reports a GitHub backend file as orphaned, which FR-012 forbids. Only appending it to `items` gives the behavior the spec describes.
- Why it matters: Two readings of "keep the item unchanged" give different manifests, and C20's "keeps its item" may pass with an `orphaned` flag added.
- Suggested response: Say in `research.md §4` step 1 that the item is appended to `items` unchanged and the path counts as handled, and have C20 assert the item has no `orphaned` key.
- Corroborated by: adversarial implementation

### PR-008: The retirement steps never delete an unchanged copy

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §4` step 4: "If it's in the set, delete the file"
- Finding: The delete is now a step.
- Why it matters: Following the steps literally no longer fails C10.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-009: The unused-copy notice's condition disagrees between the contract and the data model

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-012`: tracker is `github` and "no live item records it", a `retired` record doesn't count; `contracts/cli.md §wfctl doctor` and `data-model.md` rules 2 and 4 say the same
  - `test-plan.md` O28 and C13 cover a `jira` repository getting no notice
- Finding: The condition and the tracker gating now agree across the artifacts.
- Why it matters: Both artifacts now ask for the same `doctor` code.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-010: Two contract lines don't match the code or the spec

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/cli.md §install-skills` now quotes the real prompt, `No issue tracker configured. wf-skills ships a GitHub backend (.agents/trackers/github.json, via the \`gh\` CLI).`, which `wfctl/cli.py` prints in the first-install branch
  - The removal line reads `Removed 6 github tracker files` in `spec.md §User Story 2`, `contracts/cli.md` (with `file` for a count of 1) and `test-plan.md` C10
- Finding: The contract names a line that exists, and the three artifacts spell the removal line alike.
- Why it matters: C9 and C10 no longer assert text the contract doesn't produce.
- Suggested response: Fixed.
- Corroborated by: verification

### PR-011: C18's grep misses most of the text FR-016 now lists

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §FR-016` now names `opening-a-change`, `start-session`, the install prompt and help text, and `AGENTS.md`, which fixes the first half of the earlier finding
  - `test-plan.md` C18: `grep -rn "trackers/github\|tracker github"` over every text FR-016 lists, then read each hit
  - Text that pattern doesn't match: `wfctl/agents/skills/opening-a-change/SKILL.md:694` (`--tracker <name>     # \`github\` for the shipped backend`), `start-session/SKILL.md:77` and `references/rationale.md:132` (`--tracker <name>`), and the `--tracker` help text in `wfctl/cli.py` (`'github' (ships)`, "a bare install still delivers a file of that backend the repo is missing")
  - The help text change appears in neither `contracts/cli.md` nor any obligation; O23 covers the prompt only
- Finding: C18 reads only the hits of a pattern that three of the named skill passages and the `--tracker` help text don't contain, so it can pass while they still describe a copied backend.
- Why it matters: Shipped instructions contradicting the environment is failure family P11, the one C18 claims.
- Suggested response: Widen C18's pattern to `--tracker\|trackers/` and read each file FR-016 names in full, and add the `--tracker` help text change to `contracts/cli.md`.
- Corroborated by: requirements and traceability, verification

### PR-012: The board script's second `--jq` pass needs a tool the script doesn't have

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md §5`: one `--jq` filter emits either the ids line or a `NOCOL` line, with no standalone `jq` and no second API call
- Finding: The single filter avoids both dependencies.
- Why it matters: No new tool dependency slips in.
- Suggested response: Fixed. PR-021 covers the new line's order against the script's other exits.
- Corroborated by: dependency and feasibility

### PR-013: No case runs `tracker-check github` against the built-in copy

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md §3`: `tracker-check` now calls the loader; `test-plan.md` O27 and C25 run `wfctl tracker-check github` with no `.agents/trackers/`
- Finding: FR-006's second half now has a case.
- Why it matters: The command no longer keeps its own path.
- Suggested response: Fixed.
- Corroborated by: verification

### PR-014: The plan doesn't say how `cli.py` reaches the built-in folder

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `research.md §1` and `plan.md §Source Code`: `builtin_backend_dir()` re-exported lazily from `wfctl/tracker/__init__.py`; `data-model.md §Shipped versions` puts the constant in `cli.py`
- Finding: The export is named.
- Why it matters: `cli.py` stays inside `check_imports.py`'s rules.
- Suggested response: Fixed. PR-020 covers a test hazard of the lazy cache.
- Corroborated by: architecture and boundaries

### PR-015: Committed copies, and a crash mid-retirement, are unaddressed

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §Edge Cases`, last bullet: committed copies are removed and `git status` shows the deletions
  - `research.md §4`: the crash window is stated, compared with today's copy, and accepted
- Finding: Both cases are now stated.
- Why it matters: Neither is a surprise to an implementer or a user.
- Suggested response: Fixed.
- Corroborated by: security and reliability

### PR-016: The shipped-versions case needs full git history, and CI's test job checks out one commit

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `test-plan.md` C23: "rebuild each file's set from `git log --format= --raw -- wfctl/agents/trackers/<f> …` and compare with the constant"; `research.md §4`: "A test rebuilds the set from `git log` and compares, so a missed version fails CI"; `266-github-copies-retired §Verification`
  - `.github/workflows/ci.yml` `test` job: `actions/checkout@v4` with no `fetch-depth`, so a depth-1 clone; only `release-note` and `tag` set `fetch-depth: 0`
  - `git log` over `wfctl/agents/trackers/` here: 13 versions of `github.json`, 5 of `github-board.sh`, 1 or 2 of each other script
- Finding: In a depth-1 clone, `git log` sees one commit, so the rebuilt set holds one id per file. C23 then fails on every CI run against a 13-id constant, or, if written as a subset check or skipped when shallow, never checks anything in CI. The plan changes no workflow, and the `AGENTS.md` definition of done counts the CI run.
- Why it matters: The constant is what keeps SC-003's "zero backups for a past release's bytes" true, and its only guard can't run where the bar is measured. A version missed in the constant backs up and records wfctl's own copy as an edit.
- Suggested response: Either add `fetch-depth: 0` to the `test` job in the plan, or make C23 read a fixed list of commits with `git show <sha>:<path>`, which needs those commits present too, or have C23 fail loudly on a shallow clone and run in a job that has history. Say which in `research.md §4` and `test-plan.md`.
- Corroborated by: dependency and feasibility, verification

### PR-017: C23 reads the new path's history, so the "never grows" constant changes with every backend fix

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `data-model.md §Shipped versions`: "It never grows, since wfctl no longer copies these files"; `266-github-copies-retired §Decision`: "The set is fixed"
  - `test-plan.md` C23: the `git log` paths include `wfctl/tracker/backends/github/<f>`
- Finding: Versions under the new path were never copied into a repository, so they don't belong in the set. Including them makes every future fix to the built-in backend, the change this feature exists to ship, fail C23 until someone adds an id that no recorded copy can hold.
- Why it matters: The case and the data model disagree, and the case taxes the workflow the feature is for.
- Suggested response: Limit C23 to `wfctl/agents/trackers/<f>`, the only path that was ever copied.
- Corroborated by: verification

### PR-018: Tests in `test_install_skills.py` that depend on the copy aren't inventoried

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` C9 withdraws two named tests and `§Completion criteria` names only "C9's withdrawn tests"
  - `tests/test_install_skills.py` also has `test_doctor_reports_a_tracker_file_the_backend_no_longer_ships`, `test_doctor_is_silent_when_the_bundle_loses_a_tracker_file_the_constant_names` and `test_doctor_reports_a_tracker_file_of_a_backend_that_is_no_longer_recorded` (they monkeypatch `wfctl.cli._GITHUB_TRACKER_FILES` and exercise the dropped-tracker scan the plan removes), `test_a_bare_install_says_nothing_about_a_backend_it_cannot_fill`, `test_a_bare_install_does_not_write_through_a_dangling_backend_symlink`, `test_a_bare_install_leaves_a_hand_edited_backend_file_alone`, `test_a_later_bare_install_keeps_the_backend_on_record`, and tests asserting `.agents/trackers/github.json` exists after install (around lines 1416-1439 and 3789)
- Finding: About ten existing tests assert the copy loop, the #260 fill branch, the carry-forward or doctor's GitHub scan, which the plan removes. The test plan doesn't say which are withdrawn, which change, and which behavior each now asserts.
- Why it matters: An implementer either deletes them case by case without a record, or keeps adjusting them to pass, and a deleted test can take a still-wanted assertion with it, such as the dangling-symlink one that C20 only partly replaces.
- Suggested response: List each affected test in `test-plan.md` as withdrawn, changed (to which obligation), or kept, beside C9.
- Corroborated by: verification

### PR-019: `design.md` still says an unedited older copy is backed up

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md §What the user sees`: the backup line "is true in both cases it covers: an edited copy, and an unedited copy from an older release"; level-3 consequence 2: "a comparison against the built-in copy"; `§Structure` Assumed: "Backing up an unedited copy from an older release is acceptable noise"; `§Software design decisions` bullet for `266-github-copies-retired`: "backing up a copy that differs from the built-in one"
  - `spec.md §FR-009`, `§SC-003`, the revised `266-github-copies-retired §Decision` and `research.md §4` step 4: a past release's bytes are deleted with no backup
- Finding: The design index still describes the rule PR-002 replaced. The spec and the governing record agree with each other, so this doesn't block, but `design.md` is what `analyze` and a later reader take as the design summary.
- Why it matters: A reader of `design.md` alone would build the comparison against the current copy.
- Suggested response: Update the four passages in `design.md` to the any-committed-version rule.
- Corroborated by: requirements and traceability

### PR-020: The test seam patches a name the lazy re-export caches

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md §6`: tests monkeypatch `wfctl.tracker._tracker.builtin_backend_dir`; `research.md §1`: `cli.py` calls the lazily re-exported `wfctl.tracker.builtin_backend_dir` for "the retirement step's comparison, `doctor`'s notice, and `tracker-check github`"
  - `wfctl/tracker/__init__.py` `__getattr__`: the first access stores the value in `globals()`, where monkeypatch's undo never reaches
  - `research.md §4` compares against the blob-id constant, not the built-in folder, and `§3` routes `tracker-check` through the loader
- Finding: A test that applies the fixture and is the first to touch `wfctl.tracker.builtin_backend_dir` caches the stub for every later test in the process, and a test touching it first gets the real folder whatever it patched. Separately, §1 lists callers in `cli.py` that §3 and §4 no longer need.
- Why it matters: Order-dependent tests, and an unneeded public name if no caller in `cli.py` remains.
- Suggested response: Name the `cli.py` callers that actually need the folder (the `doctor` notice needs only the tracker name and the manifest), and have the fixture patch both `wfctl.tracker._tracker.builtin_backend_dir` and `wfctl.tracker.builtin_backend_dir` with `raising=False`, or have `cli.py` call through the module.
- Corroborated by: adversarial implementation

### PR-021: The `NOCOL` warning's order against the closed-issue rule and the `--only-from` guard is unstated

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `wfctl/agents/trackers/github-board.sh`: the closed-issue exit and the `--only-from` guard run only after a matching option was found; its header promises exit 0 with no write for a closed issue
  - `research.md §5`: on a `NOCOL` line the script prints the ⚠ line and exits 0, with no mention of `state` or the guard; `spec.md §FR-014` covers `start` and `stop`
- Finding: As written, `wfctl issue stop` on a closed issue, or on an issue already moved past the guard column, prints `⚠ … no column "Todo"` on a board missing that column, where today it prints the closed ℹ line or nothing.
- Why it matters: Two implementers would order the checks differently, and one of them warns on every teardown of a closed issue.
- Suggested response: Say whether the `NOCOL` line carries the issue state and goes through the closed check and the guard first.
- Corroborated by: adversarial implementation

### PR-022: `doctor`'s advice to rename an unused `github.json` leads to a backend whose scripts are gone

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `contracts/cli.md §wfctl doctor` and `spec.md §User Story 3`: "Delete it, or rename it to use it as a custom backend."
  - An unused `github.json` is a pre-upgrade config (committed, or the original FR-010 restored), whose verbs name `.agents/trackers/github-board.sh` and the other scripts; `research.md §4` deletes those scripts when recorded
  - `research.md §3`: a custom backend resolves `{backend_dir}` to `.agents/trackers/`, where the scripts no longer are
- Finding: A user who follows the notice gets a custom backend whose `start`, `stop`, `create`, `state`, `parent` and `branch` verbs fail on a missing script.
- Why it matters: The notice is the one piece of guidance the change gives about the leftover file, and following it breaks those verbs, where a hook swallows the failure.
- Suggested response: Have the notice say the renamed backend also needs its scripts, or point at `/scaffold-tracker`, and state the case in the spec.
- Corroborated by: security and reliability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Source Code (`_tracker.py`); research.md §1, §3 | covered |
| FR-002 | plan.md §Source Code; research.md §3 | covered |
| FR-003 | research.md §3; data-model.md §Backend | covered |
| FR-004 | research.md §3 | covered |
| FR-005 | research.md §3 | covered |
| FR-006 | plan.md §Source Code (tracker-check uses the loader); research.md §3 | covered |
| FR-007 | plan.md §Source Code (copy loop, fill branch removed) | covered; PR-018 |
| FR-008 | research.md §4 | covered; PR-007 |
| FR-009 | research.md §4, §4 Uninstall; data-model.md §Shipped versions, §Manifest item | covered; PR-016, PR-017 |
| FR-010 | research.md §4 steps 4 and 5 | covered |
| FR-011 | plan.md §Constitution Check; data-model.md rule 2 | covered |
| FR-012 | plan.md §Source Code (doctor); data-model.md rules 2 and 4 | covered; PR-007, PR-022 |
| FR-013 | design.md §Structure; plan.md §Source Code | covered |
| FR-014 | research.md §5 | covered; PR-021 |
| FR-015 | research.md §2; plan.md §Source Code | covered |
| FR-016 | plan.md §Source Code | PR-011 |
| SC-001 | plan.md §Summary | covered |
| SC-002 | research.md §4 | covered; PR-007 |
| SC-003 | research.md §4; data-model.md §Shipped versions | PR-016 |
| SC-004 | data-model.md rule 3 | covered |
| SC-005 | research.md §5 | covered |

## Assumptions challenged

- "A test rebuilds the set from `git log` … so a missed version fails CI" (`research.md §4`). Not in CI's depth-1 test checkout (PR-016).
- "It never grows" (`data-model.md §Shipped versions`). True of the set, contradicted by C23's paths (PR-017).
- "No repository installed a GitHub copy from an uncommitted build" (`spec.md §Assumptions`). Plausible; `install-skills --from <path>` copies from a source tree that may be uncommitted, and the spec already accepts the extra backup that results.
- A recorded copy's bytes equal the committed blob. Holds: the copy loop copies the bundle file unchanged, and the repository has no `.gitattributes`, so no line-ending filter rewrites the blob.
- "The gitignore pass skips `retired` items" (`research.md §4`, `plan.md`). `gitignore_targets` is built from the plan's rows, not from `items`, so a `retired` item never reaches it. The rule holds by construction, and C21's assertion can't fail on it.
- `github` as a reserved name is safe for the suite. Holds with the fixture (PR-004 fixed), subject to the cache hazard in PR-020.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The revision answers each earlier finding in the artifact that owns it: the uninstall rule in FR-009, data-model rule 5 and the contract; the comparison rule in the level-3 record with the alternative it beat written down; the stdout choice with the `_run_write` reason.
- Comparing blob ids, which the manifest never had to store, keeps the fix free of new manifest state beyond `retired`.
- `{backend_dir}` stays reserved, and the test seam is a monkeypatch rather than an environment variable, with the reason (`266-backend-dir-placeholder`) written into research §6.
- `.agents/trackers/` stays out of doctor's disk scan, so an unrecorded custom backend never reads as abandoned.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
