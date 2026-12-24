# `spec` does not apply

No behavior change: the change deletes one test that reads a release note file, and nothing wfctl does or prints changes. No significant design decision: one test function goes, and restoring it is a one-commit revert. No ownership change: nothing moves between components.
