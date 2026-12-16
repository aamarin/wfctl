# Walkthroughs

Run on 2026-12-15 at a6c3ecdf plus the docs commit that follows it.

## C43: the upgrade instructions

A test repository held state as an older wfctl leaves it: auto-approve on, a passed
verify, four code rounds, and a sign-off, none with a branch ID. The run followed
`docs/reference.md` and `changes/1212.change.md` in both setups.

1. **Default setup.** `wfctl status` showed auto-approve off and said why, and said
   the old sign-off opens no more rounds. `wfctl review start code` refused at 4 of
   4. After `wfctl auto-approve on` and a new sign-off, auto-approve was on and the
   next review was round 1 of 4.
2. **Shared folder.** `wfctl start` and `wfctl doctor` named the old files. Status
   showed auto-approve off and the definition of done unverified. The review refusal
   named the old rounds and their folder. After `wfctl auto-approve on`, a new
   sign-off, and `wfctl verify`, all three counted and the next review was round 1
   of 4.

Both files carry every FR-025 instruction. `docs/reference.md` no longer says that
branches share one log or folder, except where it describes an older wfctl.

## C45: the handoff in shipped skills

No file under `wfctl/agents/` says that branches share a handoff, and neither do the
copies `uv run wfctl install-skills` wrote. In one shared folder, both branches ended
a session, and each handoff got a rejected plan review BLOCKER and an open finding at
the path `wfctl state-dir` prints. Each handoff and each `wfctl status --session`
report showed only its own branch's entries, and nothing was written at the top of
the folder. The entries were appended by a script, not by an agent following the
skill.

## Replays on older code

| Case | Code | Result |
| --- | --- | --- |
| C3 | 950b2845 | Its first failure had the wrong cause, an invalid `verify` value in the test. With the test fixed, it fails because `22-bbb` has no `verify.json` |
| C11, C16 | 950b2845 | All four runs fail on an assertion: auto-approve reads on, and `review start` changes the old files |
| C20 | 503d42d4 | Fails on an assertion. The first version, at 75c920a3, wrote an event that named the branch, so its unnamed case tested nothing. It was fixed before the code was committed |
