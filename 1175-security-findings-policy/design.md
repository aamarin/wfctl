# Review reports stay local unless the project allows sync

Contexts: evidence-and-derivation, session-continuity, design-method, consumer-repo

## Problem Statement

A repository's maintainer decides once where security findings can go, and wfctl enforces that choice. Review reports stay on the machine where they were written unless the trunk allows sync and GitHub confirms that the remote is private.

Currently, `wfctl store state` pushes every review report to the state repository's upstream, and so does the hook that runs when a worktree is removed. If that upstream is public, every security finding is published, including the ones nobody has fixed.

## Recommended Direction

wfctl moves review reports out of the state repository and into a private folder, `$XDG_STATE_HOME/wfctl-private/<project>/<branch>`. The maintainer approved this behavior and structure on 2026-12-15.

Two separate settings in the trunk's `wfctl.json` control what leaves the machine. Both are off by default, and turning one on doesn't turn on the other:

| Setting | What it allows |
| --- | --- |
| `file_security_findings` (exists today) | Filing a security finding in the tracker |
| `sync_security_findings` (new) | Pushing review reports and held findings to a private remote |

A held finding is a security finding that wfctl refused to file. wfctl treats every reviewer report as sensitive, because it can't tell a security finding from an ordinary one by reading the text.

When `wfctl store state` runs, it does the following:

1. It checks whether this project has reports to send. If it has none, it doesn't contact GitHub.
2. It commits the rest of the state, without any report.
3. It checks what each push address already has. If a push would send a report that's already in the history, it pushes nothing.
4. It reads `sync_security_findings` from the trunk, checks that there's exactly one push address, and asks GitHub whether that address is private.
5. If every check passes, it builds a separate commit with this project's reports, runs the checks again, and pushes it to the exact address GitHub confirmed. If the push addresses changed in the meantime, it pushes nothing. The commit joins the state repository's branch only after the push works.
6. Otherwise, it pushes the rest of the state and prints why the reports stayed on the machine.

What the user sees in each case:

| Trunk setting | Remote | Reports | Rest of the state | Exit code |
| --- | --- | --- | --- | --- |
| Off, missing, or unreadable | Any | Stay local | Pushed | 0 |
| On | One address, and GitHub confirms it's private | Pushed | Pushed | 0 |
| On | More than one push address | Stay local | Pushed | 1 |
| On | Public, internal, not on GitHub, or the lookup failed | Stay local | Pushed | 1 |
| Any | The push would send reports already in the history, or wfctl can't tell | Not pushed | Not pushed | 1 |

For example, suppose a project turns sync on, and a contributor keeps their state on GitLab. Their handoff and event log are still pushed. Their review reports stay on the machine, and wfctl says that GitHub couldn't confirm the remote is private.

## Boundaries and Ownership

1. The maintainer decides whether reports can leave the machine, by merging `sync_security_findings` into the trunk. The agent shouldn't decide this, since it writes the branch under review.
2. GitHub determines whether a remote is private. A statement from the user goes stale if the repository becomes public, and an agent with a shell could write it.
3. wfctl decides which files are sensitive from the command that produced them, and it picks the folder. If the agent did this, wfctl would push any finding the agent forgot to mark.

Each part of wfctl changes as follows:

| Context | Change |
| --- | --- |
| `evidence-and-derivation` | Writes reports, `findings.json`, and the next round's brief to the private folder, and finds them there |
| `session-continuity` | Checks whether reports can leave before it copies them and again before it pushes |
| `design-method` | The review skills hand findings to wfctl and no longer name a destination |
| `consumer-repo` | Can set `sync_security_findings` in `wfctl.json`, and `wfctl check config` validates it |

`run.json` stays in the state dir, since it lists only the reviewers and the commits. Commands that read reports check the private folder first and then the state dir, so older runs still work.

These records hold the decisions, and `review-report-single-destination.md` holds the threat model:

1. `docs/architecture/review-report-single-destination.md` (new, accepted, replaces `review-report-sync-opt-in.md`)
2. `docs/architecture/security-findings-filing-opt-in.md` (amended and accepted)
3. `docs/architecture/state-commit-needs-own-repo.md` (amended and accepted)
4. `docs/architecture/finding-records-beside-reports.md` (needs an amendment, described under Open Questions)

## Software design decisions

- docs/architecture/design/1175-review-folders-value.md — one `ReviewFolders` value finds every report, checking the private folder before the state dir
- docs/architecture/design/1175-one-release-check.md — one function decides whether reports can leave, and the store calls it before the copy and again before the push
- docs/architecture/design/1175-reports-join-after-push.md — replaces the record above. It keeps the one function, and the commit that holds reports joins the branch only after the push works

The maintainer accepted the first and third records on 2026-12-15, and the third replaces the second. `design-method` and `consumer-repo` need no design record, because one changes only skill text and the other only gains a setting.

## Key Assumptions to Validate

- [ ] Reviewers can write to the private folder. A Claude reviewer can write to the state dir without a prompt only if the user's settings list that folder, and the private folder is outside it. Test one review run with a Claude reviewer and one with a Codex reviewer before moving any files. If a reviewer can't write there, it returns its report and the agent saves it with `wfctl relay`, which is the existing fallback.
- [ ] GitHub answers within the store's network timeout. If it doesn't, the reports stay local. Test with a lookup that times out.
- [ ] GitHub reports the visibility of an organization's private repository that the user can read but can't list. If the lookup fails, the reports stay local.
- [ ] #1212 keeps `<project>/<branch>` as the layout inside a pinned state dir. If it changes, only the function that builds the private folder's path changes.

## MVP Scope

The change ships as one PR, because moving the reports without the checks would stop sync for everyone with no way to turn it back on. It includes:

1. A refactor that passes `ReviewFolders` wherever a report is read or written, with no change in behavior.
2. The private folder, readable only by the user, with a `.gitignore` that ignores everything in it.
3. The new setting, read from the trunk by the same function that reads `file_security_findings`.
4. The check before the copy and before the push.
5. A wfctl command that saves a held finding in the private folder.
6. Updated review skills and reference docs, and a release note that tells users how to keep syncing reports.

A test covers every form the threat model lists under `Must keep catching` and `Must let through`. Each one runs against a throwaway state repository with an upstream, never a real one.

## Not Doing (and Why)

- Checking pushes that wfctl doesn't make. A user's own script, such as the maintainer's `sync.sh`, can still push reports that are already in the state repository. With sync off, no new reports go there. The threat model accepts this as a known limit.
- Removing reports that were already pushed. They stay in that repository's history, and wfctl tells the user so.
- Support for private remotes outside GitHub. wfctl has no reliable way to confirm them. It can be added later without changing the setting.
- Encrypting the reports. Every machine would need the key, and an agent that can read the key can read the reports.
- Sending reports to more than one push address. The maintainer left this out on 2026-12-15, until someone shows a need that justifies the extra work.
- Plan review and testing review reports. They're stored in the spec folder, and `wfctl store specs` pushes them as it does today.
- Changing which details a finding record leaves out. `finding-records-beside-reports.md` sets that rule from `file_security_findings`, and #1182's records in the spec folder still need it.
- Turning sync on for wfctl or PFMS. The maintainer decides that separately, once the change is ready.

## Open Questions

1. `finding-records-beside-reports.md` says `findings.json` is in the run folder in the state dir, and leaves the storage of reports to #1175. This change amends both statements. #1182 builds on the same record and also edits `_findings.py`, so the two branches agree on the wording before the maintainer accepts it.
2. The command that saves a held finding is settled in `spec.md`: `wfctl review hold --title <title>`, with the details on standard input.
