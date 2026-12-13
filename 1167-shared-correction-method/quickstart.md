# Quickstart

## Use the method on a finding

1. Read `.agents/skills/resolving-engineering-findings/SKILL.md`.
2. Check the finding against the code. Record the file and line or the test you ran.
3. Decide whether it's material. A material finding is applied or taken to the maintainer.
4. Before fixing, count the rule's earlier corrections with the three git commands in the skill. At 2, read `references/reassessment.md` first.
5. Fix it, test both outcomes of a changed rule, and commit with `Corrects: <component>/<rule>` and a `Left-open` line for each case left out.

## Install the approved snapshot in another worktree

Run these from the other worktree, at a session boundary, with no review running there.

```bash
# once per snapshot, from this feature's worktree
dest="$(wfctl state-dir)/snapshots/1167-<short sha>"
mkdir -p "$dest" && git archive <sha> | tar -x -C "$dest"

# in each idle worktree, with the snapshot's own wfctl, since the running
# wfctl chooses which skills are mirrored into .claude/skills/. Set dest again,
# to the full path the first block made, since this is another shell.
dest=<full path of the snapshot folder>
uvx --from "$dest" wfctl install-skills --from "$dest" --agent claude --prune --yes
uvx --from "$dest" wfctl doctor
ls .claude/skills/resolving-engineering-findings/SKILL.md
```

Then add a line to this feature's `snapshot.md` with the worktree, the sha,
and the `content_hash` that `.wf-skills-manifest.json` records. `doctor` prints
no hash. No generated file is edited by hand.

## Roll back

```bash
wfctl install-skills --agent claude --prune --yes
wfctl doctor
```

This reinstalls the released bundle, which still has `requesting-code-review`
and `receiving-code-review`.
