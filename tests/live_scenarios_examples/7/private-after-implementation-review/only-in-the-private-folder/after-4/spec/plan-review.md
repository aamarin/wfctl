# Plan Review Report

### PR-002: The exported file can be read by every account on the machine

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §4 The write`: creates the temporary file with the default mode, which is 0644 under the usual umask
- Finding: The temporary file and the export get mode 0644, so any other local account can read the user's transactions.
- Why it matters: The export holds the user's full financial history. This is a security finding.
- Suggested response: The maintainer decides. Owner-only files stop other accounts from reading them, but break an export into a folder a household shares.
- Corroborated by: single reviewer
