# Data Model: Review rounds per delivery

## Delivery record

`deliveries.json`, in the issue's state folder beside `rounds/`:

```json
{
  "deliveries": [
    {"number": 1, "opened_at": "2026-12-01T10:00:00Z", "started": {}, "added": []},
    {
      "number": 2,
      "opened_at": "2026-12-15T10:00:00Z",
      "started": {"security": 8, "code": 8},
      "authorization": 1,
      "branch": "1079-new-name",
      "earlier": {"983-old-name": {"security": 4}},
      "added": [{"authorization": 2, "rounds": 2, "at": "2026-12-15T12:00:00Z"}]
    }
  ]
}
```

| Field | Rule |
|---|---|
| `number` | Counts up from 1 with no gap. The last one is open |
| `started` | Each group's round count when the delivery opened. A group that's missing counts as 0 |
| `authorization` | The number of the authorization that opened it. Delivery 1 has none |
| `branch` | The branch the delivery was opened from. Delivery 1 has none |
| `earlier` | The runs each group had under each of that branch's earlier names. If the field is missing, it reads as none |
| `added[].authorization` | Counts up across the issue, shared with openings |
| `added[].rounds` | A whole number of 1 or more |

Anything that breaks a rule makes the record unreadable, and the review is refused.

## Round

`rounds/<group>/<nnn>/round.json`:

```json
{"delivery": 2, "branch": "1079-verification-guided-design"}
```

A folder without the file belongs to delivery 1. If the file is empty, isn't valid JSON, or
has a wrong type, wfctl reads it as a round that names a delivery and no branch. This means
a lost delivery record is still refused, and the cap message doesn't count the round as one
that ran on this branch.

## Run

`reviews/<group>/runs/<nnn>/delivery.json`, beside `run.json`:

```json
{"issue": "1079", "delivery": 2}
```

`review start` writes it before `run.json`, and `review check` reads it to write the
note. With no file, `review check` writes no delivery line. If the file is empty, isn't valid JSON,
or has a wrong type, `review check` completes the run, writes only today's line, and warns
that the note names no delivery. `run.json` doesn't change.

## Sign-off

`sign-off.json` gains `"authorization": 2`, the issue's latest authorization when the
maintainer signed off, read with the round counts before the prompt. If the field is
missing, it reads as 0. It also gains `"earlier"`, with the same shape as in the delivery
record, read at the same moment. If that field is missing or malformed, it reads as none, so
every earlier run counts. A sign-off of only the first group has its own file, which
doesn't change, so the added rounds stay.

If the delivery record is missing or unreadable, the sign-off still covers the commits. It
leaves the field out, writes no `sign-off follows` line, and warns that it couldn't end any
added rounds. Locally and on GitHub, those rounds then still apply once the record is
restored.

## A group's standing

| Value | How it's worked out |
|---|---|
| `count` | The larger of the issue's tally and this branch's run count, as today |
| `start` | The larger of the open delivery's `started` and the sign-off's `rounds` |
| `earlier` | The runs under each earlier name whose issue differs, minus the largest number recorded for that name and group, and never below 0. The recorded numbers are the sign-off's, and those of every delivery this branch opened |
| `used` | `count` minus `start`, plus `earlier` |
| `limit` | The cap, plus each addition to the open delivery numbered above the sign-off's `authorization` |

Earlier names come from the branch's reflog, from its `Branch: renamed` and `Branch:
copied` entries. A name is skipped when it's the branch's current one, or when its state
folder is the current branch's own. `earlier` applies on every branch, including one that
names no issue and one with `WFCTL_STATE_DIR` set, where a shared folder leaves it at 0.

A delivery counts as opened by this branch when its `branch` is the current name, or a name
this branch was renamed from. Every such delivery counts, not only the open one, so the rounds
stay ended when another branch opens the next delivery. A name it was copied from doesn't
count, so opening a delivery from one copy changes nothing for the other.

A name with no local branch, such as a detached HEAD, has no earlier names. If the branch
exists and git can't read its reflog, `review start`, both authorize commands, and the agent's
sign-off refuse, and status shows the error. A person's sign-off still covers the commits. It
leaves `earlier` out and warns that the earlier rounds still count.

A cap of 0 gives a limit of 0.

A sign-off count above `count` still counts every round since the delivery started, as
`_in_window` does today.

The agent's blocker check doesn't use `start`. Its window begins at the sign-off's
`rounds` alone, as it does today, and it doesn't include `earlier`. Instead, the agent's
sign-off refuses while any earlier name, for this issue or another, has more runs than the
person's latest sign-off for every group recorded. A delivery's numbers don't count here, since
opening one accepts nothing.

## When a review is refused

| State | Result |
|---|---|
| No record, and no tally folder names a delivery | Delivery 1, with every existing round |
| No record, and a tally folder names a delivery | Refused, naming `deliveries.json` |
| A record that can't be read or breaks a rule | Refused, naming `deliveries.json` |
| The issue's tally is below `started` for a group | Refused, naming that group's tally folder |

To recover, the maintainer restores `deliveries.json` from the `review-authorize` events in
the event logs of the issue's branches. Each event holds the delivery, the rounds added, and
each group's count at the time. An issue with no such event has only delivery 1, which
started at 0. If a tally folder was lost, the maintainer restores that folder. The refusal
prints the step that applies.

`wfctl status` shows the same refusal as an error on the review row. A branch that
names no issue reads none of these files. With `WFCTL_STATE_DIR` set, wfctl checks the
variable first and reads and writes none of them, wherever the round folder is.

## Event

`review-authorize`, in the branch's event log:

| Field | Value |
|---|---|
| `authorization` | Its number |
| `delivery` | The delivery it opened or added to |
| `added` | The rounds added, or 0 for an opening |
| `counts` | Each group's count at the time |
| `earlier` | The runs under earlier names, for an opening |
| `reason` | The maintainer's text |
| `approved` | `prompt` for Claude Code's prompt, or `terminal`. Only a person can approve either one, and wfctl doesn't know their name |
| `branch` | The branch it ran on |
