# Recording and reporting a finding

This page says what you record about each finding you don't fix, and how you
report the findings to the maintainer. Step 8 of the core sends you here.

A consequential finding is one you defer, reject, leave unverified, or
escalate, or one that has no disposition yet. A fixed finding, `applied` or
`accepted`, keeps the short row it has today.

## What every consequential finding records

Every consequential finding records five things. `wfctl review findings`
refuses a consequential row missing the first three fields.

1. What the finding affects. Name the requirement, invariant, or accepted
   decision in `requirement`, quoted from the file you read, and say what
   happens if the finding stays.
2. Whether it blocks the work. `material` is `yes`, `no`, or `unknown`.
3. Who decides. `decides` is `agent` or `maintainer`. If it's the maintainer,
   `decision` names the decision, one of `waive-obligation`, `accept-risk`,
   `add-requirement`, `fix-outside-scope`, or `rule-on-expected-result`, and
   `decision_scope` says what a yes covers.
4. The verification the rules require for it. Say which checks you ran and
   which ones you left alone.
5. The smallest correction that is enough, or the reason no correction is
   needed.

Every answer that claims something names the file, command, or test behind
it. If you can't name one, the answer is `unknown`, not a guess.

The `investigation` field keeps that evidence beside the finding, as an object
with up to four keys, each a list of text:

1. `read`: the files and sections you opened.
2. `ran`: the commands and tests you ran.
3. `left`: the checks you left alone, each with the reason.
4. `correction`: the smallest correction, or why none is needed.

Fill in `investigation` whenever you defer, reject, or escalate a finding on
the strength of something you read or ran. Leave it out when the row says
everything a reader needs.

For example, a rejected finding records this:

```json
{"slot": "c2", "n": 1, "disposition": "rejected",
 "evidence": {"kind": "code", "ref": "wfctl/evidence/_scope.py:212"},
 "material": "no", "requirement": "AC3: a decided save names the issue text",
 "decides": "agent",
 "investigation": {"read": ["spec.md AC3", "wfctl/evidence/_scope.py:212"],
                   "ran": ["uv run pytest -q tests/test_scope.py"]}}
```

A security finding in a repository that doesn't file them records only four
judgment fields: `material`, `decides`, `origin`, and `decision`. wfctl refuses
its `requirement`, `decision_scope`, and `investigation`, and drops its
`origin_commit`, because those fields can describe the weakness. Keep those
details with the held finding instead.

In a plan or testing review round, which the spec store publishes, wfctl also
refuses that finding's `origin`, `decision`, and `decides`. The row still gives
its disposition and evidence, and `material` is its only judgment field. `decides: maintainer` beside an open disposition would leave
accepting the risk as nearly the only decision it can be. Leave all three out
of the row, and give them to the user in the conversation, where they decide.
A code review group's record is kept in the private folder, so there you give
all three as usual.

## What some findings record

Each question below applies only when its condition holds. Answer the ones the
finding needs, and leave the rest out. Each question is something to find out,
not a field to fill.

| Question | When it applies | Gap it answers |
| --- | --- | --- |
| What realistic situation triggers it, and does that happen in a supported setup? | You reject or defer it as unreachable or theoretical | A finding was deferred without opening the README it breaks (#1183, C26) |
| How likely is it, how severe, how recoverable, and what does a fix cost, each as a value or `unknown`? | You defer it, reject it, or ask the maintainer to accept the risk | A minor finding was dismissed without weighing it (#1183, C75) |
| Where did it come from: this change, an earlier correction, or the base? Record it in `origin` as `change`, `correction`, `base`, or `unknown`, and give the correcting commit in `origin_commit` when it's `correction` | The finding sits on code this branch already corrected, or `wfctl corrections` counts its rule | Repeated corrections on one rule, which `reassessment.md` covers |
| Which safeguard should have found it, and which assumption was wrong? | It came from an earlier correction, or an existing check should have caught it | The same repeated corrections |
| Which work does it hold, and which work can go on? | It stays open while other work continues | Caller skills were judged unaffected and then edited anyway (#1183, C76) |

## What the maintainer reads

The report stays short. The maintainer reads it to decide, so the decisions
come before the detail:

1. The findings that need the maintainer come first. Each one says what the
   problem is, what it causes, what you recommend, what a yes covers, and the
   question. Material risk, uncertainty, cost, and trade-offs stay in this
   part, never only in the detail.
2. A table summarizes the settled findings, with what each one affected, what
   was done, and who decided.
3. One line says which checks ran and which were left alone.
4. The investigation stays out of the report until the maintainer asks for a
   finding's detail.

To word a decision, follow `## Explain the decision` in
`.agents/skills/start-session/references/asking-the-user.md` (or
`../../start-session/references/asking-the-user.md` relative to this file, if
`.agents/skills` isn't present).

## What the report draws on

The report carries four facts, in this order. wfctl records most of them, and
you supply the rest. Whenever you write a fact no record holds, label it as
your own, so the maintainer can tell what wfctl read from what you judged.

1. The decisions waiting on the maintainer. These are every undecided finding
   in the latest round records under `findings/`, MINOR included, each with its
   recorded materiality, and every `decides: maintainer` row. A security
   finding in a plan or testing round holds no `decides`, so list each one
   that's still open from what you told the user about it, and label who
   decides as your own. You write each
   one's problem, consequence, recommendation, and question. The records don't
   show whether the maintainer has answered a `decides: maintainer` row, so you
   mark that from an `answered:` line in the test plan or an answer under the
   plan's "Open for the maintainer" item, and label it as your own.
2. The settled findings, each with its disposition from the finding records.
   Materiality, the requirement it affects, and who decided come from the
   record when the row gave them. A fixed finding often gives only its
   materiality, and a code review fix often gives none of the three. When one
   is missing, write it and label it as your own.
3. The checks, from the `checks` key of `wfctl status --json`. Name the checks
   you ran in this change and the ones you left alone, with the reason the
   list gives for each.
4. What can go on now, in four labeled parts:
   1. The next pipeline step, from `next_command`.
   2. The recorded holds: a `wfctl report-block`, an unanswered `wfctl ask`
      question, or an `attention` state.
   3. What must hold before the PR: unreviewed review groups, records not yet
      accepted, `pre-open` items, a missing full verify, and the undecided
      findings of the latest testing review round, read from
      `findings/testing-review/`. Name each of those findings with its severity
      and recorded materiality.
   4. Your own dependency judgment, such as another PR that has to merge
      first, labeled as your own.

The next pipeline step names one step and doesn't show that other work is
blocked. Keep your dependency judgment as its own part, even when wfctl's
holds look complete. In C76's run 1, the agent named its own hold before the
first task, then dropped it once wfctl gave it a list of PR holds to repeat.

Until wfctl prints this report itself (#1351), you write it from these
sources.
