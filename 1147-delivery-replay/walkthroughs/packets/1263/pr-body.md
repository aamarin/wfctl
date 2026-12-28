# Pull Request

## Summary

wfctl keeps each branch's session state in a folder that a user can sync to a Git repository of their own. Previously, the review reports were in that folder too, and a report can describe a security problem before it's fixed. If the state repository was public, `wfctl store state` published every report. The worktree removal hook did the same with no command typed.

Review reports and held security findings now stay in a private folder on the machine that wrote them, and `wfctl store state` never sends them. The rest of the state still syncs.

This is a partial delivery of #1175, which stays open. Its criterion for syncing reports to one repository that GitHub confirms is private isn't met: no report syncs yet. #1261 covers that work.

### Before / After

```
Before
  reviewer ──► state dir: reports + run.json ──► wfctl store state ──► any remote

After
  reviewer ──► private folder: reports, held findings      (never sent)
  wfctl ─────► state dir: run.json, counts, handoff ──► wfctl store state ──► remote
                                                          │
                                                          └─► an unpushed commit holds
                                                              a report: push nothing
```

| `wfctl store state` runs when | Reports | Rest of the state | Exit |
| --- | --- | --- | --- |
| `sync_security_findings` is off or missing | Stay, with no message | Pushed | 0 |
| The trunk sets it to `true`, and there are reports | Stay, and the store says why | Pushed | 1 |
| An unpushed commit already holds a report | Stay | Not pushed, and the store lists the reports | 1 |

## Capabilities delivered

- A user with a public state repository no longer publishes review reports.
- `wfctl review start` creates a private folder that only the user can read and tells each reviewer where to write. It refuses a folder that a repository could commit, or a link that leads out of the private folder.
- `wfctl review hold` saves a security finding that the project doesn't let wfctl file, so the agent doesn't choose where it goes.
- The store pushes only to addresses it checked, and it refuses to push if an unpushed commit holds a report. If the remote changes between the check and the push, it refuses that push too, so it can't put back a report you removed or replace newer commits.
- The store no longer prints a remote's address or git's own error, since either can hold a password. It names the remote and the cause, or a command that shows the error.

## Limitations and decisions

**Reports don't sync yet.** The maintainer decided on 2026-12-16 to turn off sync until wfctl can guarantee where a push goes. Reports don't reach your other machines, and deleting a codespace deletes its reports. If a project sets `sync_security_findings`, the store says that this version doesn't send them.

**Known limits:**

1. With sync on, a store run from the trunk's own checkout or with a detached HEAD tells you to sync from a branch, which can't work, and it doesn't exit 1 for the reports. The reports still stay on the machine. `docs/reference.md` describes this, and #1261 covers the fix.
2. Any file in a folder called `reviews` or `held-findings` is no longer backed up, such as source code saved from a removed worktree. The store lists each folder it left out. The maintainer accepted this in favor of preventing disclosure.
3. Reports that were already pushed stay in that repository's history.
4. Your own git settings or the remote's server can still make git contact an address wfctl didn't check. No report goes with it. #1261 covers this too.
5. After Ctrl-C during a rebase, you run `git rebase --abort` in the state repository before the next store, as on `main` today. #1261 covers this.
6. Only the state store and the check of the trunk's security settings stop repeating git's output. Some other commands still repeat it, as they do on `main` today. #1264 covers them.
7. The help text for `wfctl store state` and `wfctl check config` doesn't mention the new behavior or the new setting. #1261 covers this.
8. If you edit an old report that's still in the state repository, and save it again at the moment the store sets the edit aside, that last save is lost. It only happens when the remote has new commits. #1266 covers this and four related cases.
9. If one of several push addresses fails, the next store doesn't retry it until something changes, as on `main` today. #1002 covers this.

**Decisions that differ from the plan:**

- T024 says to stop when the tracking ref is outside `refs/remotes/`. The store leaves such a ref alone and stops only for a local branch, because a custom fetch refspec such as `refs/custom/` (#1000) has to keep working.
- If `GIT_DIR` or a variable like it is set, the store keeps reports local and says so, since git would answer for another repository. No planning file asks for this.

**Accepted by the maintainer:**

- Three commits hold a test and its fix together, instead of the failing test first: 9f3fda89, fb823829, and e399092d. Run on the code before each commit, the new tests fail, and they pass after it. For 9f3fda89, 5 failed before and 37 passed after. For e399092d, 1 of 2 failed before and both pass after.
- The plan's manual check with a Claude and a Codex reviewer in one run wasn't done, because no Codex reviewer was available.

## Validation

- `uv run wfctl verify` passed at 10afee72: 12,158 tests, `ruff`, `mypy`, the release note check, and the import check. `wfctl check config` and `wfctl doctor` are clean.
- `tests/test_report_sync.py` runs a real store against a throwaway state repository and shows that no report is sent, whatever the setting says.
- `tests/test_unpushed_reports.py` and `tests/test_push_addresses.py` cover reports that are already committed, several push addresses, an address or a remote that changes after the check, and an address that ends in a space.
- `tests/test_private_folder.py` covers the folder's permissions, each layout where a repository could commit it, and links that lead out of it.
- `tests/test_store_terminal.py` and `tests/test_git_errors.py` check that no address or git error is printed.
- `wfctl review hold` was run by hand with the installed skills, with plain details and with details that quote a command the worktree guard refuses. Both findings were saved, readable only by the user.
- **Not tested:** a run with both a Claude and a Codex reviewer, as noted above. Some failures of single git commands in the store, such as `git log` or `git update-ref`, have no test either. In the code, each one stops the store or leaves out a line, and none sends a report.

## Engineering details

**The path decides what counts as a report.** The store leaves out every file under a `reviews` or `held-findings` folder, except the files that hold only commits and counts. We didn't choose a list of known report locations, because a list can miss one.

**The code that sent reports is removed, not turned off with a flag.** A flag can be turned back on by mistake, and nothing would test the code behind it. The branch's history keeps the code for #1261.

**One value builds every path under `reviews/`.** `ReviewFolders` in `wfctl/evidence/_folders.py` is the only place that does, and a test fails if another module builds one (`docs/architecture/design/1175-review-folders-value.md`).

### Needs a spec?

Yes. It changes where wfctl stores review reports, adds a command and a setting, and changes accepted decisions.

### Moves a boundary?

Yes. Review reports move out of the synced state dir into a private folder that wfctl owns, as `docs/architecture/review-reports-stay-local.md` decides. The maintainer accepted that record and the amendments to `state-commit-needs-own-repo`, `security-findings-filing-opt-in`, `finding-records-beside-reports`, and `review-brief-from-records`. `review-report-sync-opt-in` and `review-report-single-destination` are earlier versions of the decision and are superseded.

Contexts: evidence-and-derivation, session-continuity, design-method, consumer-repo

`brainstorm.software-design` doesn't apply to two of them:

- consumer-repo: A repository only gains one true or false setting in wfctl.json, checked the same way as file_security_findings. No code structure is chosen.
- design-method: The review skills only change their text: they hand findings to wfctl and stop naming a destination. No code structure is chosen.

## Related work

- Part of #1175, which stays open.
- #1261: syncs reports to a repository that GitHub confirms is private. It also covers limits 1, 4, 5, and 7, and some leftover code and comments from the removed sync.
- #1264: filed from this work. It stops the other commands from repeating git's output, and it's the priority once this merges.
- #1266: keeps an edit to an old report safe while the store rebases.
- #1002: retries a push address that failed.
- #1121: keeps discarded review commits in the same private folder. The store already leaves its bundle file out, and #1121 adds the line that says so.

**Before you upgrade:** if your trunk has a review group named `reviews` or `held-findings`, rename it. If your state repository is a partial clone, convert it to a full one, since the store now refuses a partial clone and says how to convert it.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KazJLvx1j4FT9QWjHYjYQA


<!-- This is an auto-generated comment: release notes by coderabbit.ai -->
<!-- coderabbit-ai-generated:v1 -->

## Summary by CodeRabbit

* **New Features**
  * Added `wfctl review hold` to save security findings locally and provide a path for follow-up.
  * Review reports and held findings are stored privately on the machine, separate from state data.
* **Bug Fixes**
  * State updates are blocked when a push could include review reports or their presence cannot be verified. Reports remain local even when syncing is enabled.
  * Modified protected files are preserved across state-store rebases.
  * Error messages avoid exposing credentials and sensitive remote details.
* **Documentation**
  * Clarified report storage, sync behavior, and restrictions on review-group names.
<!-- end of auto-generated comment: release notes by coderabbit.ai -->
