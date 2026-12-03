# Quickstart: exercise the first review group

Run in a scratch repository with an `origin` and a trunk, using `uv run wfctl` from this worktree.

1. On the trunk, add a group `rabbit` with `"when": "first"` and one `claude` reviewer, and a group `docs` with one `claude` reviewer and no `when`, and commit it. Run `wfctl install-skills --agent claude` too, since `wfctl review sign-off` refuses to run in a repository without wfctl's protections.
2. On a branch, add one commit. Run `wfctl review groups` and check that `rabbit` is listed first.
3. Run `wfctl review start security`. Check that it prints the refusal in `contracts/review-config.md`, including the line naming `--group`, and exits 1.
4. Run `wfctl review start rabbit`, relay its report, and run `wfctl review check rabbit` until the run completes.
5. Add a fix commit. Run `wfctl status` and check that the review step lists `security`, `code`, and `docs`, and not `rabbit`.
6. Run `security`, `code`, and `docs` to completion. Check that `wfctl status` shows the review step done.
7. A person runs `wfctl review sign-off` from their own terminal, since the guard refuses it from an agent in a scratch repository. Check that it reports nothing unreviewed and lists no commits under `rabbit`. With nothing pending, it doesn't prompt.
8. Run `wfctl install-skills --agent claude` and read Step 1 of the installed `opening-a-change` skill. Check that it runs `rabbit` once, then `security` and `code`, and that its per-round loop names only `security` and `code`.
9. On a second branch, edit `wfctl.json` to remove `when` from `rabbit` and mark `docs` first, and commit it. Check that `wfctl check config` reports nothing, that `rabbit` is still first, and that `docs` still owes every commit.
10. On the same branch, add `"when": "first"` back to `rabbit` without committing. Check that `wfctl check config` names both groups and that `wfctl review start code` refuses with the config error.
11. On a third branch off the trunk from step 1, add commits A and B. A person runs `wfctl review sign-off --group rabbit` at B from their own terminal. Check that `wfctl review start security` starts, and that `wfctl status` lists A and B under `security` and `code`, and nothing under `rabbit`.
12. The same person runs `wfctl review sign-off --group security`. Check that it refuses, names `rabbit`, and writes nothing.
13. The same person runs `wfctl review sign-off --group rabbit` again at B. Check that it reports nothing unreviewed for `rabbit` and writes nothing.
14. On a fourth branch, mark `security` first in `wfctl.json` without committing. Check that `wfctl check config` reports that `security` and `code` can't be first.
