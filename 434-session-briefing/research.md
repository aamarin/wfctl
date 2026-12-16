# Research: Session briefing and the stale handoff check

Each item records a fact the plan relies on, checked against the code on
2026-12-14 at `7419f2b5`.

## R1. The auto-continue hook and an ask in the check route

- Decision: When the evidence is missing, contradictory, or inconclusive on a
  material decision, or the quoted action needs a person's approval, the
  agent asks and holds. It answers each auto-continue nudge with one short
  line, since a nudge is not the user's answer. The hook lets the stop through
  after three nudges that don't move the pipeline (its item 6), so the hold
  ends with no new code.
- Rationale: The restart hook sends `/start-session` (`_restart.py`,
  `START_TEXT`), and `_pipeline._RUN_COMMANDS` lists `/start-session`, so the
  prompt hook records that turn as `pipeline`. `_auto_continue._decide` then
  blocks a stop and names `next_command` unless status reports `attention`, a
  stall, or a finished story. The hook's nudge names a command, and it isn't
  the user's answer to the question, so the agent declines it. This session
  on 2026-12-14 held through three nudges that way before the maintainer
  answered.
- Alternatives considered: Raise `attention` for an ask in the check route, so
  the hook lets the stop through at once. We didn't choose this because
  `attention` is derived in the status payload for holds only a person can
  clear (`wfctl-owns-whether-a-worktree-wants-a-human`), and the session
  report's route isn't in that payload.
- History: the first version of this decision, before the maintainer answered
  #1172 on 2026-12-14, let the hook send the agent on to the pipeline's next
  command. The maintainer ruled that out, since it reads a nudge as an answer.

## R2. Where the route and the notices are computed

- Decision: Both are pure functions in `wfctl/session/_session_report.py`,
  called from `build_session_report`, with their inputs passed through
  `Readers`.
- Rationale: `build_session_report` already holds the issue, the tracker
  answers, the commits, the uncommitted list, the handoff, the last stop, and
  `base`, which carries `next_command` and `session_holder`. `Readers` lets a
  test build a report with no git and no tracker. The two new readers are the
  stale-since time and the window's commits.
- Alternatives considered: Compute them in `_pipeline.build_report`, so plain
  `status --json` carries them. `session-start-reads-branch-progress` already
  rejected a tracker call there.

## R3. The stale signal and the window

- Decision: The route reads `session.stale_handoff_since(agent_dir, branch)`,
  the function `wfctl start` reads for its warning. The window's start is a
  new function beside it in `wfctl/session/_session.py`, reading the event log
  through `wfctl.evidence.read_events`.
- Rationale: One reader for both keeps the route and the warning on the same
  stop (FR-005). `_session.py` already imports `last_stop_event` and
  `handoff_digest`, and the window needs both. `contexts-are-packages` allows
  `session` to import `evidence` today, so no new arrow is needed.
- The window's rule: walk the branch's events in file order. Find the latest
  `end` whose `summary_sha256` differs from the current handoff's digest, or
  whose `summary_written` is true. The window starts at that `end`'s `ts`. With
  no such `end`, the window is the whole branch, and the start time is `None`.
  The `end` rather than the next `start`, because `wfctl start` writes a
  `start` line only when `opens_a_new_sitting` says so, and nothing happens on
  the branch between an `end` and the next sitting. A commit made after `end`
  in the same turn falls inside the window, which only lengthens the list. The commits are `git log` over the branch's
  range with `--since=<ts>`, reusing `read_commits`' separators.
- The range for each branch kind (settled 2026-12-14, analyze C1):
  1. Issue branch: `read_commits`' range, `merge-base(trunk, HEAD)..HEAD`.
  2. Trunk branch: `HEAD` alone with `--since=<ts>`. The merge base there is
     the trunk's head once its commits are pushed, so `merge-base..HEAD` would
     hold only unpushed commits and hide the pushed work #1172 is about.
  3. No trunk found: the last 20 commits with `--since=<ts>`, and the `Start`
     line says "last 20 commits".
- An earlier `end` with no `summary_sha256` is skipped, so the walk reaches
  further back. The walk uses `last_stop_event`'s branch filter, where a line
  with no `branch` counts as the branch's.
- Logged actions (settled 2026-12-14, PR-038). The same walk collects every
  event after the window's start whose kind is `notify-action`,
  `review-complete`, `review-sign-off`, `review-first-sign-off`,
  `review-agent-sign-off`, or `sign-off`. `record_outward_action` in
  `wfctl/evidence/_events.py` writes `notify-action` for a push reported with
  `wfctl report-action`, for each `wfctl issue` and `wfctl change` write that
  landed (`issue-<verb>`, `change-<verb>`), and for `store-specs` and
  `store-reviews`. `_review.py` writes the review and sign-off events. The log
  is already read for the window, so this adds no file read.
- Push state. A plain `git push` writes no event, so the log alone can't show
  a push. One `git rev-list --left-right --count @{upstream}...HEAD` call
  gives `pushed`, `<n> ahead`, `<n> behind`, `<a> ahead, <b> behind`, or
  `no upstream`. Behind or diverged isn't a reason to sync by itself (E3
  answered, FR-008 rule 6). It runs only on the `check`
  route, under the existing git timeout, and a failure gives `unknown`.
- Not covered: a tracker write made with `gh` and a review run outside `wfctl
  review` leave no trace wfctl can read. Step 8 treats that as missing
  evidence, so the agent asks.
- The 20-entry cap (settled 2026-12-14, PR-034). Whether 20 is enough was
  checked against the last 40 branches merged to `main`. Their median is 19
  commits, the 90th percentile is 83, and 19 of the 40 had more than 20. A
  window with a start covers one or two sessions, so it usually fits. A
  window with no start covers the whole branch, or on a trunk branch its
  history, and often doesn't. This means a cap of 20 that dropped the rest
  without saying so would hide the commit that did the work. The cap stays at
  20 to keep the report short, and two rules keep it from hiding work:
  1. The line prints the total, such as `20 of 57 commits`.
  2. A list cut short is marked incomplete, and step 8 lets the agent conclude
     "not done" only from complete lists.
  We didn't choose a larger cap because it lengthens every report and still
  needs the same rule at its edge. We didn't choose a time bound for the
  window with no start, such as the handoff file's modification time, because
  rewriting the file with the same text moves the time forward and shortens
  the window, which hides work instead of showing it.
- Restart and compaction: nothing here is cached. The route is recomputed from
  the event log, the handoff, and git on every call, so a restarted or
  compacted session gets the same answer by running the report again (FR-013).

## R4. What "names something" reads

- Decision: `not names_no_first_action(handoff)` for a handoff `end` wrote,
  and `True` for any other non-empty handoff.
- Rationale: `names_no_first_action` returns `False` for a file without the
  template's title mark, which is a `worktree-handoff` document. An empty or
  whitespace handoff counts as no handoff, matching `stale_handoff_since`.

## R5. The In Flight notice

- Decision: The notice reads the `## In Flight` section of a handoff `end`
  wrote. It gives the `in-flight-unfilled` kind when `in_flight_unfilled` is true,
  and the `in-flight` kind when the section holds a line other than the
  ordinary answer. A section whose only list item starts with "Nothing;
  between tasks" gives none.
- Rationale: `end-session` writes "Nothing; between tasks" as the ordinary
  value (`end-session/SKILL.md`, step 4). The literal is defined beside
  `IN_FLIGHT_PLACEHOLDER` in `_session.py`, so a change to either shows up in
  one place. A `worktree-handoff` document has no such section and gives no
  notice.

## R6. Existing tests that pin the skill's step 8

- Decision: Rewrite the tests in `tests/test_start_session_asks_conditionally.py`
  that assert step 8's table rows, so they assert the `Start` line instruction
  and the three agent calls.
- Rationale: The tests from line 81 on read step 8's `SKILL.md` text. The behavior they guard,
  such as "an issue branch with no answer starts from its progress" and "ask
  when the issue line has no answer", moves into the route function, so each
  gets a unit test on the route as well.

## R8. The route after a compaction

Deferred to #682 on 2026-12-14, with R9. This branch installs neither hook.
After a compaction, step 8's rerun instruction is the only path, and spec.md
§ Assumptions records the limitation. The findings below are kept for #682.

- Decision: A managed Claude Code hook on `SessionStart` with the `compact`
  matcher runs `wfctl hook session-compact`. It prints the `Notices` and
  `Start` blocks and one line saying the handoff grants no authorization and
  that a question waiting on the user still waits. Claude Code adds a
  `SessionStart` hook's output to the agent's context after the compaction.
- Rationale: Before this, FR-013 relied on step 8's instruction to rerun the
  report. Compaction summarizes that instruction with the rest of the skill,
  so the rule that has to survive the compaction depended on surviving it.
  The hook puts the facts back after every compaction with nothing for the
  agent to remember. `MANAGED_HOOKS` and `_HOOK_MATCHERS` in `wfctl/cli.py`
  already hold one entry per managed hook and its matcher, and `doctor` reads
  the same table, so the hook adds a row to each, a `_HOOK_GONE` line, and a
  `_CLAUDE_ONLY_HOOKS` entry.
- Alternatives considered: Leave the rerun to step 8 and file a follow-up. We
  didn't choose this because the maintainer set surviving compaction as
  expected behavior on 2026-12-14. A `PreCompact` hook can't replace this
  hook, since its output shapes the compaction summary and doesn't print
  into the context after it. R9 uses one for a different job.
- Correction (2026-12-14): this section first said a `PreCompact` hook's
  output doesn't reach the agent at all. The hooks reference says that on
  exit 0 "Claude Code uses its stdout as instructions for the compaction
  summary", so it does reach the agent, indirectly. R9 records what that
  changes.
- Output wording: the hook prints a line telling the agent to read the
  handoff through `wfctl status --session` for the decisions and questions
  still open, and the `in-flight` notice's "quoted in the handoff below"
  doesn't apply to the hook's output, since no handoff follows it (FR-014).

## R9. Keeping the handoff current before a compaction

Part 2 below, the `PreCompact` hook, is deferred to #682 with R8. Part 1, the
agent's rule, stays on this branch (FR-015).

- Decision: Two parts, both reusing the handoff (FR-015):
  1. A rule for the agent. When it asks the user a question that holds work,
     or the user gives a decision, it writes that to the handoff's In Flight
     section in the same turn. Step 8 states the rule, and the compaction
     hook (R8) prints it again after every compaction.
  2. A check before the compaction. A managed Claude Code hook on
     `PreCompact`, with no matcher so it runs for both `manual` and `auto`,
     runs `wfctl hook pre-compact`. It does two things, and always exits 0:
     1. It reads the last assistant message from `transcript_path`. If the
        message ends in a question and the handoff's In Flight section
        doesn't hold the question's text, it appends one line quoting the
        question word for word, marked as captured by the hook.
     2. It prints one instruction for the compaction summary: keep the
        open questions, the decisions waiting on the user, and the
        authorization requirements word for word, and say they are recorded
        in the handoff.
     On any read or parse failure, it writes nothing to the handoff, still
     prints the instruction, and exits 0.
- Rationale: the maintainer chose persisted evidence over conversational
  memory, since nobody knows what a compaction keeps. The rule alone depends
  on the agent following it every turn, and the check catches the turn it
  didn't. The hooks reference documents what the hook can rely on:
  1. "Runs before Claude Code is about to run a compact operation", with the
     matchers `manual` (`/compact`) and `auto` (the auto-compact window and
     idle compaction).
  2. The input carries `transcript_path`, a `.jsonl` file in the reference's
     example.
  3. "When a PreCompact hook exits 0 and doesn't block, Claude Code uses its
     stdout as instructions for the compaction summary", up to 10,000
     characters.
- Alternatives considered:
  1. A second file for open questions. We didn't choose this because the
     handoff already holds them under In Flight, and the maintainer asked
     for a reason before splitting them. Two files would also have to agree.
  2. Blocking the compaction until the handoff is current. We didn't choose
     this because a blocked automatic compaction triggered by a context-limit
     error fails the current request, and an unattended run would stop on
     it.
- Limits:
  1. The reference says "The transcript file is written asynchronously and
     may lag the in-memory conversation", so the last message can be missing
     from the file. The check then writes nothing, and the rule and the
     summary instruction still hold.
  2. The transcript's line format isn't documented beyond the `.jsonl`
     extension. The reader parses it defensively and treats any format it
     doesn't recognize as a read failure.
  3. "Ends in a question" means the message's last paragraph ends with `?`.
     A question phrased without one isn't captured, and the rule is what
     covers it.
  A restart doesn't need the check, since `/end-session restart` writes In
  Flight before the pane is cleared.

## R7. The safety notices and doctor's claim notices

- Decision: No change.
- Rationale: `status --session` already leaves out the two safety notices
  (`cli.py`, the `if not session` branch), and `doctor --session` already
  leaves out other issues' claim notices. Both parts of #434's original
  complaint are done, and the comment moved from #423 is satisfied.
