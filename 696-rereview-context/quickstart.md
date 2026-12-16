# Quickstart: seeing the brief on a real branch

This is the walkthrough C13 in `test-plan.md` runs on an installed tree. It needs a branch with at least one commit since the code group's last run.

1. Install the branch's skills: `uv run wfctl install-skills --agent claude`. This worktree runs the trial snapshot, so use the install line its handoff names when that's still the case.
2. Start the code group once, if it has no run yet: `uv run wfctl review start code`. The output has no `earlier` line, and the run folder holds no `brief.md`.
3. Make a commit, then start it again: `uv run wfctl review start code`. The output carries an `earlier` line such as `earlier: run 001 · findings unrecorded · brief.md`.
4. Read the brief: `cat <reports folder>/brief.md`. It opens with the framing paragraph and lists run 001.
5. Check the field: `python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['brief'])" <reports folder>/run.json`. The `sha256` matches `sha256sum <reports folder>/brief.md`.
6. Dispatch one Claude reviewer and one Codex reviewer with `/fanning-out-code-review`, and read both reports. Each one carries a `Brief: read` line.

Steps 2 to 5 need only the code change. Step 6 also needs the fan-out skill edit.
