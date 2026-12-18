# Live check in real worktrees (C27)

## Status on 2026-12-18

The maintainer ran the full script and `real-tmux-check.py` at `0df00de9`, the
final commit of PR #1276, in their own terminal. The full script reported 0
failed, including the steps with approvals (output in `live-check-0df00de9.log`).
The restart through real `workmux` and tmux passed, and the pane received
`/end-session restart`, `/clear`, and `/start-session`.

## Status on 2026-12-17

The maintainer ran the full script at `7994270e` in their own terminal, including
the steps with approvals, and nothing failed (output in
`live-check-7994270e.log`). The first run had 3 failures, because the script
expected the old wording of two refusal messages. `wfctl` refused in all three
cases, and the script now expects the new wording.

The maintainer also ran `real-tmux-check.py`, which restarts a session through
real `workmux` and tmux, and it passed. Its first run failed, because its
stand-in agent reported `waiting`, which `workmux` treats as an open dialog. The
stand-in now reports `done`.

## Earlier runs

On 2026-12-16 at `d0156f35`, the steps that need no person ran again, and all 8 checks
passed. The steps with approvals last ran at `6b3f5401`, as described below. The
script now expects the agent's refusal in its new wording.

Run on 2026-12-16 at `6b3f5401` by the maintainer in their own terminal, with
`evidence/live-check.py`. They typed both review sign-offs. Every check passed.

The script uses a scratch repository with its own `origin`, a worktree for each
branch, and one `WFCTL_STATE_DIR`, all in a temporary folder. Three things are
stand-ins:

1. The script writes the reviewers' reports, so no model reviewed anything.
2. A small program takes the place of `workmux` and records what wfctl would type
   into a pane. No real pane was cleared or kept.
3. Each worktree's session is a `WFCTL_SESSION_ID` the script sets.

The upgrade steps of `quickstart.md` ran separately (C43, in `walkthroughs.md`), and
so did the Stop hook timing (C49, in `hook-timing.md`).

## Output

```text
wfctl from 1212-isolate-shared-state at 6b3f5401a81c30f8424032abeb982df10f7e3084, a person ran the approvals

## Set up
[11-aaa] $ wfctl start
    ✓ Session started — step: brainstorm, next: /speckit.brainstorm
    exit 0
[22-bbb] $ wfctl start
    ✓ Session started — step: brainstorm, next: /speckit.brainstorm
    exit 0
PASS  both branches are on one commit

## Auto-approve
[11-aaa] $ wfctl auto-approve on
    ✓ auto-approve — design gates answered into the record, review stops run through, approval moves to the PR
    exit 0
[22-bbb] $ wfctl auto-approve
    auto-approve off
      no grant on record
    exit 0
PASS  auto-approve is on for 11-aaa and off for 22-bbb

## Review history
[11-aaa] $ wfctl review start code
    code run 001 · round 1 of 4 · 1 commit since 478c677 · head e43825c
    reports: <tmp>/shared/app/11-aaa/reviews/code/runs/001/
    c1 claude
    c2 claude
    c3 claude
    exit 0
[11-aaa] $ wfctl review check code
    code run 001 · head e43825c
    c1 claude ✓
    c2 claude ✓
    c3 claude ✓
    complete: code reviewed through e43825c
    ✓ sent review notes to origin
    exit 0
[22-bbb] $ wfctl review start code
    code run 001 · round 1 of 4 · 1 commit since 478c677 · head e43825c
    reports: <tmp>/shared/app/22-bbb/reviews/code/runs/001/
    c1 claude
    c2 claude
    c3 claude
    exit 0
PASS  22-bbb starts at round 1 of 4 with no earlier runs

## Sign-off
--- Sign off on 11-aaa: type e43825c when asked.
[11-aaa] $ wfctl review sign-off
    (typed by a person) exit 0
PASS  the sign-off on 11-aaa was made
PASS  the sign-off is in 11-aaa's folder and not in 22-bbb's

## Verify
[11-aaa] $ wfctl verify
    → true
    ✓ verified — 1 of 1 passed at e43825c
    ⚠ working tree has uncommitted changes — commit to reach ● implement
    ℹ wfctl.json declares no verify_light, so every review round runs the full list.
      Declare a light list to run between rounds, or set "verify_light": [] to keep full runs.
    exit 0
[11-aaa] $ wfctl status --json
    {"version": "1.6", "issue": "11", "branch": "11-aaa", "spec_dir": null, "session_started": true, "session_open": tru … (cut)
    exit 0
[22-bbb] $ wfctl status --json
    {"version": "1.6", "issue": "22", "branch": "22-bbb", "spec_dir": null, "session_started": true, "session_open": tru … (cut)
    exit 0
PASS  11-aaa has a verify result and 22-bbb has none

## Session restart
[11-aaa] $ wfctl hook session-restart
    exit 0
    typed so far: ['11-aaa /end-session restart']
[22-bbb] $ wfctl end
    ✓ Session closed — brainstorm, boundary unanswered, tree dirty.
      Summary: <tmp>/shared/app/22-bbb/session-summary.md
    exit 0
[11-aaa] $ wfctl hook session-restart
    {"systemMessage": "session restart held: /end-session restart recorded no stop \u2014 context not cleared; run /end-session restart yourself, and the hook sends /clear once the stop is recorded"}
    exit 0
    typed after 22-bbb ended: ['11-aaa /end-session restart']
PASS  11-aaa is asked for its handoff once, and 22-bbb's end doesn't clear its pane

## Handoff
[11-aaa] $ wfctl end
    ✓ Session closed — brainstorm, boundary unanswered, tree dirty.
      Summary: <tmp>/shared/app/11-aaa/session-summary.md
    exit 0
[22-bbb] $ wfctl status --session
    #22  22-bbb
    ⚠ this branch is not open for you — `/start-session` takes it over
    ────────────────────────────────────
    (no spec dir found)
    brainstorm   ○  ← current
      architecture     ○
      threat-baseline  ○
      software-design  ○
      design-doc       ○
    specify      ○
    clarify      ○
    plan         ○
      plan-review      ○
    tasks        ○
    exit 0
PASS  22-bbb doesn't show 11-aaa's handoff

## Measurement
[11-aaa] $ wfctl measure
    ✓ measured 11-aaa (1 interval, open)
      tokens out unavailable · agent time unavailable · effort unavailable · waiting unavailable
      reviews 1 (code 1) · from earlier fixes: unavailable
      attribution: no calls
      unavailable 15: tokens.input, tokens.cache_write, tokens.cache_read, tokens.output, calls, agent_time, agent_effort, uncertain_effort, measuring_time, waiting_time, prompts, compactions, pr_opened, context_split, active_effort
      <tmp>/specs/11-aaa/measurement.md
    exit 0
[22-bbb] $ wfctl measure
    ✓ measured 22-bbb (1 interval, open)
      tokens out unavailable · agent time unavailable · effort unavailable · waiting unavailable
      reviews 1 (code 1) · from earlier fixes: unavailable
      attribution: no calls
      unavailable 16: tokens.input, tokens.cache_write, tokens.cache_read, tokens.output, calls, agent_time, agent_effort, uncertain_effort, measuring_time, waiting_time, prompts, compactions, review_time, pr_opened, context_split, active_effort
      <tmp>/specs/22-bbb/measurement.md
    exit 0
    11-aaa: 1 review runs, events ['end', 'mode', 'notify-action', 'review-complete', 'review-sign-off', 'review-start', 'session-restart', 'session-restart-send', 'start', 'verify']
    22-bbb: 1 review runs, events ['end', 'review-start', 'start']
PASS  each measurement holds its own one review run

## Rounds stay used after a rename
[55-old] $ wfctl review start code
    code run 001 · round 1 of 4 · 1 commit since 478c677 · head 076fb7d
    reports: <tmp>/shared/app/55-old/reviews/code/runs/001/
    c1 claude
    c2 claude
    c3 claude
    exit 0
[55-old] $ wfctl review start code
    code run 002 · round 2 of 4 · 1 commit since 478c677 · head 076fb7d
    reports: <tmp>/shared/app/55-old/reviews/code/runs/002/
    earlier: run 001 · none completed · findings unrecorded · brief.md
    c1 claude
    c2 claude
    c3 claude
    exit 0
[55-old] $ wfctl review start code
    code run 003 · round 3 of 4 · 1 commit since 478c677 · head 076fb7d
    reports: <tmp>/shared/app/55-old/reviews/code/runs/003/
    earlier: runs 001-002 · none completed · findings unrecorded · brief.md
    c1 claude
    c2 claude
    c3 claude
    exit 0
[55-old] $ wfctl review start code
    code run 004 · round 4 of 4 · 1 commit since 478c677 · head 076fb7d
    reports: <tmp>/shared/app/55-old/reviews/code/runs/004/
    earlier: runs 001-003 · none completed · findings unrecorded · brief.md
    c1 claude
    c2 claude
    c3 claude
    exit 0
[55-old] $ wfctl review start code
    ✗ code has run 4 of 4 rounds on this branch, the most review.rounds allows
      Ask the user to sign off, and run `wfctl review sign-off` once they say to.
    exit 1
PASS  round 5 is refused after a rename to 55-new
[55-old] $ wfctl review start code
    ✗ code has run 4 of 4 rounds on this branch, the most review.rounds allows
      4 of them ran while this branch was named 55-old
      Ask the user to sign off, and run `wfctl review sign-off` once they say to.
    exit 1
PASS  round 5 is refused after a rename to 66-other-issue

## The agent's sign-off past another branch's blocker
[44-one] $ wfctl auto-approve on
    ✓ auto-approve — design gates answered into the record, review stops run through, approval moves to the PR
    exit 0
[44-one] $ wfctl review start security
    security run 001 · round 1 of 4 · 1 commit since 478c677 · head 6fcaa50
    reports: <tmp>/shared/app/44-one/reviews/security/runs/001/
    s1 claude
    s2 claude
    s3 claude
    exit 0
[44-one] $ wfctl review check security
    security run 001 · head 6fcaa50
    s1 claude ✓
    s2 claude ✓
    s3 claude ✓
    complete: security reviewed through 6fcaa50
    ✓ sent review notes to origin
    exit 0
[44-one] $ wfctl review start code
    code run 001 · round 1 of 4 · 1 commit since 478c677 · head 6fcaa50
    reports: <tmp>/shared/app/44-one/reviews/code/runs/001/
    c1 claude
    c2 claude
    c3 claude
    exit 0
[44-one] $ wfctl review check code
    code run 001 · head 6fcaa50
    c1 claude ✓
    c2 claude ✓
    c3 claude ✓
    complete: code reviewed through 6fcaa50
    ✓ sent review notes to origin
    exit 0
[44-one] $ wfctl review start security
    security run 002 · round 2 of 4 · 1 commit since 6fcaa50 · head 8c4d1d3
    reports: <tmp>/shared/app/44-one/reviews/security/runs/002/
    earlier: run 001 · findings unrecorded · brief.md
    s1 claude
    s2 claude
    s3 claude
    exit 0
[44-one] $ wfctl review check security
    security run 002 · head 8c4d1d3
    s1 claude ✓
    s2 claude ✓
    s3 claude ✓
    complete: security reviewed through 8c4d1d3
    ✓ sent review notes to origin
    exit 0
[44-one] $ wfctl review start code
    code run 002 · round 2 of 4 · 1 commit since 6fcaa50 · head 8c4d1d3
    reports: <tmp>/shared/app/44-one/reviews/code/runs/002/
    earlier: run 001 · findings unrecorded · brief.md
    c1 claude
    c2 claude
    c3 claude
    exit 0
[44-one] $ wfctl review check code
    code run 002 · head 8c4d1d3
    c1 claude ✓
    c2 claude ✓
    c3 claude ✓
    complete: code reviewed through 8c4d1d3
    ✓ sent review notes to origin
    exit 0
[44-one] $ wfctl review start security
    security run 003 · round 3 of 4 · 1 commit since 8c4d1d3 · head 449fa39
    reports: <tmp>/shared/app/44-one/reviews/security/runs/003/
    earlier: runs 001-002 · findings unrecorded · brief.md
    s1 claude
    s2 claude
    s3 claude
    exit 0
[44-one] $ wfctl review check security
    security run 003 · head 449fa39
    s1 claude ✓
    s2 claude ✓
    s3 claude ✓
    complete: security reviewed through 449fa39
    ✓ sent review notes to origin
    exit 0
[44-one] $ wfctl review start code
    code run 003 · round 3 of 4 · 1 commit since 8c4d1d3 · head 449fa39
    reports: <tmp>/shared/app/44-one/reviews/code/runs/003/
    earlier: runs 001-002 · findings unrecorded · brief.md
    c1 claude
    c2 claude
    c3 claude
    exit 0
[44-one] $ wfctl review check code
    code run 003 · head 449fa39
    c1 claude ✓
    c2 claude ✓
    c3 claude ✓
    complete: code reviewed through 449fa39
    ✓ sent review notes to origin
    exit 0
[44-one] $ wfctl review start security
    security run 004 · round 4 of 4 · 1 commit since 449fa39 · head a63c834
    reports: <tmp>/shared/app/44-one/reviews/security/runs/004/
    earlier: runs 001-003 · findings unrecorded · brief.md
    s1 claude
    s2 claude
    s3 claude
    exit 0
[44-one] $ wfctl review check security
    security run 004 · head a63c834
    s1 claude ✓
    s2 claude ✓
    s3 claude ✓
    complete: security reviewed through a63c834
    ✓ sent review notes to origin
    exit 0
[44-one] $ wfctl review start code
    code run 004 · round 4 of 4 · 1 commit since 449fa39 · head a63c834
    reports: <tmp>/shared/app/44-one/reviews/code/runs/004/
    earlier: runs 001-003 · findings unrecorded · brief.md
    c1 claude
    c2 claude
    c3 claude
    exit 0
[44-one] $ wfctl review check code
    code run 004 · head a63c834
    c1 claude ✓
    c2 claude ✓
    c3 claude ✓
    complete: code reviewed through a63c834
    ✓ sent review notes to origin
    exit 0
[44-two] $ wfctl auto-approve on
    ✓ auto-approve — design gates answered into the record, review stops run through, approval moves to the PR
    exit 0
[44-two] $ wfctl review agent-sign-off --head d8d6e4e
    ✗ security has used 4 of 4 rounds, and 0 of them ran on this branch, so a person has to sign off
      The run stops here. Ask the user to sign off with wfctl review sign-off --head d8d6e4e.
    exit 1
PASS  the agent can't sign off on 44-two, which ran none of the rounds
PASS  nothing was written
[44-two] $ wfctl review start code
    ✗ code has run 4 of 4 rounds on this branch, the most review.rounds allows
      Ask the user to sign off, and run `wfctl review sign-off` once they say to.
    exit 1
PASS  review start asks for the user
--- Sign off on 44-two: type d8d6e4e when asked.
[44-two] $ wfctl review sign-off
    (typed by a person) exit 0
PASS  a person signed off on 44-two
[44-two] $ wfctl review start security
    security run 001 · round 1 of 4 since the sign-off at d8d6e4e · 6 commits since 478c677 · head bcd41d7
    reports: <tmp>/shared/app/44-two/reviews/security/runs/001/
    s1 claude
    s2 claude
    s3 claude
    exit 0
[44-two] $ wfctl review check security
    security run 001 · head bcd41d7
    s1 claude ✓
    s2 claude ✓
    s3 claude ✓
    complete: security reviewed through bcd41d7
    ✓ sent review notes to origin
    exit 0
[44-two] $ wfctl review start code
    code run 001 · round 1 of 4 since the sign-off at d8d6e4e · 6 commits since 478c677 · head bcd41d7
    reports: <tmp>/shared/app/44-two/reviews/code/runs/001/
    c1 claude
    c2 claude
    c3 claude
    exit 0
[44-two] $ wfctl review check code
    code run 001 · head bcd41d7
    c1 claude ✓
    c2 claude ✓
    c3 claude ✓
    complete: code reviewed through bcd41d7
    ✓ sent review notes to origin
    exit 0
[44-two] $ wfctl review start security
    security run 002 · round 2 of 4 since the sign-off at d8d6e4e · 1 commit since bcd41d7 · head 637b2b0
    reports: <tmp>/shared/app/44-two/reviews/security/runs/002/
    earlier: run 001 · findings unrecorded · brief.md
    s1 claude
    s2 claude
    s3 claude
    exit 0
[44-two] $ wfctl review check security
    security run 002 · head 637b2b0
    s1 claude ✓
    s2 claude ✓
    s3 claude ✓
    complete: security reviewed through 637b2b0
    ✓ sent review notes to origin
    exit 0
[44-two] $ wfctl review start code
    code run 002 · round 2 of 4 since the sign-off at d8d6e4e · 1 commit since bcd41d7 · head 637b2b0
    reports: <tmp>/shared/app/44-two/reviews/code/runs/002/
    earlier: run 001 · findings unrecorded · brief.md
    c1 claude
    c2 claude
    c3 claude
    exit 0
[44-two] $ wfctl review check code
    code run 002 · head 637b2b0
    c1 claude ✓
    c2 claude ✓
    c3 claude ✓
    complete: code reviewed through 637b2b0
    ✓ sent review notes to origin
    exit 0
[44-two] $ wfctl review start security
    security run 003 · round 3 of 4 since the sign-off at d8d6e4e · 1 commit since 637b2b0 · head 2115da0
    reports: <tmp>/shared/app/44-two/reviews/security/runs/003/
    earlier: runs 001-002 · findings unrecorded · brief.md
    s1 claude
    s2 claude
    s3 claude
    exit 0
[44-two] $ wfctl review check security
    security run 003 · head 2115da0
    s1 claude ✓
    s2 claude ✓
    s3 claude ✓
    complete: security reviewed through 2115da0
    ✓ sent review notes to origin
    exit 0
[44-two] $ wfctl review start code
    code run 003 · round 3 of 4 since the sign-off at d8d6e4e · 1 commit since 637b2b0 · head 2115da0
    reports: <tmp>/shared/app/44-two/reviews/code/runs/003/
    earlier: runs 001-002 · findings unrecorded · brief.md
    c1 claude
    c2 claude
    c3 claude
    exit 0
[44-two] $ wfctl review check code
    code run 003 · head 2115da0
    c1 claude ✓
    c2 claude ✓
    c3 claude ✓
    complete: code reviewed through 2115da0
    ✓ sent review notes to origin
    exit 0
[44-two] $ wfctl review start security
    security run 004 · round 4 of 4 since the sign-off at d8d6e4e · 1 commit since 2115da0 · head 2d1e0b2
    reports: <tmp>/shared/app/44-two/reviews/security/runs/004/
    earlier: runs 001-003 · findings unrecorded · brief.md
    s1 claude
    s2 claude
    s3 claude
    exit 0
[44-two] $ wfctl review check security
    security run 004 · head 2d1e0b2
    s1 claude ✓
    s2 claude ✓
    s3 claude ✓
    complete: security reviewed through 2d1e0b2
    ✓ sent review notes to origin
    exit 0
[44-two] $ wfctl review start code
    code run 004 · round 4 of 4 since the sign-off at d8d6e4e · 1 commit since 2115da0 · head 2d1e0b2
    reports: <tmp>/shared/app/44-two/reviews/code/runs/004/
    earlier: runs 001-003 · findings unrecorded · brief.md
    c1 claude
    c2 claude
    c3 claude
    exit 0
[44-two] $ wfctl review check code
    code run 004 · head 2d1e0b2
    c1 claude ✓
    c2 claude ✓
    c3 claude ✓
    complete: code reviewed through 2d1e0b2
    ✓ sent review notes to origin
    exit 0
[44-two] $ wfctl review agent-sign-off --head b34da2c
    ✓ signed off through b34da2c as auto-approve
      Name this sign-off and b34da2c in the PR body, with the issues filed for unfixed nonmaterial findings.
    ✓ sent review notes to origin
    exit 0
PASS  after 4 clean rounds of its own, the agent can sign off

## A reused branch name, WFCTL_STATE_DIR set
[33-ddd] $ wfctl auto-approve on
    ✓ auto-approve — design gates answered into the record, review stops run through, approval moves to the PR
    exit 0
[33-ddd] $ wfctl auto-approve
    auto-approve off — it was turned on for an earlier branch with this name
      Run wfctl auto-approve on to turn it on for this branch.
    exit 0
PASS  auto-approve is off and the line says why

## A reused branch name, WFCTL_STATE_DIR not set
[33-ddd] $ wfctl auto-approve on
    ✓ auto-approve — design gates answered into the record, review stops run through, approval moves to the PR
    exit 0
[33-ddd] $ wfctl auto-approve
    auto-approve off — it was turned on for an earlier branch with this name
      Run wfctl auto-approve on to turn it on for this branch.
    exit 0
PASS  auto-approve is off and the line says why

0 failed
Files kept in /tmp/wfctl-live-cw4ntrrk
```
