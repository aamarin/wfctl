# CLI contract changes

## Removed

- `wfctl review agent-sign-off --head <sha>`. Running it prints Typer's unknown-command error and exits 2.

## Changed output

- `wfctl review start <group>` at the cap under auto-approve, once every owing group is capped: the attended cap message from `_evidence.ask_at_cap`. No line names `agent-sign-off` or tells the agent to file findings before signing off.
- `wfctl status` at the same point: the review step reads `in_progress` with "a person has to decide what happens next", and `--json` carries `attention` of kind `approval` at `review`. The text "auto-approve ends the review with wfctl review agent-sign-off" no longer appears.
- `wfctl check reviews`: no "covered by auto-approve's sign-off" line. A commit covered only by an agent note is listed as unreviewed, and the check exits 1.
- `wfctl check-body`: no finding asking the body to name an agent sign-off.
- `gh pr create` and `gh pr merge` through the worktree guard: refused while a group owes a commit that only an agent sign-off file or note covers.

## Unchanged

- `wfctl review sign-off`, `wfctl review authorize rounds|delivery`, and their guard rules.
- The status JSON schema in `wfctl/contracts/status-payload.json`.
