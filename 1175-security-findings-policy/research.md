# Research: Review reports stay local unless the project allows sync

Each answer below was checked on 2026-12-15 against f4b999bf, or in a throwaway repository with its own upstream.

## R1: Can reviewers write to the private folder?

**Decision**: Reviewers write straight to the private folder, and `wfctl relay` stays as the fallback.

**Rationale**: A Claude subagent in auto mode wrote a file under `$XDG_STATE_HOME/wfctl-private` with its Write tool. The user's settings list only `~/.local/state/wfctl` as an extra folder, so the write didn't depend on that list. A Codex reviewer runs with `--sandbox read-only` in this repository, so it can't write to any folder. The agent already saves its report with `wfctl relay`.

**Not shown**: The test ran in auto mode only. In a mode that asks about writes outside the listed folders, a reviewer may be denied and fall back to `wfctl relay`. Case C27 runs a Claude and a Codex reviewer on the installed skills.

**Alternatives considered**: Adding the private folder to the user's Claude settings. We didn't choose this because the write works without it, and `settings-edit-asks-first` would add a prompt.

## R2: How does the store leave reports out of a commit?

**Decision**: The store runs `git add -A` as it does today, lists what's staged, and unstages each added or changed report (using `git reset -q -- <paths>`). A deleted report stays staged.

**Rationale**: A report can already be staged when the store starts (I6), and an exclude pattern on `git add` doesn't unstage it. Unstaging handles both cases with one step. In the throwaway repository, it left out a staged report and an unstaged one, and kept a deletion and `run.json`. The form without `HEAD` also works in a repository with no commits.

**Alternatives considered**: Exclude patterns on `git add`. `1175-one-release-check.md` found they also leave out a deleted report, and the clarified spec commits the deletion.

**Known result**: If the user edits a report that's already tracked, the edit stays uncommitted, and git refuses to rebase over it. `plan.md` § Edited reports that are already tracked says how the store keeps the edit.

## R3: How does the store find reports in unpushed commits?

**Decision**: The command in `plan.md` § Unpushed commits, run on what each push address lacks. Any status that isn't made only of `D` on a report's path counts.

**Rationale**: The listing named a report that a later commit had deleted, which the push would still send. These options close gaps in it:

1. `log.showRoot=true`, because a user who sets it to `false` hides every file in the first commit.
2. `--diff-merges=combined`, because git lists no files for a merge commit by default. `-m` listed the upstream's own reports after a merge, so every later store stopped.
3. `--no-renames`, so a report moved to another path shows as a deletion and an addition.
4. `--no-replace-objects` and `log.showSignature=false`, because a replace ref or a printed signature hid a report.
5. `--format=/%H`, so each path comes with the commit that changed it.

If the upstream branch doesn't exist yet, the range is every commit on the branch.

## R4: When does the store check, given that it can rebase?

**Decision**: The store checks what a push would send before it rebases, and again on the rebased commit. It asks GitHub at most twice in one run: before it builds the report commit, and again right before it pushes that commit.

**Rationale**: A rebase gives commits new ids, and FR-012 says wfctl never rewrites a commit it stops on, so the first check comes before it. A rebase can also bring in a report another machine sent. In a throwaway repository, the push then carried that report to a push address that didn't have it, so the check runs again.

## R5: How does the store ask GitHub?

**Decision**: It runs `gh api --hostname github.com repos/<owner>/<name> --jq .visibility` with the store's network timeout. Only the answer `private` allows sync.

**Rationale**: `--hostname` stops `GH_HOST` from sending the question to another server. `git remote get-url --push --all` already applies `url.<base>.pushInsteadOf`, so the store checks the address git would push to. Three address forms count as GitHub: `https://github.com/o/r`, `git@github.com:o/r`, and `ssh://git@github.com/o/r`, each with or without `.git`. Everything else is not confirmed, including an SSH alias and `ssh.github.com`.

## R6: Which project does a report in the state repository belong to?

**Decision**: The store joins the report's path to the repository's top folder and reads the first folder under `$XDG_STATE_HOME/wfctl`. If `WFCTL_STATE_DIR` is set, reports stay local.

**Rationale**: The state repository's top folder can be `$XDG_STATE_HOME/wfctl` or one branch's state dir, and the full path names the project in both. A pinned folder serves every project and branch, and its paths name neither. The store can't show that a report there belongs to the current project, so FR-010 rules it out.

**Alternatives considered**: Treating every report in a pinned folder as the current project's. We didn't choose this because it would send another project's reports (I7). #1212 is adding the project and branch inside a pinned state dir, and the rule can be relaxed once it merges.

## R7: Where does the sync setting's validation go?

**Decision**: The key and its check go in `wfctl/core/_private.py`. `trunk_security_findings` in `wfctl/_review.py` becomes `trunk_allows`, which takes the name of the setting.

**Rationale**: The accepted `1175-review-folders-value.md` keeps `_paths.py` unchanged, because #1212 and #1207 both edit it. `trunk_allows` keeps every refusal the accepted threat model lists, so both settings get the same protections (FR-007).

## R8: How do tests stay away from the real private folder?

**Decision**: An autouse fixture in `tests/conftest.py` points the private folder at the test's `tmp_path`.

**Rationale**: Most tests set `WFCTL_STATE_DIR` and leave `XDG_STATE_HOME` alone. The private folder comes from `XDG_STATE_HOME`, so without the fixture, a test that records findings would write to the developer's own folder.
