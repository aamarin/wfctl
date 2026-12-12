# Quickstart: check the state store by hand

This walks through the end-to-end check in the spec's Validation Strategy. It
uses a temporary state repository, so the real one at `~/.local/state/wfctl` is
never touched.

1. Make a bare remote and a state repository that tracks it:

   ```bash
   tmp=$(mktemp -d)
   git init --bare -b main "$tmp/remote.git"
   git clone "$tmp/remote.git" "$tmp/state"
   git -C "$tmp/state" commit --allow-empty -m init
   git -C "$tmp/state" push -u origin main
   ```

2. Point wfctl at it for this shell, and create a throwaway worktree:

   ```bash
   export WFCTL_STATE_DIR="$tmp/state"
   workmux add 982-e2e-check --base main
   ```

3. Change a state file, then remove the worktree:

   ```bash
   echo "e2e" >> "$tmp/state/note.txt"
   workmux remove 982-e2e-check
   ```

   The removal prints `✓ committed N files in the state dir and pushed them to
   origin/main (<sha>)`.

4. Check that the remote has the commit and the span event:

   ```bash
   git -C "$tmp/remote.git" log --oneline -1
   git -C "$tmp/remote.git" show --stat HEAD
   ```

   The log shows `store state from <host> (982-e2e-check)`, and the files
   include `note.txt` and the event log the removal appended to.

5. Run the command by hand with nothing changed:

   ```bash
   wfctl store state     # ✓ state is stored; origin/main has everything
   unset WFCTL_STATE_DIR
   ```

To see the refusal, run `wfctl store state` with `WFCTL_STATE_DIR` pointing at a
folder inside any other repository, such as `"$tmp/state/sub"` after `mkdir`.
It prints the "a repository wfctl doesn't own" line and exits 0.
