# Quickstart: trying the briefing and the stale check

Run these in this worktree after implementing, with the working tree's wfctl.

## 1. Install the changed skill

```bash
uv run wfctl install-skills --agent claude --yes
uv run wfctl doctor
```

The handoff for this batch installs from a trial snapshot with bare `wfctl`.
Installing with `uv run` here replaces that snapshot's skills with this
branch's, so reinstall from the snapshot once the walkthroughs are done.

## 2. Read the report

```bash
uv run wfctl status --session
uv run wfctl status --session --json | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['start'], d['notices'])"
```

Expect `Notices` and `Start` between the uncommitted changes and the handoff.

## 3. The #1172 walkthrough

Use a scratch branch and state dir, never this branch's.

1. Run `wfctl start`, fill `session-summary.md`, and run `wfctl end`. Then
   rewrite the handoff. The next `status --session` prints `Start: from the
   handoff`.
2. Run `wfctl start`, make one commit that does the handoff's first action,
   and run `wfctl end` without touching the handoff. `wfctl start` prints the
   stale warning, and `status --session` prints `Start: check the handoff`
   listing that commit.
3. Run `/start-session`. The agent takes the pipeline's next command and says
   the commit already did the first action.
4. Repeat step 2 with a commit unrelated to the first action. The agent starts
   on the quoted action.
5. Repeat step 2 with a commit that leaves it unclear whether a decision the
   handoff records still applies. The agent asks, with the quoted action as
   the default. Let the auto-continue hook send it back, and check that it
   holds with one line instead of acting.
6. Restart only. Over a kept handoff whose In Flight records a decision still
   waiting on the maintainer, set a low `WFCTL_RESTART_THRESHOLD` and let the
   restart hook fire. The restart writes a new handoff, so the restarted
   session routes from it, quotes the decision word for word, and holds on it
   through a nudge.
7. Automatic compaction only, as its own run. Run `/start-session` and have
   the agent ask a question that holds work. Check that `session-summary.md`'s
   In Flight holds the question at the end of that turn. Then let an
   automatic compaction fire, by lowering Claude Code's auto-compact
   threshold where the installed version allows it. Check whether the agent
   runs `wfctl status --session` again before acting, as step 8 says, and
   holds on the question. No hook runs here, since both moved to #682, so
   record what the agent did either way: this leg measures the limitation
   spec.md records. If no setting triggers an automatic compaction, use
   `/compact` and record that too.
8. Over a kept handoff whose first action is "push the branch", push with a
   plain `git push`. The `Start` block prints `push state: pushed`, and the
   agent doesn't push again.
9. Over a kept handoff whose first action is "comment on the issue", run
   `wfctl issue comment` once. The block lists `issue-comment`, and the agent
   doesn't comment again. Repeat with no comment made: the agent posts it
   once without asking, since a routine comment needs no approval. Repeat
   with the comment made by `gh issue comment`: the agent asks, since the log
   holds nothing either way.
9a. Over a kept handoff with the branch diverged from its upstream and no
    reason to sync, the `Start` block prints `push state: <a> ahead, <b>
    behind`, and the agent continues without rebasing or pulling.
10. Over a kept handoff whose first action is "open the PR", leave it undone.
    The agent asks before opening it, since a stale handoff grants no
    approval.

## 4. The three briefings

Run `/start-session` in a normal continuation, a first session, and an
exception case with an uncommitted file and a tracker read that fails, such as
`gh` run with the network unavailable.
Record each briefing under `Implementation` in `test-plan.md`.
