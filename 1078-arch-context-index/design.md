# Session start prints an index of the records

Contexts: architecture-records, session-continuity

Mode: auto-approve. Each gate's answer below is written in place of a pause,
and the reviewer approves it at the PR.

## Problem Statement

When a session starts, the agent loads the decision of every record that binds
every change, and an index entry for every other record that applies. It reads
the full decisions for a context before the work in that context starts, and no
record that binds the branch is left out of either form.

## Recommended Direction

Add `--index` to `wfctl arch context`, and change step 2 of `start-session` to
run it. The option selects the same records, using the same function. It prints
the decision in full for each record that binds every change, and one entry with
the slug, the `governs` contexts, and the title for every other record. The
default output of `wfctl arch context` stays as it is, so the 20 skill and
command files that read decisions from it at the start of their step keep
working without edits.

We chose this over making the index the default, because a step that was missed
when switching to `--full` would read titles instead of decisions, with nothing
to show it. We chose it over an index of every record, because the 25 records
that bind every change apply to every edit, and an agent restarted partway
through `implement` runs no step that reloads them.

The level-2 record is
`docs/architecture/session-start-loads-record-index.md`.

## Level 1: what the agent sees

Every output keeps today's header, footer, and `Views` block. Only the record
entries change. Each state below shows the literal text, and says whether it's
true in that state.

### A branch with no `design.md` (156 of 227 measured runs)

```
# Architectural contract — 72 accepted decisions

Every record that binds every change prints in full:

a-rule-is-expressed-as-a-check
  A rule wfctl ships is expressed as a check, or it is a comment — and
  …

Every other record that applies prints as an index entry. Before work in a
context, run `wfctl arch context` and read the decision of each entry
naming that context:

agent-accepts-own-records (design-method, architecture-records)
  The agent accepts its own records under auto-approve
…

Every accepted record is printed, since design.md lists no contexts for this branch yet.
54 records not shown (39 proposed, 4 rejected, 11 superseded) — docs/architecture/
```

True. Every accepted record appears, 25 in full and 47 as entries. The last two
lines are today's footer, unchanged.

### A branch whose `design.md` lists contexts

```
# Architectural contract — 43 of 72 accepted decisions apply to this branch
Contexts: architecture-records, session-continuity

Every record that binds every change prints in full:
…
Every other record that applies prints as an index entry. …
…
29 accepted records govern only other contexts — `wfctl arch context --all` prints them
```

True. The 43 records are the ones the default form prints, and the count line
is today's.

### `--index --all`

Every accepted record, split the same way, with no narrowing. True, since
`--all` only changes the selection.

### A `Contexts` line naming something off the domain page

Every record prints, split the same way, followed by today's `⚠` line. True:
the branch's list can't be trusted, but each record's own `governs` field
still can.

### A repository whose domain page has no name list

Every record prints in full, exactly as without `--index`. True, since with no
name list wfctl can't tell that a `governs` field names a real context, so it
treats every record as binding every change. This is also what a repo that
never adopted contexts sees today.

### No accepted records, or none in one of the two forms

No accepted records prints today's `no accepted decisions` text. When one form
is empty, its lead line doesn't print, so a branch with no record that binds
every change starts with the index entries. True in both cases, since a lead
line over nothing would describe records that aren't there.

### Level-3 consequences of level 1

1. The test for "binds every change" has to be the same one `select` uses to
   keep a record, or a record could print as an entry on one branch and be left
   out on another. So the predicate moves out of `select` into one function
   that both call.
2. The title has to come from the record's `# ` heading, which `Record` doesn't
   carry yet. It's read from `record.body`, the same text `decision_text`
   reads.
3. A record with no title prints its slug alone, followed by its contexts, and
   stays listed.

## Boundaries and Ownership

wfctl decides which records print in full, from the `governs` field and the
domain page. The agent shouldn't decide this, since it would be choosing which
rules it reads in full before it knows what its work changes.

Each step's skill decides when the full decisions are read. The step knows its
work is starting, and wfctl doesn't.

Which records apply to the branch doesn't change. That stays with
`branch-contexts-select-records.md`.

## Level 3: structure

| Checked | Assumed |
|---|---|
| `select` in `wfctl/arch/_contexts.py` keeps a record when its `governs` field is empty, names a listed context, or names something off the page. | The two-line entry is enough for an agent to tell whether a record applies. The validation below tests it. |
| `/start-session` is the only skill that loads records when a session starts, and `wfctl/session/_restart.py` sends `/start-session` after each restart. | |
| 20 skill and command files under `wfctl/agents/` run `wfctl arch context` for the decisions, including `code-review` and `testing-review`, which belong to #1167. | |
| Measured on `main` on 2026-12-13: today 28,510 characters with no `design.md`, 15,650 with two contexts listed. With `--index`, 13,744 and 10,212. | |
| The session report's `Records` line names `wfctl arch context`, and #434 changes that report, so this change leaves it alone. | |

The change makes no structural choice worth a record. The new predicate sits
beside `select` in the `arch` package, and the rendering sits beside the
existing rendering in `arch_context_cmd`.

## Software design decisions

No level-3 record. The change reuses `select`'s predicate and the existing
command, so no credible alternative structure was weighed. Each context carries
a `brainstorm.software-design` claim instead.

## Key Assumptions to Validate

- [ ] An agent given the index finds the records a task needs. Test it by
      giving fresh agents the same historical tasks with each output, and
      comparing the records they name.
- [ ] The index entries cost what the prototype measured. Test it by running
      both forms on this branch before and after.

## MVP Scope

1. `wfctl arch context --index`, with `--all` combinable.
2. `start-session` step 2 runs `--index` and explains the two forms.
3. `docs/reference.md` describes the option.
4. A release note.

## Not Doing (and Why)

- Changing the default output — about 20 files depend on it, and a missed one
  fails silently.
- `wfctl arch context <slug>` — nothing reads one decision today.
- Giving the 25 records with no `governs` field one — each is an amendment the
  user accepts, so it's a follow-up and not part of this change.
- Editing the session report's `Records` line or end-session — #434 and #354
  own those.
- Editing `code-review` or `testing-review` — #1167 owns them, and they keep
  using the default form.

## Open Questions

None that block the plan. Whether titles are enough is tested before the PR,
as the first assumption above says.
