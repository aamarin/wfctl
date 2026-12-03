# Contract: what the skill prints and writes

These are the exact strings the edited skill uses. The tests in
`tests/test_testing_strategy_skill.py` look for the parts marked as pinned,
and the pfms rerun checks the rest in its output. A `<...>` part is filled
in at run time.

## Records closing line (case 1, section 12)

If the domain page names no contexts and the area-reason record list isn't
empty, the run prints this in place of the no-contexts line:

```
No contexts on the domain page, so no area interviews are offered. These accepted records show a reason for an area policy:
  - <slug>: <reason, in plain words>
To tie them to areas, write a domain page with a Contexts line (/model-the-domain does this), then run /testing-strategy again. Or name an area.
```

One `  - ` line follows for each record. The line prints attended or
unattended, and whether or not `testing-policy` is accepted, because the new
section 2 item prints it on every run.

Pinned: `These accepted records show a reason for an area policy:` and
`/model-the-domain` in section 12, and the section 2 item. These lines sit in
fenced blocks, so the tests read a section's raw text rather than `_section`'s
output, which strips fences.

## No-contexts line (unchanged)

If the list is empty, the run prints today's line:

```
No contexts on the domain page, so no area interviews are offered. Name an area to ask for one.
```

Pinned: the line, byte for byte, stays in section 12.

## Notes page evidence for a record with no area (case 1, section 11)

```
- <slug> (accepted): <reason, in plain words>, with no area to tie it to.
```

## Conflict prompt (case 2, section 3, attended)

```
Two files disagree on <the question, in plain words>:
  - <file>:<line> <what it says>
  - <file>:<line> <what it says>
Which one is true?
```

The answer goes under `## Answers` with the date, and both citations stay
under `## Evidence`.

## Conflict open decision (case 2, section 9, unattended)

```
- <the question, stated as the rule it would set>. Decides: the maintainer. Default: <the stricter reading>, since <file>:<line> <what it says> and <file>:<line> <what it says>.
```

The item keeps section 9's shape, and the `since ... and ...` clause follows
the default. For a conflict over a fact, the stricter reading is the answer
that makes more rules apply. In the pfms rerun, the item reads like this:

```
- The repository keeps an E2E suite, run by `pnpm test:e2e`. Decides: the maintainer. Default: it keeps one, since AGENTS.md:294 names `pnpm test:e2e` as the E2E command and .claude/context/testing.md:167 says no E2E suite is used.
```

Pinned in section 3: a step that says two files conflict only when they give
opposite answers to the same part of a question, and a sentence saying no file
outranks another because of its type or how recently it changed.

## Validator in the drawing (case 3, section 4 step 5)

If the repository names no second reviewer, the drawing's top line reads:

```
change ──▶ agent classifies it ──▶ the maintainer validates the classification, at the PR
```

Unattended, `## Open decisions` carries:

```
- The maintainer validates each exemption claim at the PR. Decides: the maintainer. Default: the maintainer validates each exemption claim at the PR.
```

Pinned in section 4: `the maintainer validates the classification, at the PR`,
and a sentence saying the validator is never the agent that classified the
change.

## Grant line (case 4, skill and wrapper frontmatter)

```
allowed-tools: Read Glob Grep Write Edit Bash(wfctl arch context*) Bash(wfctl arch-root) Bash(wfctl arch check*) Bash(wfctl status --json) Bash(uv run wfctl arch context*) Bash(uv run wfctl arch-root) Bash(uv run wfctl arch check*) Bash(uv run wfctl status --json)
```

Pinned: both files carry this line, its tokens equal `_GRANTS`, and no
`Bash(...)` pattern matches `wfctl arch accept testing-policy` or
`uv run wfctl arch accept testing-policy`.
