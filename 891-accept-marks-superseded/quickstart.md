# Quickstart: try the accept on a revision

The agent can't run a real accept, since the worktree guard refuses it. These
steps are for the maintainer, in their own terminal.

1. Install wfctl from the branch:

   ```bash
   uv tool install --force /workspaces/wfctl/wt/891-accept-marks-superseded
   ```

2. Make a temp arch root with an accepted `old` and a proposed `new` whose
   frontmatter carries `supersedes: old`, and point wfctl at it:

   ```bash
   export WFCTL_ARCH_DIR=$(mktemp -d)
   ```

3. Check what the accept would do:

   ```bash
   wfctl arch check-accept new
   ```

   It prints `old would be marked superseded.` under the `✓` line.

4. Accept it:

   ```bash
   wfctl arch accept new --agreed "trying #891"
   ```

5. Read `old.md`. Its status is `superseded`, and its `## Log` ends with
   `- <today>  superseded  — by new`. `git diff --no-index` against a copy taken
   before step 4 shows those two lines and nothing else.

6. Reinstall from `main` afterwards with `uv tool install --force` from the
   `main` checkout.
