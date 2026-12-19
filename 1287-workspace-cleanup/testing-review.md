# Testing review: Test plan: Workspace cleanup removes merged worktrees after saving their work

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | bbac38aca4c19a1008ace42361c5e3367af8cd38 | test plan |
| spec.md | 0685d17c4a5acc646f90517d746beeb42e20fa46 | requirements |
| design.md | 0bb05d4572a09287f39efac7167a792bad0f8791 | design |
| plan.md | e3c26bb9860177558387e38aee8f0ae0adb41cb2 | plan |
| research.md | 1377a96d11bfcd85b5e7cf8e3b1e11ba16743835 | research |
| data-model.md | 542f81996448931cea9b81094785a9ae12f626a2 | data model |
| quickstart.md | b8865ace6b60ca836129c149951ff0d31f795217 | walkthroughs |
| contracts/cleanup-cli.md | 888669facfe8024f94e9f13a97ed9c50a50963dc | contract |
| contracts/worktree-remove-hook.md | c52c87ce7ee4929be1a8fdbdc41f0133ee295999 | contract |
| issue #1287 | 2b6a72045894d40e404a35c033e99bbd47ea2b8c | issue |
| docs/architecture/merged-worktree-read-from-git.md | 73464adeeb970129d9ab36d40f852e5355a2fc36 | record |
| docs/architecture/removal-hook-measures-branch.md | 7ee8f3e10e4531bfef1ae29cf9dad0db1355f42a | record |
| docs/architecture/design/1287-cleanup-saves-before-removal.md | ae624ed7e881cd06328b28ddffd9104bbd835a2e | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every file identity and the issue identity (`wfctl issue content 1287`) was recomputed and matches the plan's `Inputs` table. plan.md's "Revisions after plan review round 1" section was read and applied where it overrides research.md, including PR-003 (the hook measures every branch), and spec.md's Edge Cases line for an in-tree spec folder.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 9517800ee534c62540e13b06cc8670a797cd67b9
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O20 / C22
- Evidence: test-plan.md § Obligations O20 now lists C22, and § Cases C22 is "every worktree kept; the skill prints the summary and asks nothing", with O20 in its Shows cell.
- Why it matters: (was) nothing-removable path had no case.
- Response: Fixed by C22.

### TR-002 · MAJOR · fixed

- About: O14 / C23
- Evidence: test-plan.md § Cases C23 patches the module's command runner and asserts no argv starts with `git worktree remove` and none contains `--force`; O14 lists C1, C7, C23.
- Why it matters: (was) a fake workmux log could not see a direct git removal.
- Response: Fixed by C23.

### TR-003 · MAJOR · fixed

- About: O9 / C9
- Evidence: test-plan.md § Cases C9 now covers DIRECTORY differing, matching and from another path, VCS behind and at the tip, UNREADABLE origin, the release check offline, and a non-wfctl repository with an older and the latest version, and says every other case stops with its line and remedy. plan.md PR-005 matches those paths.
- Why it matters: (was) the silent-success paths were unshown.
- Response: Fixed by the C9 rewrite. A file added or deleted on one side of the DIRECTORY comparison is not named; it is a variant of "files differ" and not worth its own finding.

### TR-004 · MAJOR · fixed

- About: O22 / C21
- Evidence: test-plan.md § Obligations O22 now states one outcome, kept with "spec folder is inside the worktree", matching plan.md PR-002; C20 runs the hook on the in-tree folder and shows it does not stop.
- Why it matters: (was) two allowed outcomes and an unobservable hook.
- Response: Fixed by O22, C20 and C21.

### TR-005 · MAJOR · fixed

- About: O5, O23 / C24
- Evidence: test-plan.md § Obligations O23 and § Cases C24 run a plain `workmux remove` with the branch build installed and check the spec store remote for the measurement commit, with no cleanup involved.
- Why it matters: (was) the real hook chain was never run.
- Response: Fixed by C24. The failure path of the installed hook stays at C6, in process; that is acceptable since the installed build is the same code.

### TR-006 · MAJOR · fixed

- About: C13 / Assumptions
- Evidence: test-plan.md § Cases C13 now has five worktrees including one with an agent waiting on a tool and one with a later commit, and names real workmux with the branch build installed; C25 (W0) checks `workmux remove` with stdin closed. § Assumptions point at C25 and C13.
- Why it matters: (was) the two assumptions were unchecked.
- Response: Fixed by C13 and C25.

### TR-007 · MAJOR · fixed

- About: contracts/cleanup-cli.md / O24 to O28
- Evidence: test-plan.md § Obligations O24 to O28 add the workmux failure and timeout (C26), the unknown handle (C27), the exit codes, the no-removal path skipping the state push (C27), and one reason per kept line (C1, C4).
- Why it matters: (was) contract failure paths had no obligation.
- Response: Fixed. Two narrower gaps remain and are reported as TR-012.

### TR-008 · MAJOR · fixed

- About: O12, O13 / FR-013
- Evidence: test-plan.md § Cases C12 now also asserts neither file names `claude`, `.claude/`, `codex` or `copilot`; O12 lists C11 and C12.
- Why it matters: (was) "names no agent" was untested.
- Response: Fixed by C12.

### TR-009 · MAJOR · fixed

- About: SC-005
- Evidence: test-plan.md § Obligations O29 traces SC-005 to C24, which compares the removal time under the branch build and `main`'s build.
- Why it matters: (was) SC-005 untraced.
- Response: Fixed by O29 and C24.

### TR-010 · MAJOR · fixed

- About: P5
- Evidence: test-plan.md § Failure families P5 now applies and cites C18, the recheck right before each removal.
- Why it matters: (was) the `no` reason did not hold.
- Response: Fixed by the P5 row.

### TR-011 · MINOR · open

- About: O3, edge cases
- Evidence: test-plan.md § Cases C3 still uses 2 later commits only. The count's boundaries (1 commit, singular form) appear nowhere, and spec.md § Edge Cases lists a squash-merging repository and a state folder that is not its own repository, which no obligation names or withdraws. O19 covers only the spec folder.
- Why it matters: A wrong singular form or a miscount at the boundary passes; the two edge cases are unshown.
- Response: Add a 1-commit variant to C3, and name or withdraw the squash and state-folder edge cases.

### TR-012 · MINOR · open

- About: O26 / C1, C8
- Evidence: test-plan.md § Obligations O26 lists "the dry run exits 0 when the list printed", but its Cases cell (C26, C27, C8) holds no dry-run case; C1 does not claim the exit code. contracts/cleanup-cli.md step 5 says exit 1 when "the state push didn't fail" is false, and O8 and C8 say a busy store prints "not pushed" without saying whether the exit is 0 or 1.
- Why it matters: A command that exits 1 on a clean dry run, or one whose exit on a busy state store is whatever the code does, passes every case.
- Response: Name C1 in O26 with its exit 0, and say in C8 and O26 the exit expected when the state push is busy, from the contract or by asking the maintainer.
- Decides: maintainer, for the busy-store exit

### TR-013 · MAJOR · fixed

- About: O1, O5 / plan.md PR-001, PR-003
- Evidence: test-plan.md § Cases C5 now runs the hook once with the issue labeled `measure` and once with the label missing and checks both pushed commits hold `measurement.json`; C24 uses a worktree whose issue has no `measure` label; C2 adds the checkout the command runs from and a branch that merged `main` into itself and never merged back, which reads "not merged into main".
- Why it matters: (was) an unlabeled branch and a back-merge were not forced by any case.
- Response: Fixed by the C2, C5 and C24 refinements. C6 doesn't name the label, which is fine since it shows only the failure path.

### TR-014 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria says "The three walkthroughs ran at the final commit", but § Cases lists six walkthrough cases (C13, C14, C15, C22, C24, C25).
- Why it matters: A reader cannot tell which results `Implementation` must record, so one can be skipped.
- Response: Say "every walkthrough case" and list them.

### TR-015 · MINOR · open

- About: O30 / C28, O26
- Evidence: test-plan.md § Cases C28 has the removed-but-branch-moved variant ending "the branch stays and the report says why", and § Obligations O26 says `--remove` "exits 0 only when every given handle was removed". contracts/cleanup-cli.md step 5 says "Exit 1 otherwise" and spec.md FR-007 says only that the branch stays and the report says so. No source says whether a handle whose worktree is gone and whose branch stayed counts as removed.
- Why it matters: a test written from C28 pins an exit code and a line nobody decided, or leaves both unchecked, and either passes.
- Response: state the exit and the report line for that variant in C28 and O26, from the contract once it says, or ask the maintainer.
- Decides: maintainer

### TR-016 · MINOR · open

- About: O30, O14 / C1, C13, C28
- Evidence: test-plan.md § Cases C23 asserts no `git worktree remove` and no `--force`, and C28 uses a fake workmux, but no case asserts the argv is `remove -k <handle>`. The plan's own Assumptions say the plain form aborts with exit 0. C13 (real workmux) says "the first is removed" and does not say the branch is gone afterward, so the branch deletion (O30) is shown only against the fake. C26 does not say the branch stays when `workmux remove` fails.
- Why it matters: code that ran plain `workmux remove` passes every fake-based case, since the fake can accept it, and a branch deletion that fails against real git or real workmux shows nowhere.
- Response: have C1's or C28's fake log argv and assert `remove -k <handle>`, add "the branch is gone" for the removed worktree to C13, and add "the branch stays" to C26.

## Disagreements

None.
