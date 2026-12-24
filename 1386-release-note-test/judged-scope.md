A release fails because a test reads a deleted release note

The test suite fails on a release branch, so 0.35.0 (PR #1385) can't merge.

`test_the_release_note_credits_the_test_only_with_what_it_checks` in `tests/test_asking_rules.py` opens `changes/1181.change.md` to check its wording. Cutting a release moves each note's text into the release commit and deletes the file. As a result, the test fails with `FileNotFoundError` on `release/v0.35.0`, on both Python 3.11 and 3.13. Every other test passes.

The test arrived with PR #1343 (#1181) on 2026-12-21. It passed there because the note file still existed.

## Fix

Delete the test. It checks only the wording of that one note, and the release consumes the note. The README test beside it stays.

## Done when

1. No test depends on a release note that a release deletes.
2. `release/v0.35.0`, updated from `main`, passes its checks.

