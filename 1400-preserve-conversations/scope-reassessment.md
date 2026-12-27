# Scope reassessment for #1400

Status: approved by the maintainer on 2026-12-26, with the three changes for the user and the deferrals below. The other planning files now follow it.

## Recommendation

Ship a smaller first delivery that keeps copying, expiry, and the removal check apart. The current scope isn't justified by the goal, which is to have past conversations when we ask why work repeated or when scope changed.

Three facts led here:

1. Most of the rules protect a rare setup. Claude Code keeps conversations outside the worktree unless `CLAUDE_CONFIG_DIR` points inside it, so a normal removal can't destroy one.
2. Nothing is being lost quickly. Claude Code's own retention setting already decides how long the originals last. Holds and expiry can't matter until 90 days after copying starts.
3. The rules depend on each other. Of the 40 findings in rounds 2 and 3, 29 came at least partly from fixing earlier ones. One record for each session is read and changed by saving, expiry, holds, removals, and the state deletion check, so a fix for one changes the others.

## Three separate parts

| Part | What it does | What it reads |
| --- | --- | --- |
| Save | Adds permitted messages to a copy. It skips any message already older than the number of days, and it never deletes | The CLI's file, the permission, and the number of days |
| Expire | Deletes a copy when its last message is older than the number of days, unless the original has changed and still has to be saved | The copy itself |
| Removal check | Stops if a conversation is kept inside the worktree, and the user accepts the loss or moves it out | Where the CLI keeps its files, and the user's yes |

No session needs a record that all three share. Skipping old messages when saving replaces the expired flag, the cutoff for each session, and the rules for resumed and branched conversations. If the user raises the number of days, one date for the clone keeps expired messages from coming back.

## Requirements

**Needed in the first delivery:**

1. Permission for each clone, machine, and account, with nothing copied before it (FR-001 to FR-008, FR-011, FR-022).
2. Saving at a session start within 2 seconds, before a removal, and on request, with original wording and tool results (FR-009, FR-010, FR-012 to FR-017, FR-042 to FR-045).
3. Expiry from the last message (FR-018, FR-019, FR-023). This can't wait, because the permission promises an end date.
4. A removal that never destroys a conversation inside the worktree without a yes (FR-024 to FR-029 and FR-031, simplified).
5. Listing and reading (FR-032 to FR-035, FR-046), with fewer states, and one warning line for Bob Shell and unsupported CLIs (FR-036, FR-040, FR-041).

**Can wait without risking privacy or evidence:**

| Deferred | Why it's safe to wait | Until then |
| --- | --- | --- |
| Holds (FR-021) | No copy can expire until 90 days after copying starts | Raise the number of days, which keeps every conversation longer, not only the ones needed |
| The check before a state deletion (FR-030) | Copies and originals are both outside the state folder. The deletion loses only the log's session IDs, and #932's cleanup doesn't exist yet | #932 adds it when it needs it |
| Whether a session is still active (FR-037 to FR-039) | It only lets a removal continue when a conversation inside the worktree is fully copied | The removal stops and asks |
| One shared definition of a protected session (FR-047) | Only the parts above needed it | Each part has its own short rule |

**What changes for the user, compared with what the maintainer already approved:**

1. A conversation inside the worktree always stops a removal, even with a complete copy, and also one from after copying was turned off. This is stricter than `removal-keeps-last-evidence`.
2. A branched conversation keeps the messages it shares only if they were within the number of days when it was first saved. Older ones go when the original's copy expires.
3. Messages that wait unsaved for longer than the number of days are never copied.
4. #1400's criteria on holds and the state deletion check stay open for a later delivery.

## Does the shorter protection rule solve the problem?

Yes in the model, but only with five more rules beside it, and it's one case short. `model/cases.py` and `model/model3.py` gave these results:

| Case | Plan as reviewed | Shorter rule, current scope | Separate parts |
| --- | --- | --- | --- |
| `off` during a save | Copies later messages | Works | Works |
| A hold placed during a save | Lost | Works | No holds |
| Two saves at once | Works | Works | Works |
| Resumed just before the expiry | Deleted early | Works | Works |
| Resumed after the expiry, inside a worktree | Can be destroyed | Works | Works |
| Branched after an expired conversation was resumed | Expired messages come back | Works | Works |
| Branched after `off`, and never found by wfctl | Can be destroyed | Can be destroyed | Stops |
| Branched, with shared messages older than the number of days | Kept | Kept | Not kept |
| Inside the worktree, ended, and fully copied | Continues | Continues | Stops |
| Failures in 60,000 random orders | 421 | 0 | 0 |

The shorter rule and the separate parts also had no failure with three other random seeds. Without the lock on every command, both fail.

The five extra rules for the current scope are the lock on every command, a look at the original before a deletion, a look that still happens after `off`, the latest cutoff for a branch, and no hold or release on a session wfctl hasn't seen. The last three came up only while testing, which is a sign that this scope still has rules we haven't found. The separate parts need the lock, the look before a deletion, and the clone's one date.

The seventh row is the loss that was left before. The user had accepted losing the original, and the branch held the same messages. The separate parts stop there too, since they don't ask which session a file belongs to.

**What this doesn't show.** The model covers the rules, not wfctl's code, Claude Code's real behavior, a damaged file, or a stuck disk. We changed the model and the rules while testing, so "no failure" means only that these random orders found none.

## Alternatives

1. **Keep the current scope with the shorter rule.** We don't recommend this because it keeps the shared record, which caused most of the repeated findings.
2. **Build nothing, and rely on Claude Code's own retention setting.** It's the cheapest, and it covers most of the need today. It applies to every project on the machine, it can't show why a conversation is missing, and #1406 would have no copy to send. It's the fallback if round 4 finds another systemic problem.
