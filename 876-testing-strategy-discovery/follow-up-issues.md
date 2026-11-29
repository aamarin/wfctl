# Follow-up issues from #876

This repository's tracker isn't configured here, so `wfctl issue create` skipped
these. File each one with `gh issue create --title "<title>" --body-file <file>`
from your own shell, then give the numbers to the next session so it can replace
"the `arch check` follow-up" and "the `arch accept` follow-up" in `plan.md`,
`research.md`, and `data-model.md`.

---

## 1. `wfctl doctor` reports a malformed testing policy record

### Body

Currently, nothing in wfctl checks that a `testing-policy*` record has a policy's
shape. The `testing-strategy` skill checks this on each of its runs, but a record
written by hand, or by another agent, is never checked.

This issue moves that check into `wfctl doctor`'s record validation
(`_arch.validate`), where the orphan check already lives. It reports, in any
repository:

1. A policy record whose frontmatter holds a key other than `status`, `diagram`,
   `governs`, and `supersedes`.
2. A repo-wide policy, which has no `governs` field, that lacks `## Rules` or
   `## Exemptions`.
3. An area policy, which has a `governs` field, that lacks `## Adds` or
   `## Relaxes`, or that carries `## Rules` or `## Exemptions`.
4. A record whose name starts with `testing-policy` but isn't shaped like a
   policy.

`wfctl arch accept` also refuses to accept a record that fails any of these.
`wfctl arch check` isn't the place for it, since that command checks one
record's commit state and never reads the arch root.

This starts after #877 merges, so the check enforces a format that a planning
skill already reads.

---

## 2. `wfctl arch accept` marks the superseded record

### Body

Currently, `wfctl arch accept` changes only the record it accepts. When the
accepted record names another in `supersedes`, the old record stays `accepted`
until the next `/testing-strategy` run changes its `status` to `superseded` and
appends a `Log` line. Until that run, both records are in force, and a reader
has to work out which one wins.

This issue has `wfctl arch accept` do that step itself. When the record it
accepts has a `supersedes` field, it:

1. Changes the named record's `status` from `accepted` to `superseded`.
2. Appends `- <YYYY-MM-DD>  superseded  — by <slug>` to that record's `## Log`.
3. Edits nothing else in it.

Once this ships, the skill's supersession step (`testing-strategy` section 7)
can be removed.

---

## 3. Report test coverage in CI without a threshold

### Body

wfctl's accepted `testing-policy` says no change has to meet a coverage
threshold, and that coverage is reported so a drop is visible. Currently, CI
doesn't measure coverage, so the policy describes a report that doesn't run.

This issue adds it:

1. Add `pytest-cov` to the `dev` extra in `pyproject.toml`, pinned the same way
   as `ruff`.
2. Have the `test` job in `.github/workflows/ci.yml` run the suite with coverage
   and write the summary to the job summary.
3. Set no `--cov-fail-under`, since the policy rejects a threshold.

`wfctl verify` stays as it is. A contributor who wants the number locally runs
`uv run pytest --cov=wfctl`.
