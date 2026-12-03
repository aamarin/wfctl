---
status: proposed
governs: evidence-and-derivation
---

# A light run and a full run each keep their own record

## Context

`wfctl verify --light` runs the repository's `verify_light` list, and `wfctl
verify` runs the full `verify` list (`light-verify-between-review-rounds.md`).
A light or full pass at HEAD completes the implement step, and the PR needs a
full pass at HEAD. So wfctl has to keep the last full pass even when a light run
comes after it.

The usual order on a branch makes this matter. The agent runs the full list once
every review group has reviewed HEAD. If it then runs the light list at the same
commit, for example after a review round that found nothing to fix, that light
run must not erase the full pass the PR gate needs.

`wfctl-runs-the-verification.md` constrains the shape: only wfctl writes a
verify record, and the agent never reports its own result.

## Verified

- `wfctl/_verify.py:32` names one file, `RECORD_NAME = "verify.json"`, and
  `write_record` at line 114 replaces that file on every run.
- `wfctl/_verify.py:36` lists the fields a record must carry, and
  `load_record` at line 94 treats a record missing any of them as no record.
- `wfctl/_evidence.py:901` and `wfctl/_evidence.py:1341` are the two places
  that read the record. The first one backs `wfctl status` and `wfctl
  check-body`, and the second backs the definition-of-done fact.
- `wfctl/_evidence.py:920` marks a record stale when its `command` differs from
  the declared `verify` list.
- `wfctl/evidence/_timings.py:291` collects every `verify` event from the event
  log, with no field to tell a light run from a full one.

## Assumed

- No reader outside wfctl opens `verify.json`. If one does, it keeps reading
  full passes only, which is the meaning it had before.
- A repository's light list stays fast enough that the agent runs it after each
  review fix. If it doesn't, the repository makes its light list smaller, and
  this record is unaffected.

## Direct baseline

wfctl keeps one file, `verify.json`, and adds a `kind` field set to `light` or
`full`. Each run replaces the file, as it does today. The implement step accepts
either kind at HEAD. The PR gate accepts only a record whose `kind` is `full`,
and a record with no `kind` reads as full. The stale check compares `command`
against the list named by `kind`.

## Decision

wfctl keeps two files in the branch's state dir. `verify.json` holds the last
full run, with the same fields and meaning it has today. `verify-light.json`
holds the last light run, with the same fields. `wfctl verify --light` writes
only the light file, and `wfctl verify` writes only the full one. The kind comes
from the list wfctl ran, so when a repository sets `verify_light` to an empty
list, `--light` runs the full list and writes the full file.

The implement step reads both and is done when either one passed at HEAD. A full
pass counts only from `verify.json`. The PR gate, which is the `full-verify`
substep under `review` and `check-body`, reads the light file only to say a
light pass is at HEAD, which an open PR accepts in place of a full one
(`open-pr-ends-local-full-verify`). Each file's stale check compares its `command`
against its own list, `verify` or `verify_light`. The `verify` event in the event
log gains a `kind` field, so `wfctl timings` can report the two kinds apart, and
an event with no `kind` reads as full.

## Diagram

![A light run writes its own record, so it can't replace the full pass the PR needs](../drawings/935-verify-kinds-in-separate-records.svg)

The decision has one more record and one more arrow, five arrows against four.
In exchange, the light run's write can no longer replace the full pass, which
the baseline's red arrow shows. The decision is built for a light run that comes
after a full one. In the baseline, that run overwrites the full pass, and the
only fix is to change how every run writes. In the decision, it changes nothing
the PR gate reads.

## Considered

- The direct baseline, one file with a `kind` field. We didn't choose this
  because a light run after a full one at the same commit replaces the full
  pass, and the agent then has to run the full list again before the PR. Each
  reader also has to check `kind` before it trusts the record, and a reader that
  forgets to check would accept a light pass as full.
- One file holding both results, keyed by kind, such as `{"full": {…},
  "light": {…}}`. This keeps both passes, as the decision does. We didn't choose
  it because it changes the shape every reader of `verify.json` reads today,
  while the decision leaves that file as it is.
- Keep every run in a list and read the latest of each kind. We didn't choose
  this because only the latest of each kind decides anything, and the event log
  already keeps the history for `wfctl timings`.

## Consequences

- `check-body` switches from the any-pass check that `implement` uses to a
  full-pass check, so a light pass alone no longer satisfies it.
- `wfctl status` reads two files instead of one to decide whether implement is
  done, and says which kind passed.
- A full pass at HEAD also completes the implement step, so the agent doesn't
  need a light run after a full one.
- A light record left from before a full run stays on disk. It can't mislead the
  PR gate, since a full pass at HEAD wins over any light record, and a light
  record at an older commit counts for nothing.

## Verification

- A test runs a full pass, then a light pass at the same HEAD, and checks that
  the PR gate still reports the full pass.
- A test writes only `verify-light.json` at HEAD and checks that the implement
  step is done and the PR gate reports no full pass.
- A test reads a `verify.json` written before this change, with no `kind`
  anywhere, and checks that wfctl treats it as a full pass.
- `wfctl timings` shows light and full runs on separate lines, and counts an
  event with no `kind` as full.

## Log

- 2026-12-02  proposed  — a light run must not erase the full pass the PR needs
  (#935)
