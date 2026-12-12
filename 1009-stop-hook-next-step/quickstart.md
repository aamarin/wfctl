# Quickstart: see the Stop hook keep a run moving

Run these in this worktree after implement, with `uv run` so the working tree's wfctl is the one installed.

1. Install the Claude layer, and check the new entry is there:

   ```bash
   uv run wfctl install-skills --agent claude
   uv run wfctl doctor
   ```

   `.claude/settings.json` lists `wfctl hook auto-continue` under `Stop`, beside `wfctl hook session-restart`, and `doctor` reports nothing missing.

2. With auto-approve off, end a turn. The stop goes through, and `events.jsonl` in `wfctl state-dir` gains no `auto-continue` line.

3. Claude Code runs the `wfctl` on `PATH`, which here is the `uv tool` install, not the working tree. Install the branch's copy so the host runs the new hooks:

   ```bash
   uv tool install --force .
   ```

   Then ask the user to turn auto-approve on (`wfctl auto-approve on` asks them first). Run `uv run wfctl status`. While any record this branch adds or edits is still proposed, status reports `approval` naming `wfctl arch accept <slug>`, and every stop goes through. That's the run stopping for a person, as FR-021 requires. Steps 4 and 6 need the run to keep going, so ask the user to accept the branch's records first. If they'd rather not, run steps 4 - 6 on a scratch branch with no proposed records.

   Type `/speckit.orchestrate`. When the agent finishes a step, it starts the next one in the same turn.

4. Interrupt the agent after a step finishes and ask it to end its turn. The hook sends it back with the next command, and `events.jsonl` gains an `auto-continue` line for the session.

5. Ask the agent a plain question. It answers and stops, and no `auto-continue` line is added.

6. Feed the hook a fixed input three times against an unchanged branch:

   ```bash
   echo '{"session_id":"q","cwd":"'"$PWD"'","transcript_path":"/dev/null","background_tasks":[]}' \
     | uv run wfctl hook auto-continue
   ```

   Record a `pipeline` prompt for session `q` first, the same way the prompt hook does. The first three runs print a block, and the fourth prints the "didn't move" message.

7. Time `uv run wfctl status --json` on a branch with a full spec folder and review notes. It finishes in under 1 second.

8. Put the released wfctl back on `PATH`:

   ```bash
   uv tool install --force git+https://github.com/aamarin/wfctl
   ```
