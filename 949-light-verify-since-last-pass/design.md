# A light verify picks tests from changes since its last pass

Contexts: consumer-repo

This file replaces the recorded "no spec" for #949. That answer said the change saves nothing between runs, which stopped being true when the design began to save failures and declarations. The maintainer asked for a spec on 2026-12-26.

**Implementation is deferred** until the four-worker measurements (#1402) and the participation trial are in (maintainer, 2026-12-26). `trial-plan.md` holds the trial, and `managed-selection.md` evaluates letting wfctl store the declaration.

## Problem Statement

After a small fix, a light run tests that fix, the tests the agent thinks are at risk, and every test file that has failed on the branch. A long branch no longer repeats the tests for its whole history on each run.

## Recommended Direction

1. Run long light runs on four workers first, as a small change of its own (#1402). It needs no saved state, and the same tests run.
2. Observe agents saying which tests are at risk in ordinary work, before writing most of the code.
3. If the trial shows both thresholds are reachable, build the smallest version that meets `spec.md`.

## Software design decisions

- docs/architecture/design/949-light-run-measures-from-last-pass.md — a light run measures from the last pass, adds the tests the agent declares, and keeps the files that failed

Level 2 has no record yet. If wfctl stores the declaration, that moves a boundary and needs one. The selection script stays in this repository and wfctl still judges every run, as `light-verify-between-review-rounds.md` already says.

## Key Assumptions to Validate

- Agents save a declaration often enough in ordinary work. The trial measures this.
- The tests they add stay cheap. The trial measures this too.

## MVP Scope

In: the starting point, declarations tied to the code they cover, kept failures, repeating an unfinished run, the whole suite when the log can't be trusted, the helper rule, and one path rule for the architecture drawing.

Out: commit trailers, a pytest plugin, a general marker for the files a test reads, and shipping any of this in wfctl.
