# Data model: testing-strategy outside wfctl

The skill keeps no state between runs. These are the values one run derives
from the files it reads, then writes into its closing lines, the notes page,
and the draft policy.

## Area-reason record list

Section 1 step 3 builds this list while it reads accepted records, whether or
not the repository has contexts.

| Field | Source | Example |
|---|---|---|
| record | the accepted record's slug | `account-deletion-controls` |
| reason | one of the three area reasons in the question bank | a mistake there is hard to undo |

- Only `accepted` records count. A `proposed` record showing a reason is left
  out, the same as today.
- A new section 2 item reads the list on every run. If it isn't empty and
  there are no contexts, the skill prints the records closing line, whatever
  the repo-wide policy's status. If it's empty, section 8 step 2 prints
  today's no-contexts line under today's conditions.
- Section 11 writes each entry under `## Evidence` with "no area to tie it to".
- The skill derives no area name from the list.

## Conflict

A conflict is two cited lines that give opposite answers to the same part of a
question from the question bank. Some bank questions ask two things, so the
skill splits a question into its parts before comparing.

| Field | Example |
|---|---|
| question | whether the repository uses an E2E suite |
| first | `AGENTS.md:294` lists `pnpm test:e2e` |
| second | `.claude/context/testing.md:167` says E2E is not used |

- Two lines that answer different parts or different questions aren't a
  conflict. The skill cites both under `## Evidence` and asks nothing.
- Unattended, the default is the stricter reading. For a fact, that's the
  answer that makes more rules apply, such as "the repository has an E2E
  suite".
- A third file that agrees with one side doesn't settle it.
- An accepted record is one side like any other file.
- Attended, the answer goes under `## Answers` with the date. Unattended, the
  question becomes an open decision carrying both citations.

## Validator

The validator is who the `## Boundary` drawing names as checking the agent's
classification. The skill resolves it in this order:

1. A second person in `CODEOWNERS`.
2. A review group the maintainer confirms validates exemption claims, which
   only an attended run can count.
3. Otherwise, the maintainer, at the PR.

The validator is never the classifying agent, and never blank. If it resolves
to 3, an attended run confirms it with the maintainer, and an unattended run
writes it as an open decision.

## Grant line

The grant line is the `allowed-tools` frontmatter in the skill and the
wrapper. Both carry the same eight entries; the four read-only commands bare,
and the same four after `uv run`. No entry matches `wfctl arch accept` in
either form.
