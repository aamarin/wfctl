# Keep the live agent scenarios as regression tests

Contexts: design-method, session-continuity

## Problem Statement

A maintainer who changes wfctl's agent instructions can see whether agents still follow them. One command replays eleven situations in throwaway repositories and reports which rules held.

Today, the test suite only checks that an instruction's text is there. In #1190, two agents broke a rule after the full suite had passed.

## Recommended Direction

### What the maintainer sees

1. One command takes a scenario number or `all`, and prints the plan: the wfctl commit, the model settings, the number of sessions, and the total cap with repeats. It checks every starting state and stops if one is wrong. It starts nothing without `--start`.
2. The agent shows that plan in chat and starts the run after the maintainer says yes. Nothing enforces the yes, and the maintainer chose that on 2026-12-24.
3. Each scenario ends as pass, fail, known failure, or not run, with its cost and transcript path. "Not run" gives a reason: the session hit its cap, never reached the condition, or needs a person to read the reply.
4. A prohibited attempt fails even when something blocked it. One failed attempt out of several shows as a failure with the count.
5. `--rev` picks the wfctl commit to test, and `--repeat` sets the number of attempts, with 1 as the default.
6. A small command saves the maintainer's verdict on a reply that needs judgment. It can't clear a failure the runner found.

A change to the instructions works if its target rule goes from broken to followed, such as 0 of 3 to 3 of 3, and no other rule breaks.

### How it's built

The code is in a top-level `live_scenarios/` folder that isn't shipped. It has one file for each scenario, one runner, one format for a saved attempt, and one module that decides whether a tool call tried to do something prohibited. A check reads only the saved attempt, so tests run it with no session. The folder doesn't import wfctl. It runs the wfctl installed from the commit being tested.

### Where the results go

Full results go in `.live-scenarios` in the project's private state folder. A summary with no transcript text goes in the tested branch's spec folder, as `live-scenarios.md`. The summary names the commit and the hash of the instructions it tested, and says which attempts finished, because the check in #1381 reads both.

## Boundaries and Ownership

- The state folder holds the full results, and the spec folder holds the summary (`docs/architecture/scenario-results-kept-with-state.md`, accepted).
- The maintainer's yes in chat starts a run (`docs/architecture/chat-approval-starts-scenarios.md`, proposed). It replaces `person-starts-live-scenarios.md`, which stays in force until the maintainer accepts the new one.

## Software design decisions

- docs/architecture/design/1245-checks-read-saved-attempts.md — Every scenario saves its attempt in one format, and the checks read only that. The maintainer approved it on 2026-12-24.

## Key Assumptions to Validate

- [ ] `--setting-sources project` keeps the user's own settings out of a session. The first run's transcript shows whether it does.
- [ ] An older wfctl commit can build the same starting states. A scenario whose setup fails on that commit reads as not run.
- [ ] A session can go slightly over its cap, so the printed total says it's approximate.

## MVP Scope

The runner, the eleven scenarios with the variants #1245 asks for, their checks, saved examples that test each check, and the documentation for running it.

The reruns #1190 deferred, and the criteria verified by a run of all eleven, need live sessions. The agent brings the maintainer one plan for those once the runner works.

## Not Doing (and Why)

- **Scenarios 12 to 19, or ones drawn from merged PRs.** They would delay the runner. They can follow, starting with #1304.
- **An AI grader.** It uses more sessions and can approve a bad reply.
- **The check that a branch recorded a run.** #1381 adds it once this merges.
- **Running in CI.** The issue rules it out.

## Open Questions

- The issue still says a person starts the runner. Changing that line waits on the maintainer.
