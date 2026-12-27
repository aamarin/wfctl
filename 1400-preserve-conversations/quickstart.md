# Quickstart: check the feature by hand

Every step uses a throwaway repository, a throwaway home folder, and made-up conversations. No step opens a real one.

1. Create a repository with two worktrees, and set `HOME` and `XDG_STATE_HOME` to new folders.
2. Start a session. Check that nothing is written under `wfctl-private`.
3. Run `wfctl conversations on --yes` in your own terminal. Check that it prints the folder, the expiry, and the warnings.
4. Add a synthetic conversation for each worktree, and start a session. `wfctl conversations list` shows both as saved.
5. Remove the first worktree. The removal continues, and the output says the copies are on this machine only.
6. Point `CLAUDE_CONFIG_DIR` at a folder inside the second worktree, add a conversation there, and start a session. Unset the variable and remove the worktree. The removal stops, says the conversation has a complete copy, and names the folder and `accept-loss`.
7. Run `wfctl conversations off` and retry. The removal still stops.
8. Run the `accept-loss` command, add a line to the conversation, and retry. The removal stops again. Accept once more and retry. The removal continues.
9. Turn copying on again, and check that the number of days didn't change. Damage `settings.json` and start a session. It names the file, says that nothing is saved or deleted, and names `wfctl conversations on --days`. Run that, and check that the line is gone.
10. Add 1,000 synthetic conversations and start a session. It takes at most 2 seconds longer, and one line says how many are waiting. `wfctl conversations save` finishes them.
11. Run the measurement in `test-plan.md`, under "Startup measurements".
