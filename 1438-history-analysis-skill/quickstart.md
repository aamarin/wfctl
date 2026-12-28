# Quickstart: History analysis skill

This is how the finished skill is meant to be used, on the made-up example. Nothing here exists yet.

## Run the example

```bash
git clone https://github.com/aamarin/wfctl && cd wfctl
python3 -m history_analysis prepare ~/history-example --example
```

1. Read the list. It shows what would be sent, and what stays behind and why. Type `send`.
2. `prepare` starts your agent with the command in `sources.toml`, and stays open until the agent ends. For Claude Code, the command saves its sessions inside the private folder:

   ```bash
   # sources.toml: agent =
   CLAUDE_CONFIG_DIR=~/history-example/agent CLAUDE_CODE_TMPDIR=~/history-example/agent claude
   ```

3. Ask it to analyze the changes. Answer its questions, and accept, narrow, reject, or defer each candidate.
4. Go back to the clone and run `python3 -m history_analysis finish ~/history-example`. Read the rules, and type `save`.
5. Open `report.md` and `SKILL.md`.

## Use the personalized skill, or turn it off

Tell your agent to read `~/history-example/SKILL.md` for a task. To turn it off, start a session without that line.

## If the agent finds private content

You don't have to do anything. `prepare` ends the agent, deletes the content and everything made from it, and says what it couldn't reach. Pressing Ctrl-C or closing the terminal doesn't skip this. After a crash, a power loss, or a forced kill, the content stays on your machine until you run any of the three commands, so run one soon. If you find it yourself, run `python3 -m history_analysis remove ~/history-example --private <change or file>`.

## Take a permission back

Close your agent's session first, since it can read the material until `remove` runs. Edit the source in `sources.toml`, then run `python3 -m history_analysis remove ~/history-example`. Read what it couldn't reach.

## What to check

| Check | Expected |
| --- | --- |
| Search `prepared/` for the planted client text | Nothing |
| The missing export | Listed as a gap in `report.md` |
| The formatting change | Never a candidate |
| The rename that separates two domain concepts | A candidate or a question, with its reason marked |
| Each rule in `SKILL.md` | An ID, its kinds, scope, exceptions, example, date, and evidence reference |
| Search the folder after `remove` | Nothing from the withdrawn source |
