# Quickstart: doctor and accept report a testing policy that isn't shaped like one

In a scratch repository with wfctl installed:

1. Write `docs/architecture/testing-policy-ci.md` with `status: proposed`,
   `diagram: data-flow`, and `owner: someone` in its frontmatter, a `## Rules`
   section, no `## Exemptions`, a fenced drawing under `## Boundary` whose labels
   also appear in the record's text, and a `## Log` section, so the only
   problems are the two shape problems.
2. Run `uv run wfctl doctor`. It prints two `⚠` lines for `testing-policy-ci`
   and exits 0.
3. Run `uv run wfctl arch check-accept testing-policy-ci`. It exits 1 and lists
   the same two problems.
4. Change `status` to `accepted` and run `uv run wfctl doctor` again. It prints
   `✗` lines and exits 1.
5. Remove `owner`, add `## Exemptions`, and run `uv run wfctl doctor`. It prints
   nothing about the record.
