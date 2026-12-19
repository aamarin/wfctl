# Research: acceptance trace

## Git calls for the stale walkthrough check

- Decision: three calls per `ran at` row, each exiting 0 in every outcome.
  1. `git rev-list --no-walk --ignore-missing <commit>` prints the full id, or nothing when git can't resolve it.
  2. `git rev-list <full> --not HEAD` prints nothing when the commit is an ancestor of HEAD.
  3. `git diff --name-only <full> HEAD -- . ':!tests' ':!docs' ':!changes'` lists the code files that differ. When it lists any, `git log --full-history --format='%h %s' <full>..HEAD -- . ':!tests' ':!docs' ':!changes'` lists the commits for the message.
- Rationale: pre-open's git session raises on any non-zero exit and records the whole run as an error. `git merge-base --is-ancestor` and `git rev-parse --verify` both exit 1 for an ordinary "no", so they can't be used. Checked on this branch on 2026-12-18: `deadbee` printed nothing with exit 0, `b417c07` printed its full id, and the diff from `b417c07` printed nothing because only `docs/` changed.
- Alternatives considered: catching the error per row. We didn't choose it because a timeout or a broken repository would then read as one stale row instead of an error.

## Reading the agreed criteria

- Decision: the `- [ ]` and `- [x]` items under the first `##` heading whose text contains "acceptance criteria", case ignored, up to the next `##` heading. A continuation line indented under an item belongs to that item and isn't a new one.
- Rationale: #1278's agreed scope lists its six criteria this way. `agreed-scope-kept-with-specs.md` rejected comparing only the criteria because issues have no fixed format, so this reader only numbers what it finds and says so when it finds no heading.
- Alternatives considered: every checkbox in the issue. We didn't choose it because issues also use checkboxes for task lists outside the criteria.

## The `check-body` subjects

- Decision: one subject per problem, naming the criterion or case: `AC<n> has no obligation`, `AC<n> waits on the maintainer`, `O<k> names AC<n>`, `test plan predates the agreed scope`, `no test plan`, and `C<k> walkthrough is stale`.
- Rationale: `check-body` looks for a `person` problem's subject in the PR body, and the agreed-scope check already uses a distinct phrase per problem so a body that only mentions the topic doesn't count. Only `AC<n> waits on the maintainer` is a `person` problem, so it is the one a PR body has to name.

## Listing commits in a stale line

- Decision: list up to two commits, newest first, and `…and <n> more` for the rest.
- Rationale: the issue asks for a brief count and exceptions by default, and the first two commits are enough to show which change made the row stale.
