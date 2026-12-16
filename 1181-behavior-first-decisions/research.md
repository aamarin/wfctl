# Research: Agents ask about behavior, not implementation

## Comparing sessions with and without the rules

- Decision: run each case in a new Claude Code session, in a scratch repository with
  its own state folder. One copy has the skills from the `origin/main` commit this
  branch last merged, and the other has this branch's, so only this change differs. Both
  get the same prompt, files, model configuration, and workflow rules.
- Rationale: a new session has no memory of the design, and the scratch repository
  keeps real branches and handoffs out of the comparison.
- Alternatives considered: reusing this session, which already knows the expected
  answers; and replaying old transcripts, which are private and can't show what the
  new rules would do.

The maintainer's personal reply skill loads in every Claude Code session on this
machine, so it's present on both sides. The comparison shows what the rules add to
it. It doesn't show how a user without that skill would fare, and the report says so.

## Checking the links

- Decision: one test lists the linking files and checks that each names the rules
  file's installed path and that the file ships.
- Rationale: `a-rule-is-expressed-as-a-check.md` asks for a check where a violation
  shows in an artifact. A missing link does. An unclear question in chat doesn't,
  until the user has already read it.
- Alternatives considered: a check on finished replies, which #476 retired.

## Keeping vendored skills unchanged

- Decision: compare them with the trunk once, using `git diff`, before the PR.
- Rationale: a permanent test would fail on the next planned upstream update.
- Alternatives considered: a test that pins their content hashes, for the same
  reason.

## Order with #1104

- Decision: edit `start-session` and `speckit-orchestrate` after #1104 merges.
- Rationale: #1104 adds a sentence to both, in the same section.
- Alternatives considered: editing now and resolving the conflict later. The other
  files don't depend on #1104, so they can go first.
