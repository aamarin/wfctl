# Research: An amended record needs a new accept

## R1. Where the comparison lives

- Decision: a pure function `amendment_problems(base: str, head: str) ->
  tuple[str, ...]` in `wfctl/arch/_records.py`, re-exported from `wfctl.arch`.
- Rationale: `arch` owns the record format. `redraw_only` is the precedent: a
  pure function of record text in `arch` that `_record_gate.touched` calls with
  text it read from git. Keeping git out of the function makes every case a
  two-string unit test.
- Alternatives considered: the comparison inside `_record_gate.py`. It would
  duplicate the frontmatter and `## Log` parsing `arch` already has, and two
  parsers of one format drift.

## R2. Which commit is the base

- Decision: `git merge-base <trunk> <head>`, and each record read there with
  `git show <base>:<path>`. A record missing at the base is found with
  `git ls-tree --name-only <base> -- <path>`, whose empty output means "added on
  the branch" and whose failure refuses.
- Rationale: `touched` already lists records with `trunk...head`, which diffs
  against the same merge base, so both reads agree about which version is the
  trunk's. Reading `git show` alone can't tell a missing file from a git error,
  and FR-010 needs the difference.
- Alternatives considered: reading the trunk tip (`<trunk>:<path>`). A record
  the trunk changed after the branch point would then read as the branch's
  change, which `touched` was written to avoid.

## R3. What counts as the agreed text

- Decision: the "agreed text" is the whole file with two parts left out: the
  `status` line inside the frontmatter, and the entries of the `## Log`
  section. An entry is a dated line (matching `- YYYY-MM-DD  <word>`) plus the
  indented lines directly under it, since 31 accepted records carry
  hand-written entries wrapped that way. Each line has trailing
  whitespace and a trailing `\r` removed, and trailing blank lines at the end
  are dropped. The code names it `agreed_text`, not `decision_text`, since
  `arch.decision_text` already names the lead paragraph that `wfctl arch
  context` prints.
- Rationale: FR-001, FR-003, FR-008, and FR-016. The frontmatter's other fields
  (`governs`, `diagram`, `supersedes`) are part of what the user agreed to. A
  line under `## Log` that is neither dated nor indented under a dated line
  stays in the agreed text, so prose added there is an edit (T13). A wrapped
  `implemented` or `retired` entry isn't, so the refusal doesn't send the agent
  to an amendment nobody needed. The prefix check in R4 still reads every raw
  line, wrapped lines included, so a changed continuation line of a trunk entry
  is a rewritten `Log`. The `Log` section bounds come from `_section_bounds`, which
  already skips fenced examples of the heading.
- Alternatives considered: comparing only `## Decision`. It misses an edit to
  Consequences, which is most of the existing amendments.

## R4. How the `Log` is compared

- Decision: the prefix check reads every non-blank stripped line of the
  `## Log` section, raw, so a deleted or edited line inside a comment still
  counts as a rewritten `Log` (T6). The words of the lines the branch adds are
  read through `_log_entries`, which skips HTML comments and fenced blocks, the
  way `needs_reaccept` and `accepted_on` read them (#959). So a commented
  `accepted` line doesn't clear an amendment (T11).
  The first line after the base's lines can't be an indented continuation
  line. If it is, the branch added a line to the trunk's last entry, which
  changes that entry, so it's `log-rewritten` too. This matches what the same
  line under an earlier entry gives, and keeps a line added under the user's
  `accepted` entry from passing.
- Rationale: FR-004, FR-006, and FR-016. An `amended` line the trunk already
  had is in the prefix, so it never counts (clarification 1).
- Alternatives considered: counting lines. A branch that deletes one line and
  adds another keeps the count (family P3). Reading the words from raw lines
  lets a commented `accepted` line clear the check while the accept ignores it.

## R5. How the problems reach the guard and the pre-open step

- Decision: a new check function `_record_gate.unlogged_edits`, recorded by the
  pre-open step as `record-unlogged-edit`, returns the `fix` problems for
  `unlogged`, `log-rewritten`, and `edited-superseded`. The existing
  `unaccepted` function also returns a `person` problem for `awaiting`, as
  `<slug> (amended, not accepted since)`, unless the record is unaccepted for
  its status, in which case it keeps only its status line. `refusal` prints the
  new fix blocks after the contradictions and before the unaccepted list, and
  the list's last line changes (FR-007).
- Rationale: a `fix` problem and a `person` problem are acted on by different
  people, and the pre-open step groups by check name. An awaiting amendment is
  the same situation as a proposed record, waiting on a person, so it belongs in
  the list `check-body` already reads. A pre-open result written before the new
  name ships reads as missing it, and the step asks for a new run, which is the
  behavior `_pre_open.py` documents for a new check.
- Cost: both checks call one helper, `_record_changes(session, trunk, head)`,
  which runs `touched`, one `git merge-base`, and per record one `git ls-tree`
  and, when present, one `git show` at the base and one at the head. `touched`
  itself runs one `git diff --name-only` plus one `git diff` and one `git show`
  per record. The guard calls three checks, so a refusal runs `touched` once
  more than today (1 + 2n calls), `merge-base` twice, and 3 reads per record in
  each of two checks (6n). For n = 3 records, that's about 27 extra git calls,
  each under the guard's existing per-call timeout.
- Alternatives considered: reporting the fix problems under
  `record-contradiction`. That name means the branch contradicts its own "no
  boundary moved" answer, and `check-body` and readers of `pre-open.json` would
  misread it. Caching across checks: it changes the `Check` signature every
  pre-open check shares, for a saving of a few git calls.

## R6. One rule for "amended since the last accept"

- Decision: one function, `_amended_since_accept(words)`, true when the list
  has an `amended` word with no `accepted` word after the last one.
  `needs_reaccept` calls it on all of the record's `Log` words, and
  `amendment_problems` calls it on the words the branch added. `wfctl arch
  accept` therefore takes a record whose `Log` reads `amended` then
  `implemented` (FR-015, L7).
- Rationale: PR-001. The guard and the accept computed the same fact two ways
  and disagreed, so the guard could list a record the accept refused (family
  P4). A scan of `docs/architecture/` on 2026-12-06 found no accepted record
  whose `amended` line is followed by a line other than `accepted`, so no
  record on the trunk changes state. The agent still can't accept a trunk
  record, since `agent-accept` refuses it.
- Alternatives considered: telling the agent to keep `amended` last. That's a
  rule in prose the agent can break, with the user stuck at a refusal no
  command clears. Narrowing `awaiting` to "the last line is `amended`". Then
  `amended` followed by `implemented` with no accept would merge (T5).

## R7. The threat model stays on the supersede path

- Decision: an amendment doesn't change a record's `## Threat model` section,
  and that includes adding codes to its lists. `architecture-decisions`,
  `threat-model.md` item 2, and the codes line in `threat-model.md`'s "Codes
  and markers" say so, with the reason that the threat model is the bar the
  security reviewers judge against. `reviewing-security` step 2 stays as it
  is.
- Rationale: PR-003. The security reviewers already report any change to an
  accepted threat model as a finding and treat a successor record as the way to
  move the bar. Allowing an amendment there would need a second rule in that
  skill for a bar the user hasn't accepted yet.
- Alternatives considered: allowing an amendment to add an Accepts limit. The
  reviewers would report it as a finding every round until the user accepted
  it, which spends the round cap. Allowing an amendment to add codes only,
  since codes change no item's meaning. That needs a carve-out in
  `reviewing-security` step 2 telling codes apart from the item text, and an
  accepted record with no codes has no drawing markers to check, so the
  reviewers would be judging new markers against a bar that never named them.

## R8. Testing policies and level-3 records stay on the supersede path

- Decision: `testing-strategy` §6 keeps "a change to an accepted policy is a new
  record that supersedes it", with the reason that a testing policy is the bar
  every change's tests are judged against, in place of "an accepted record
  isn't edited". `software-design-decisions` keeps a level-3 record unamended,
  with the reason that no check holds a PR until the user accepts a change to
  one.
- Rationale: PR-004 and PR-015. `records-hold-testing-policy.md` (accepted)
  says a policy change is a new record, but its stated reason is the rule this
  branch retires, so citing it as the reason would be circular. The bar reason
  matches R7's for the threat model. `_record_gate.touched` reads only records
  directly under the arch root, so an amendment to a level-3 record would merge
  with no accept.
- The three accepted records that give "an accepted record isn't edited" as a
  reason (`records-hold-testing-policy.md`, `branch-contexts-select-records.md`,
  `accept-supersedes-predecessor.md`) stay unedited on this branch, since each
  amendment would need its own accept. The new record's Consequences names them
  and the one claim that no longer holds.
- Alternatives considered: extending amendment to both. It contradicts an
  accepted record for policies, and it needs a second check for level-3
  records, which the spec doesn't ask for.

## R9. Where the new refusals are explained

- Decision: `opening-a-change` § "When the guard refuses" gains an entry for
  the unlogged-edit refusals and an amended case in the unaccepted entry.
- Rationale: PR-002. The agent meets the refusals at that step, and its entry
  for the unaccepted list sends it to `agent-accept`, which refuses every
  amended trunk record.
