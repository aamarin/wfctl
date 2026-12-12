# Quickstart: 1090-issue-svg-attach

1. Draw `drawing.svg` and write a body that references it:

   ```markdown
   ## Visualization

   ![The backend uploads, and wfctl checks the body after.](./drawing.svg)
   ```

2. File the issue with the drawing:

   ```bash
   wfctl issue create --title "…" --body-file body.md \
     --attach drawing.svg --alt "The backend uploads, and wfctl checks the body after."
   ```

   The last line reads `attach: shown <url>`.

3. If it reads anything else after a `retry:` line, run the retry command. Don't file the issue again, since it already exists.

4. For a PR, open it as `opening-a-change` says, then:

   ```bash
   wfctl change attach <pr> drawing.svg --alt "…" --body-file pr-body.md
   ```

5. Check the GitHub backend's config after editing it:

   ```bash
   uv run wfctl tracker-check github
   ```
