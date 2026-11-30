# Quickstart: exercising the agent's accept

These steps run the exercise the definition of done asks for. They run in a scratch branch cut from this one, so nothing they write reaches the PR. Run each command on its own line, one per shell call.

## 1. Set up a scratch branch

```bash
git switch -c 814-scratch-exercise
uv run wfctl install-skills --agent claude
uv run wfctl auto-approve
```

The last command shows auto-approve on, with a grant from this session.

## 2. Accept a new record as the agent

Write `docs/architecture/scratch-decision.md` with a drawing, a filled `Considered` section, and no threat model, then commit it.

```bash
uv run wfctl arch check-accept scratch-decision
wfctl arch agent-accept scratch-decision
```

Run the second command with the installed `wfctl`, after reinstalling it from this branch with `uv tool install --force .`, so Claude Code's own handling of the command is what's tested. Expect the success lines in `contracts/agent-accept.md`, and check the record's last `Log` line.

## 3. Check the PR body

Write a body that doesn't name `scratch-decision` to the scratchpad and run `wfctl check-body` on it. Expect the finding. Add the slug and run it again. Expect no agent-accept finding.

## 4. Check the refusals the user sees

```bash
wfctl arch agent-accept agent-accepts-own-records
wfctl arch agent-accept a-human-accepts-a-decision
```

The first refuses for the threat model, and the second refuses because the record was on `main` before this branch.

## 5. Turn auto-approve off

The scratch branch shares this branch's state dir, since wfctl names the state dir by issue number. Turning the mode off here turns it off for the real run too, and only the user can turn it back on. So this step runs last, after the review groups and right before the PR opens.

```bash
uv run wfctl auto-approve off
wfctl arch agent-accept scratch-decision
```

Expect the "it's off" refusal. Then, in Claude Code's default mode, ask to run `wfctl arch accept scratch-decision` and check that Claude Code shows the prompt. Decline it. If the session is in auto mode, the guard refuses the accept instead, and the prompt check is left to the user.

## 6. Clean up

Switch back to `814-agent-accepts-records` and delete the scratch branch.
