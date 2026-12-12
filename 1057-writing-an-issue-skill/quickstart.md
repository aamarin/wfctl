# Quickstart: trying the feature on a branch

Run these from the worktree once the code is in. Each step says what you should see.

1. Install the branch's skills and the search script:

   ```bash
   uv run wfctl install-skills --agent claude --tracker github
   uv run wfctl tracker-check github
   ```

   `tracker-check` lists `search` among the verbs.

2. Search for a known duplicate pair:

   ```bash
   uv run wfctl issue search "<words from #131's title>"
   ```

   The output includes `#127`, and the last line starts with `search: matches`.

3. Search for words nothing matches, then with a limit of 1:

   ```bash
   uv run wfctl issue search "zzqx no such words"
   uv run wfctl issue search "issue" --limit 1
   ```

   The first ends `search: none for ...` and exits 0. The second ends `search: incomplete (1 shown) ...` and exits 0.

4. Check that a missing verb doesn't read as no match. In a scratch clone, remove `search` from `.agents/trackers/github.json` and search again. The last line starts with `search: unsupported`, names `install-skills --tracker github`, and the command exits 1.

5. Check the security setting:

   ```bash
   uv run wfctl issue create --security --title "test" --body "test"
   uv run wfctl check config
   ```

   With no `file_security_findings` on the trunk, `create` prints `✗ not filed: ...`, exits 1, and files nothing. Setting `"file_security_findings": "yes"` in the working tree makes `check config` report it.

6. Ask the installed skill to draft an issue for a real follow-up, and tell it not to file. The draft follows the shared format, lists the searches it ran, and marks each premise as verified or assumed.
