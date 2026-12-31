The history skill never says that a path must be an exact name

## Goal

An agent that follows the history analysis skill knows how Git treats a path in the two reading commands, so an empty answer always means that the file never existed.

## Context

This is a follow-up from the review of #1438. Both reading commands in [the skill](https://github.com/aamarin/wfctl/blob/681f092466c42276c3ea69e3ace09cf19e73667f/history_analysis/SKILL.md?plain=1#L295-L300) now pass `--literal-pathspecs`, so a path selects only the file or folder with that exact name. The skill doesn't say so.

If an agent searches with a pattern such as `'*.toml'` or `'CONTRIBUTING*'`, Git prints nothing and exits 0, even when matching files exist. Step 3 asks the agent to read the contributing guide and the formatter settings, including deleted versions. An agent that searches for them with a pattern could conclude that the project never had any. A choice that a formatter required could then count as the developer's own. The developer still confirms each preference before it's saved.

This hasn't happened in a scan. In the five live sessions for #1438, the agent listed every file name with `--stat` and used only exact names. Those projects were small, so an agent might search differently in a larger one.

Three smaller gaps have the same cause, since the skill and its spec don't explain the limits of these commands:

1. If `GIT_GLOB_PATHSPECS` or `GIT_ICASE_PATHSPECS` is set in the shell, every read that names a path stops with an error. The agent could then list readable commits as unreadable.
2. The check for variables such as `GIT_DIR` runs in step 2, after the developer has answered the questions in step 1. If the check stops the scan, they have to start a new session and answer again.
3. The spec's edge cases don't mention that a scan stops when one of these variables is set.

## Visualization

No drawing: the change is a few sentences on one page.

## Scope

Covers the text around the reading commands in `history_analysis/SKILL.md`, and one line in the spec.

Doesn't cover the commands' other options, or anything deferred to #1461.

Depends on the PR for #1438 merging first. It's worth finishing before #1305 scans real repositories, since those are larger.

## Decisions and constraints

- Verified: with `--literal-pathspecs`, `'*.toml'` and `'CONTRIBUTING*'` find nothing and exit 0 in a made-up repository that has both files. Exact names and folders still work (2026-12-31, Git 2.43.0).
- Verified: no `git` command in the saved logs of the five scan sessions passes a pattern as a path (2026-12-31).
- Assumed: an agent might use a pattern in a larger project. A scan of one that uses only exact names would suggest it's wrong.
- `--literal-pathspecs` stays, since without it a file named `a[1].txt` also selects `a1.txt`.

## Acceptance criteria

- [ ] The skill says that a path is an exact name, that a pattern finds nothing and gives no error, and that `--name-only` lists the names. Verified by reading item 2 under the reading commands.
- [ ] With `GIT_GLOB_PATHSPECS` or `GIT_ICASE_PATHSPECS` set, the agent is told before the first read, or the commands work. Verified by a test in `tests/test_history_analysis.py`.
- [ ] Should: the check for Git variables runs before the skill asks the developer anything. Verified by reading the skill from the top.
- [ ] Should: the spec's edge cases say that a scan stops when one of these variables is set. Verified by reading them.

## References

- #1438, which added the skill.
- #1305, which runs the skill on real repositories.
