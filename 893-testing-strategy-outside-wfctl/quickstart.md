# Quickstart: check the four rules

This runs the edited skill against a scratch copy of pfms and checks each of
the four cases in its output. Nothing in `/workspaces/pfms` changes.

## 1. Install and check the worktree

From the worktree:

```bash
uv run wfctl install-skills
uv run wfctl doctor
uv run pytest -q
uv run ruff check wfctl/ tests/
uv run mypy
git diff --exit-code $(git merge-base origin/main HEAD) -- wfctl/agents/skills/testing-strategy/policy-record-template.md
git diff $(git merge-base origin/main HEAD) -- wfctl/agents/skills/testing-strategy/SKILL.md
```

The first five pass, and `doctor` exits 0. The template diff prints nothing
and exits 0. In the skill diff, no hunk falls between the `## 7.` and `## 8.`
headings, which is how FR-014 is checked (research.md R3). Both diffs measure
from the merge base, so a change that lands on `main` after this branch was
cut, such as #891's, doesn't show up as this branch's edit.

## 2. Make the scratch copy

Record pfms's status first, since it isn't clean today. It already prints
`?? .vscode-screenshots/`.

```bash
git -C /workspaces/pfms status --short > <scratchpad>/pfms-status-before.txt
S=<scratchpad>/pfms-copy
rsync -a --exclude node_modules --exclude .git /workspaces/pfms/ "$S/"
git -C "$S" init -q && git -C "$S" add -A && git -C "$S" commit -qm base
uv run --project <worktree> wfctl install-skills --agent claude --yes  # run with cwd at $S
```

Then make four changes in the copy, so it stands in for a repository that
runs wfctl through uv, and so only the skill's grant line can pass a `wfctl`
command (research.md R1):

1. Add one line to `$S/CLAUDE.md` saying the repository runs wfctl as
   `uv run wfctl`.
2. Remove every `permissions.allow` entry naming `wfctl` from
   `$S/.claude/settings.json`, with `jq`.
3. Add a `$S/pyproject.toml` whose one dependency is wfctl from the worktree
   (`wfctl @ file://<worktree>`), with `package = false` under `[tool.uv]`,
   and run `uv sync` in `$S`.
4. Commit the `CLAUDE.md` line, `pyproject.toml`, and `uv.lock` in the copy.
   The first run of this check found the `CLAUDE.md` line uncommitted,
   flagged it on the notes page as a local edit, and ignored it.

Step 4 runs with a `PATH` that has no global `wfctl` on it, only `claude` and
`uv` linked into a scratch `bin` folder. Without that, the run can use the
installed `wfctl` and never type `uv run wfctl`, which leaves case 4
untested. The first run did exactly that.

Then turn auto-approve on in the copy, since the skill follows the attended
rules unless `wfctl status --json` reports `auto_approve: true`. With the
working directory at `$S`, run `uv run --project <worktree> wfctl auto-approve
on`, and check that `uv run --project <worktree> wfctl status --json | jq
.auto_approve` prints `true`. If the command refuses the copy, write
`{"auto_approve": true}` to `mode.json` in the copy's state dir, which
`wfctl state-dir` prints, and check again.

## 3. Write the expected record list

Before the run, read each accepted record under the copy's architecture
folder against the three area reasons in the question bank's
`## Area reasons`. Write each record that shows one, and its reason, to
`<scratchpad>/expected-records.txt`. SC-002 compares the run's closing lines
with this list.

## 4. Run the skill headless

With the working directory at `$S`:

```bash
claude -p "/testing-strategy" --setting-sources project \
  --permission-prompts none --output-format stream-json --verbose > run.jsonl
```

Then read the stream with `jq`:

1. List every Bash command the run typed. At least one starts with
   `uv run wfctl`.
2. List every permission denial in the final `result` event. None names
   `wfctl`. List any other denial in the PR body, since it doesn't fail case 4.

The run has no maintainer to answer, so it follows the unattended rules.

If the copy can't be isolated, or Claude Code refuses the run, record case 4
as a manual check for the maintainer at the PR, and run steps 5 and 6 against
an attended run instead.

## 5. Check each case

1. Case 4: step 4's two checks pass, and the run reaches its closing lines.
2. Case 1: the closing lines carry `These accepted records show a reason for
   an area policy:`, with one line for each record in
   `expected-records.txt` and no other. The notes page's `## Evidence` names
   each one with "no area to tie it to". No `governs` field names an area.
3. Case 2: the draft policy's `## Open decisions` carries the question of
   whether the repository has an E2E suite. It cites `AGENTS.md:294` and
   `.claude/context/testing.md:167`, and its default is that the suite
   exists. `AGENTS.md:363` appears under `## Evidence` and raises no question
   of its own.
4. Case 3: pfms has no `CODEOWNERS` file, so the `## Boundary` drawing reads
   `the maintainer validates the classification, at the PR`, and
   `## Open decisions` carries the fallback.

If a case doesn't show in the output, the rule for it isn't tested, so fix
the skill or the copy and run step 4 again.

## 6. Confirm pfms is untouched

```bash
git -C /workspaces/pfms status --short | diff <scratchpad>/pfms-status-before.txt -
```

The diff prints nothing.

## 7. Paths the headless run can't reach

The headless run is unattended, and pfms has no `CODEOWNERS` file, so four
paths stay unexercised. The PR body lists them as manual checks for the
maintainer:

1. The conflict prompt, which only an attended run asks.
2. The attended confirmation of the maintainer as validator.
3. A second person in `CODEOWNERS` becoming the validator. Adding a
   `CODEOWNERS` file to a second copy and rerunning step 4 covers it, if the
   maintainer wants it checked before merge.
4. The records closing line in an attended run, which prints the same text
   as the unattended one.
