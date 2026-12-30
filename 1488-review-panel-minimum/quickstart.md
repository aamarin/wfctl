# Walkthroughs

Run both with this branch's code, in throwaway repositories. Each needs an `origin` with a default branch.

## A branch that asks for less

`main` asks for two Claude reviewers on `code`.

1. Commit a count of 1 on a branch, and run `wfctl review start code`. Two reviewers are listed, with the warning.
2. Undo that commit, make the same edit without committing it, and add a commit so there's something to review. The result is the same.
3. Edit `.agents/skills/code-review/SKILL.md`. The warning names `code-review`, and the file on the `rubric:` line holds the original text.
4. Read `run.json`. It holds the `rubric` and `replaced` fields from `data-model.md`.
5. Follow the panel skill's dispatch step up to the point of starting a reviewer. The path it gives is the one on the `rubric:` line. Then follow its step for a reviewer with no counted report. The path is the same. Last, make `wfctl review start` refuse, such as with an invalid `review.rounds` on `main`, and follow what the skill says for an unattended run. It has you give the user the message and its choices, and ask with `wfctl ask`.
6. Read the installed `.agents/skills/architecture-decisions/references/threat-model.md`. Its list of security controls names the reviewer minimum and the trusted rubric. Then follow `reviewing-security` up to the point where it finds the trunk, and check that what it says about `wfctl review start` is still true.
7. Time `wfctl review start` with and without this change. The difference is under half a second (SC-005).

## A consuming repository

The default branch is `dev`, `wfctl.json` has no `review` key, and Git ignores `.agents/` except for one skill of the project's own.

1. Run `wfctl install-skills`, commit on a branch, and start `security` and `code`. Three Claude reviewers run in each, with no new warning.
2. Change one line of the installed `code-review` to stand in for an older version. The review still starts, and the warning names it.
3. Set a branch override for two Claude reviewers on `opus`. The panel has two, with today's override warning.
