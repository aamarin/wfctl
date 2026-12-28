# Quickstart: Measurements stay private by default

Use a scratch repository. A real store or removal can publish what this change protects.

1. Create a code repository, a spec store, and a private repository, each with a bare remote, and set `XDG_STATE_HOME` and `HOME` to scratch folders.
2. Run `wfctl measure`, and check that the files are under `wfctl-private` and not in the spec folder.
3. Run `wfctl measurement-repo <the private checkout>`, then `wfctl store measurements`. Check the private remote.
4. Put a `measurement.json` in the spec folder and run `wfctl store specs`. Check that the remote doesn't have it.
5. Break the private remote's address and run the removal hook. Check that it exits 0 and names the command to run later.
6. Make the private folder read-only and run the hook again. Check that it exits 1.

The tests in `test-plan.md` cover each step.
