# Worktree guard false positives (936 session, 2026-12-02)

Context: branch 936-test-setup-cost, Claude Code auto mode, wfctl 0.31.0 installed.
Every refusal below came from `PreToolUse:Bash hook error: [command hook 2]` with the same three lines,
although no refused command names `wfctl arch accept`, `wfctl review sign-off`, or `wfctl arch approve-imports`:

```
✗ wfctl arch accept is for a person to run in their own terminal, not an agent.
  Claude Code is in auto mode, where it doesn't reliably ask you first. Switch to the default mode, or run it in your own terminal.
✗ wfctl review sign-off is for a person to run in their own terminal, not an agent.
  Claude Code is in auto mode, where it doesn't reliably ask you first. Switch to the default mode, or run it in your own terminal.
✗ wfctl arch approve-imports is for a person to run in their own terminal, not an agent.
  Claude Code is in auto mode, where it doesn't reliably ask you first. Switch to the default mode, or run it in your own terminal.
```

What all four refused commands share is hard-to-parse quoting, which points at the guard's fallback for commands it can't parse.

## Repro 1: quoted heredoc feeding python3, with `"""` strings and many backticks

````
cd /home/vscode/.local/state/wfctl/wfctl/936-test-setup-cost && python3 - <<'EOF'
p = "session-summary.md"
s = open(p).read()
s = s.replace("""7. `test_contract_regenerate` (10.8 s) and `test_evidence` (10.5 s) launch processes as the behavior under test, so in-process wfctl saves under 10 s suite-wide.
""", """7. `test_contract_regenerate` (10.8 s) and `test_evidence` (10.5 s) launch processes as the behavior under test, so in-process wfctl saves under 10 s suite-wide.
8. Full-suite copied-versus-built A/B (`prof/ab-full.log`, bundle mkdtemp in both): round 1 387.3 s against 464.3 s, round 2 444.0 s against 541.9 s, so 77 s and 98 s (17 - 18%) saved. That's a floor. Copied ran first in each round while load rose (4.4 to 8.0), which biases it up, but 42 tests in `test_pre_open.py` and `test_record_gate.py` errored in both variants (`fixture '_repos_template' not found`, since they borrow `repos` from `test_review_gate`), and those are the tests the template speeds up most. Fixed by exporting `_repos_template` and `_repos_built` in both files: they now run in 10.6 s copied against 15.4 s built.
9. The container was rebuilt at 05:43 on 2026-12-02 onto an 8-core host with only `python3-minimal`, which has no `json`. Five tests that launch the system `python3` failed in every worktree (`test_restart_send` x3, `test_restart_hook_cli`, `test_verify::test_shell_metacharacters_are_literal_arguments`), each restart test spending about 13 s before failing. The user installed `python3` at 13:15; all pass now. Numbers from before item 9 were on the 16-core host.
""")
s = s.replace("""(`_repos_template`, with `AB_BUILT=1` switching back to the built fixture).""", """(`_repos_template`, with `AB_BUILT=1` switching back to the built fixture), plus two-line fixture exports in `tests/test_pre_open.py` and `tests/test_record_gate.py`. `AB_BUILT=1` switches every templated fixture back, not only `repos`.""")
s = s.replace("""1. Read `prof/ab-full.log` for the full-suite copied-versus-built A/B, and rerun `bash prof/ab.sh full 2` from the worktree if it is incomplete.
2. Measure `pytest-xdist` with `uv run --with pytest-xdist`: full runs at `-n 4`, `-n 8`, and `-n 16`, on a quiet machine and under contention, with peak memory per worker.""", """1. Read `prof/xdist.log` for the xdist runs (`bash prof/xdist.sh quiet 0 4 8 16`, copied fixtures, serial baseline first since the host changed). Rerun whatever is missing. Still to do: the same counts under contention, and the copied-versus-built A/B again now that the 42 tests run.""")
s = s.replace("3. Revert the test edits", "2. Revert the test edits").replace("4. File the fixture changes", "3. File the fixture changes")
open(p, "w").write(s)
EOF
sed -n '/Next Session TODO/,$p' session-summary.md
````

## Repro 2: `\"` escapes in a double-quoted graphql query, in a for loop

```
cd /workspaces/wfctl/wt/936-test-setup-cost && for i in 936 935; do gh api graphql -f query="query{repository(owner:\"aamarin\",name:\"wfctl\"){issue(number:$i){number parent{number title state}}}}" -q '.data.repository.issue'; done
```

This one passed (single-quoted query, no `\"` escapes, no loop):

```
cd /workspaces/wfctl/wt/936-test-setup-cost && gh api graphql -f query='query{repository(owner:"aamarin",name:"wfctl"){a:issue(number:936){number parent{number title state}} b:issue(number:935){number parent{number title state}}}}'
```

## Repro 3: `'"'"'` quoting inside a sed expression

```
S=/tmp/claude-1000/-workspaces-wfctl-wt-936-test-setup-cost/96a85c88-1926-4a8a-a0a5-c41fb2a89a20/scratchpad; R=/home/vscode/.local/state/wfctl/wfctl/936-test-setup-cost/reviews/security/runs/001/; for id in s3 s4; do sed -e "s|{ID}|$id|g" -e "s|{REPORTS}|$R|g" $S/security-prompt.md > $S/$id-prompt.md; done; sed -i 's|^3\. Write the report to.*|3. You run in a read-only sandbox, so print the whole report as your final output instead of writing a file. It includes a `Reviewed: <sha>` line naming the run'"'"'s head (at least seven hex digits), and its last line is exactly `Verdict: Approve` or `Verdict: Request changes`.|' $S/s3-prompt.md $S/s4-prompt.md; grep -n "^3\." $S/s3-prompt.md; which codex
```

## Repro 4: backticks inside a single-quoted sed pattern

```
cp /tmp/claude-1000/-workspaces-wfctl-wt-936-test-setup-cost/96a85c88-1926-4a8a-a0a5-c41fb2a89a20/scratchpad/guard-false-positive.md /home/vscode/.local/state/wfctl/wfctl/936-test-setup-cost/prof/ && cd /workspaces/wfctl/wt/936-test-setup-cost && sed -i 's|The notes were in the session scratchpad at `/tmp/claude-1000/-workspaces-wfctl-wt-936-test-setup-cost/96a85c88-1926-4a8a-a0a5-c41fb2a89a20/scratchpad/guard-false-positive.md`, which may be wiped.|The notes are at `prof/guard-false-positive.md` in this state dir.|' /home/vscode/.local/state/wfctl/wfctl/936-test-setup-cost/session-summary.md && grep -c "prof/guard-false-positive.md" /home/vscode/.local/state/wfctl/wfctl/936-test-setup-cost/session-summary.md; wfctl feature-paths 2>&1 | grep FEATURE_DIR
```

## Deliberate, not a false positive

A GraphQL query read from a file (`gh api graphql -F query=@file`) was refused with
`✗ put the GraphQL query in the command; the check doesn't read files`.
