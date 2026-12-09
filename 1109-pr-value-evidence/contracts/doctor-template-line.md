# Contract: `wfctl doctor` reports an unedited older PR template

| `.github/pull_request_template.md` | Output | Exit code |
| --- | --- | --- |
| byte-identical to a template an older release shipped | the line below | unchanged |
| byte-identical to the current shipped template | nothing | unchanged |
| edited, including a CRLF copy of a stock file | nothing | unchanged |
| missing, unreadable, or not UTF-8 | nothing | unchanged |
| only `.github/PULL_REQUEST_TEMPLATE/` exists | nothing | unchanged |

```
ℹ .github/pull_request_template.md is the PR template wfctl 0.28.0 - 0.31.0 shipped, unedited.
  A newer one leads with value and evidence.
  update: wfctl install-config github --force
```

The `update:` line names the program doctor's other repair lines name
(`_runner`), so a working-tree install prints `uv run wfctl`.

Doctor never writes the file. `install-config` keeps refusing an existing
file without `--force` (FR-017).
