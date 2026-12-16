# Quickstart: Session start prints an index of the records

From the worktree root:

```bash
uv run wfctl arch context > /tmp/full.txt
uv run wfctl arch context --index > /tmp/index.txt
wc -c /tmp/full.txt /tmp/index.txt
```

The second file is about half the size of the first on a branch with no
`design.md`.

Check that both forms print the same records. Each record's slug starts a
line with no leading space, in both forms:

```bash
grep -oE '^[a-z0-9][a-z0-9-]*' /tmp/full.txt  | sort > /tmp/a
grep -oE '^[a-z0-9][a-z0-9-]*' /tmp/index.txt | sort > /tmp/b
diff /tmp/a /tmp/b && echo same records
```

Check the skill after installing it:

```bash
uv run wfctl install-skills --yes --agent claude
grep -n "arch context --index" .claude/skills/start-session/SKILL.md
```
