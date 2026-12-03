# Research: testing-strategy outside wfctl

## R1: How the pfms rerun shows case 4 ran without a prompt

**Decision**: The skill runs headless in a scratch copy of pfms with
`claude -p "/testing-strategy" --setting-sources project --permission-prompts none --output-format stream-json --verbose`.
The run passes when the stream shows at least one Bash call starting with
`uv run wfctl`, and no permission denial for a command naming `wfctl`.

**Rationale**: This session can't see another session's prompts, which is why
clarify deferred the question. With `--permission-prompts none`, Claude Code
denies anything that would prompt, and the result lists each denial. The
stream also records every tool call, so the check can see which form of each
`wfctl` command ran.

An empty denial list alone isn't enough, for three reasons:

1. `~/.claude/settings.json` allows `Bash(wfctl *)` and `Bash(uv run wfctl *)`
   on this machine. `--setting-sources project` leaves it out, so those user
   rules can't let the run through.
2. pfms's own `.claude/settings.json` allows bare `Bash(wfctl status*)` and
   other `wfctl` commands. The copy strips every allow rule naming `wfctl`
   from that file, so only the skill's grant line can pass a `wfctl` command.
3. A run that only typed bare `wfctl` would pass without testing the
   `uv run` grants. So the copy's `CLAUDE.md` gets one line saying the
   repository runs wfctl as `uv run wfctl`. Claude Code loads `CLAUDE.md` at
   the start of every session, while the skill reads `AGENTS.md` late, after
   its first `wfctl` call. The check then asserts that a `uv run wfctl` call
   ran.

A denial unrelated to `wfctl`, such as a read outside the copy, doesn't fail
case 4. The quickstart lists each one, so the maintainer can see it.

The copy's skills come from this worktree through
`uv run --project <worktree> wfctl install-skills --agent claude --yes`.

**Alternatives considered**:

1. Watch an attended run for prompts. We didn't choose this because the run
   is meant to be unattended, and a person approving a prompt hides the
   failure the check is for.
2. Rely on the grant test alone. We didn't choose this because the test reads
   the grant line and can't show that Claude Code matches it against the
   command the agent types, which the spec lists as an assumption.

**Fallback**: If the copy can't be isolated from user settings, or Claude Code
refuses the run, the quickstart records the case 4 check as a manual one for
the maintainer at the PR and says why.

## R2: Which pfms file calls end-to-end tests unused

**Decision**: `.claude/context/testing.md:167` says "Not used. No active
`*.e2e.ts` suites or Playwright configuration were detected in the repo
scan." `AGENTS.md:294` lists `pnpm test:e2e` as the E2E command. The two
lines give different answers to one question, whether the repository uses an
E2E suite, so they're the conflict case 2 has to reach.

**Rationale**: `AGENTS.md:363` says "Nothing gates `e2e/`, so it is verified
by hand." That line answers whether a change must pass the suite, which is a
different question from the one line 294 answers, so the pair is the
no-conflict half of case 2. The issue named no file, and the spec assumed one
existed. This corrects that assumption with the path.

**Alternatives considered**: none, since the file is a fact of the pfms
checkout.

## R3: How a test holds section 7 unchanged

**Decision**: No test holds it. The quickstart runs
`git diff origin/main -- wfctl/agents/skills/testing-strategy/SKILL.md` and
checks that no hunk falls inside section 7. It runs
`git diff --exit-code origin/main -- wfctl/agents/skills/testing-strategy/policy-record-template.md`
for the template.

**Rationale**: #891 removes section 7, so this branch leaves it alone to merge
cleanly. The constraint is about this branch's diff, so a diff checks it
directly. It only has to hold until this branch merges, so a permanent test
isn't needed.

**Alternatives considered**:

1. A test reading `git show main:...`. We didn't choose this because CI's
   checkout is shallow and has no `main` ref, and on #891's branch `main`
   still has section 7 while the working copy doesn't, so the test fails
   there.
2. The section's text pasted into a test. We didn't choose this because it
   goes stale the day #891 merges and then blocks every branch.
3. A hash of the section. We didn't choose this because it has the same
   problem as option 2, and a failing hash doesn't show which line moved.

## R4: What `uv run wfctl` does outside a uv project

**Decision**: Nothing changes. Outside a project, `uv run wfctl --version`
printed `wfctl 0.31.0`, from the copy at `~/.local/bin/wfctl` on PATH.

**Rationale**: The `uv run` grants help only if the agent can run that form in
any repository. Since `uv run` falls back to PATH, an agent following the
intro sentence in a repository that doesn't use uv still gets a working
command, and the grant still matches it.
