# Quickstart: check the change by hand

Use a throwaway project and state repository. Never run these steps against your real state repository.

1. Set `XDG_STATE_HOME` to a new folder, make `$XDG_STATE_HOME/wfctl` a Git repository, and give it a bare repository as its upstream.
2. In a throwaway project with a default branch on `origin`, start a review run and save a report with `wfctl relay`. The `reports:` line names a folder under `wfctl-private`.
3. Run `wfctl store state`. The upstream has `run.json` and no report, and the command exits 0.
4. Save a held finding: `printf 'details' | wfctl review hold --title 'example'`. It prints a path under `held-findings/`.
5. Merge `"sync_security_findings": true` into the default branch and run `wfctl store state` again. A bare repository isn't on GitHub, so the reports stay local, the line says why, and the command exits 1.

The tests supply GitHub's answer, so they cover a private remote. To check the live call, run `gh api --hostname github.com repos/<owner>/<name> --jq .visibility` on a private repository you own.

After `uv run wfctl install-skills`, run one review with a Claude and a Codex reviewer. The Claude report is in the private folder, and the Codex report is there as a relay.
