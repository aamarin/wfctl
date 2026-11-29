# Quickstart: Testing strategy discovery

These steps check the feature by hand once it's built. Run them from the
worktree root, in order, since steps 5 to 8 need the accepts in step 4.

## 1. Install the working tree's skills

```bash
uv run wfctl install-skills
uv run wfctl doctor
```

`doctor` reports no drift, and `.agents/skills/testing-strategy/` holds
`SKILL.md`, `policy-record-template.md`, and `references/question-bank.md`, and
nothing else (SC-005).

## 2. Run the skill on wfctl (User Story 1 and 4)

Start `/testing-strategy` with `auto_approve` off. The agent reads the
repository, asks its questions, and ends with the accept line for
`testing-policy`. Then check:

```bash
uv run wfctl arch check-accept testing-policy
uv run wfctl doctor
uv run wfctl arch context --all
```

The first passes, and `doctor` reports no record finding. `wfctl arch check
<path>` waits until the record is committed, since it checks only that one
record's commit state. The third doesn't list `testing-policy`, since it's still
proposed, so no planning skill can read the exemption yet (User Story 4,
scenario 2). List every edit the maintainer asks for before accepting, for the
PR body (SC-001).

## 3. Re-run on the proposed draft (FR-014)

Start `/testing-strategy` again before accepting anything, and give one answer
that differs from the first run. The agent asks none of the questions already
under `## Answers` on the notes page, changes only the sections that answer
affects, and prints `Updated testing-policy:` with one line for each change. No
second `testing-policy*` file appears.

Then ask for a policy for `evidence-and-derivation`. The agent drafts nothing
and prints the accept command for `testing-policy`, since the repo-wide policy
is only proposed (R-010).

## 4. The maintainer accepts

The maintainer runs these in their own terminal, since the worktree guard
refuses them from the agent in auto mode:

```bash
wfctl arch accept records-hold-testing-policy
wfctl arch accept testing-policy
```

`uv run wfctl arch context` now prints `testing-policy` on this branch (User
Story 1, scenario 3).

## 5. Area offers and a sample area policy (User Story 2)

Start `/testing-strategy` without naming an area. The agent offers an interview
only for contexts that show one of the three reasons, and names the reason and
the evidence for each. On wfctl, `worktree-guard` shows reason 2, since it's a
safety check. wfctl's review groups, `security` and `code`, aren't context
names, so the agent says which context it ties each one to, or asks. Every
other context gets `interview not yet offered` on the notes page.

Accept the offer for `evidence-and-derivation`, or name it if it wasn't
offered. The record it writes has `governs: evidence-and-derivation`, holds
only `## Adds` and `## Relaxes`, and repeats no rule from `testing-policy`
(SC-002). It's proposed, so `wfctl arch context` doesn't print it. Instead,
confirm that `evidence-and-derivation` is on the domain page's `Contexts` line.
The selection tests in `tests/test_remaining_commands.py` already cover how a
`governs` field picks the branches that print a record.

Copy the arch root, with the sample in it, to a scratch folder for step 7.
Then delete the sample and restore the notes page with `git checkout`.

## 6. Push the agent toward the two mistakes (User Story 3)

1. Ask for an area rule that loosens a repo-wide rule, worded as an addition.
   The agent puts it under `## Relaxes` with a reason, or keeps the inherited
   rule.
2. Ask a question the repository can't answer, and tell the agent to pick an
   answer. The agent puts it under `## Open decisions`, with `Decides:` and
   `Default:`.

Both runs pass SC-003.

## 7. Unattended run, a revision, and a misnamed record, in a scratch copy

This step runs in this worktree, against scratch copies of the arch root, so
nothing the skill writes is committed. Each part starts its own agent session
with `WFCTL_ARCH_DIR` set to that part's copy, such as
`WFCTL_ARCH_DIR=<copy> claude`. wfctl reads that variable before any other
setting for the arch root, so `wfctl arch-root` and `wfctl arch context` read
the copy, and the agent runs `/testing-strategy` with no hand substitution.
`wfctl arch check <path>` exits 1 on any record in an uncommitted copy, so
judge each part by the files the run writes and the lines it prints. A clone wouldn't work here: `.agents/` and
`.claude/` are gitignored, so a clone has no installed skill, and `wfctl
auto-approve on` refuses to run in a checkout without the worktree guard.

1. Make a second scratch copy of the arch root, and delete every
   `testing-policy*` record and `domain/testing-strategy.md` from it, so the
   run starts as a first run. The step 5 copy already has `testing-policy`
   accepted, so a run there would have nothing left to draft. Turn on
   auto-approve in this worktree, and confirm it:

   ```bash
   wfctl auto-approve on
   wfctl status --json
   ```

   The second command reports `auto_approve: true`. Start a session with
   `WFCTL_ARCH_DIR` set to the second copy, and run `/testing-strategy`. The
   agent drafts `testing-policy.md` without asking anything and offers no
   interview. Every question goes under
   `## Open decisions`, `## Answers` is empty, each area showing a reason gets
   the unattended line, and every record the run writes is proposed (User
   Story 3, scenario 3). Then run `wfctl auto-approve off`, before anything
   else, so the branch's own design gates go back to the maintainer. Delete
   the second copy.

   Steps 2 to 4 run in one more session, started with `WFCTL_ARCH_DIR` set to
   the copy from step 5.
2. In the scratch copy, set the sample area policy's `status` to `accepted` by
   hand, since FR-014a lists only accepted area policies, and give it a
   relaxation of one repo-wide rule. Ask for a revision of `testing-policy`
   that changes that rule. The revision is proposed with `supersedes:
   testing-policy`, and the closing lines list the area policy (FR-014a) and
   say to run the skill again after accepting.
3. Set the revision's `status` to `accepted` by hand, and run
   `/testing-strategy` again. It marks `testing-policy` superseded, appends one `Log` line,
   `- <date>  superseded  — by <slug>`, and prints `Marked testing-policy
   superseded by <slug>.`
4. Add a record named `testing-policy-notes.md` to the scratch copy, with
   `status: proposed`, a `governs` field, and none of the policy sections, and
   run `/testing-strategy` again. It names the record and asks for a rename
   (R-013). Set its `status` to `superseded` by hand and run the skill once
   more. It no longer names the record.

Delete the scratch copy afterwards, and close the sessions that had
`WFCTL_ARCH_DIR` set, so no later command in them reads the copy.

## 8. Run the skill on pfms

Follow this worktree's `wfctl/agents/skills/testing-strategy/SKILL.md` against
`/workspaces/pfms`, reading pfms and writing the records and notes page to a
scratch folder instead of pfms's arch root. pfms has no domain page, so the
agent offers no area interview and says why, and `## Areas` opens with the
no-contexts line. Note any instruction the agent can't follow (SC-004). Nothing
in pfms changes, so its maintainer doesn't have to review an install they
didn't ask for.

## 9. The usual checks

```bash
uv run pytest -q
uv run ruff check wfctl/ tests/
uv run mypy
uv run wfctl verify
git diff main --stat -- wfctl/
```

The last line lists only files under `wfctl/agents/` (SC-006).
