# Testing review: Correct the four rules in the evidence procedure

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 04f876cc1f69069d2688f8928bb284686870d8f7 | test plan |
| agreed-scope.md | 796f99717b18e5384caf0dc13045436653941178 | issue #1371's agreed scope |
| preparation.md | 752185db94a6aa93947a97b31375ca9a976942b1 | preparation for the correction |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | 6c3915f7a9900f9c264d65a09af34c97ff092f63 | no-spec reason |
| docs/architecture/scans/1304-evaluation.md | 57ff38f75dc020b7a9164d4d61f67ca681531193 | the draft procedure the obligations cite, before this change edits it |

Each identity in the plan's `Inputs` table matches the file on disk.

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O20 and AC1 - AC11; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

The cross-references have no gap. No case was run, and the only evidence read was synthetic.

## Findings

### TR-001 · MAJOR · open

- About: O20, C13, P2
- Evidence: test-plan.md § Cases C13 covers "a misspelled, empty, or wrongly
  typed label", and never a label that was left out. preparation.md § 2 says
  "Blank means the default: the developer owns the part, access and storage
  are granted". The agreed scope says "Missing or contradictory evidence stays
  unknown", and step 1 of the procedure says that no permission is granted by
  default.
- Why it matters: if the script uses the examples' defaults for a label the
  caller leaves out, a missing permission reads as granted, and every planned
  test still passes. The plan's `Policy` section says #1438 will call this
  script.
- Response: extend O20 and C13 to a label the caller leaves out, for the
  permissions, the human coauthor, and the developer's answer. Assert that the
  choice doesn't count because of it. The examples' defaults belong in the
  tests, not in the script.

### TR-002 · MAJOR · open

- About: O1, C1, AC1
- Evidence: test-plan.md § Obligations O1 says the content is deleted "with
  its copy, excerpts, and notes". C1 checks each example's listed results, and
  preparation.md § 2 lists one content label for 1a, `deleted_now`.
  preparation.md § 4 corrects known limit 13 because "Deleting 'every excerpt
  and note' from a private part needs each item to name its part".
- Why it matters: one label for the whole part passes when an excerpt, a note,
  or the temporary copy is left behind. It also passes when an item from the
  developer's own part of the same source is deleted. Limit 13's correction
  has no test.
- Response: add a case with a private part and a permitted part in one source,
  each with a copy, an excerpt, and a note. Add an item that rests on both
  parts. Assert the result for each item.

### TR-003 · MAJOR · open

- About: O2, AC2
- Evidence: test-plan.md § Obligations O2 is shown by 2a and 2b, where no
  agent is involved. AC2 says "Code with another human author counts only for
  the part the developer says they wrote". preparation.md § 6, points 1 and 2,
  names two combinations "The examples don't decide": a human coauthor beside
  a sign of an agent with no answer, and a human coauthor where the developer
  says an agent wrote the record. Example 8 has the first one only after the
  transcript is withdrawn.
- Why it matters: both records would be AI-assisted under the draft's step 3,
  so the choice would count for judgment with no named part. None of the five
  statements in C4 covers judgment on a record with a human coauthor, and C9
  passes if the table and the script share the mistake.
- Response: add both combinations to a case, before any loss, and assert that
  the record is Unknown and the choice counts for neither claim.

### TR-004 · MAJOR · open

- About: O4, O6, C4
- Evidence: test-plan.md § Obligations O4 covers "A sign whose source is
  withdrawn", and O6 covers "every sequence of up to two losses" without
  naming the kinds of loss. Step 8 says "The rule is the same whether a
  permission was withdrawn, a transcript expired, a source was deleted or
  became unreadable, the scope got narrower, or the storage time ran out".
  preparation.md § 6, point 3, says problem 4 is described only for a
  withdrawal.
- Why it matters: a choice could keep counting on a sign from an expired
  transcript with no stored excerpt. Statement 2 covers only a withdrawn
  permission, and statement 3 covers only a choice that starts counting, so
  C4 wouldn't fail.
- Response: name the kinds of loss the sweep uses, and add 4a with an expired
  transcript and no excerpt to a case.

### TR-005 · MAJOR · open

- About: O4, O19, AC7
- Evidence: test-plan.md § Cases has no case for a settled conflict whose
  source is lost. Step 8 says the rule for lost support applies "to an answer
  that settled a conflict or lifted a limit. The developer has to answer again
  from what's left". In preparation.md § 2, `conflict_settled` is only ever
  `no`, and F3-8, the corrected marker, involves no loss.
- Why it matters: the change edits how step 8 treats a sign. If the settling
  answer survives after its only source is withdrawn, the choice keeps
  counting. Statement 3 passes because the choice counted before the loss.
  Statement 2 can pass too, since the first answer would have counted if the
  transcript had never been read. F6-2 covers an answer with a lost source, but
  not one that settled a conflict.
- Response: add a case where the developer settles the conflict after seeing
  the transcript, and the transcript is then withdrawn. Assert that the
  conflict is open again. Use an answer from memory as the control, as O19
  does.

### TR-006 · MAJOR · open

- About: O5, O18, C1, C12
- Evidence: test-plan.md § Obligations O18 says that words found beside
  never-permitted content "don't count until the developer says they give
  nothing away about it". Example 6 expects judgment Yes, and its inputs in
  preparation.md § 2 are "code in a part with access never_granted, message
  readable", with no such answer.
- Why it matters: with those inputs, O18 gives No where O5 needs Yes. The
  easiest way to pass both is to treat a missing answer as clearance, which is
  the result O18 rules out. C12's "opposite label as a control" doesn't say
  whether the answer is missing or negative.
- Response: give example 6 the developer's answer as an explicit input in C1.
  In C12, check a missing answer and a negative answer separately, and assert
  that neither counts.

### TR-007 · MAJOR · open

- About: O1, O10, C7
- Evidence: test-plan.md § Cases C7 says only "finding 6's six problems".
  preparation.md § 3 requires "Not read" for F6-1, F6-4, and F6-6. F6-4 is a
  client's private code in the developer's repository with the client's
  answers missing, which has the same owner and access labels as example 1a.
  Example 1a requires `deleted_now`.
- Why it matters: nothing in the plan separates a part known before the read
  from one found during it. C7 could pass by checking only that these cases
  don't count, and the rule that the part is never read would go unshown.
- Response: say which input separates the two situations, and have C7 assert
  "not read" for F6-1, F6-4, and F6-6.

### TR-008 · MAJOR · open

- About: O11, C10, AC8
- Evidence: test-plan.md § Cases C10 reads "a fresh-context subagent gets the
  corrected procedure and the examples with no expected results". AC8 also
  asks the checker to work from "the corrected procedure alone", record every
  difference, and add "at least three examples of their own that combine two
  or more of the rules". The completion criterion for C10 names only the
  differences.
- Why it matters: the scan that holds the procedure also holds finding 3's
  results table, and the spec folder, the script, and its tests hold the
  other expected results. A checker who can open them doesn't show that the
  text gives the results. C10 could also be recorded as done with no added
  examples.
- Response: have C10 give the checker only the procedure's section and the
  inputs, and list the files it shouldn't open. It should save its results
  before the comparison. Say which examples it covers, including C12's, and
  add the three new examples to C10 and its completion criterion.

### TR-009 · MAJOR · open

- About: O13, C8, AC10
- Evidence: test-plan.md § Obligations O13 says "The script reads no file,
  process, or network, and the scan lists every input". C8, its only case,
  checks the script. C11 reads only the list of limits 13 to 22. AC10 is
  "Verified by the list of inputs".
- Why it matters: every planned case can pass with no list of inputs in the
  scan, and that list is the evidence AC10 names.
- Response: add a walkthrough that reads the scan's list of inputs against
  what the change used, and name it under O13.

### TR-010 · MAJOR · open

- About: Obligations
- Evidence: test-plan.md § Obligations has no row for the change in
  preparation.md § 5. There, step 7's confirmed preference goes from "confirms
  twice" to "one explicit, dated confirmation", and finding 3's sixth step
  gets a note.
- Why it matters: this change is outside the four rules and limits 13 to 22,
  so C11 doesn't read it. The procedure could keep a rule that #1305 dropped,
  with every case passing.
- Response: add an obligation for it, shown by a walkthrough such as C11.

### TR-011 · MINOR · open

- About: C12, C13, Completion criteria
- Evidence: test-plan.md § Completion criteria says C12 and C13 "fail on the
  draft rules". The draft already gives O16's result, since step 7 requires
  code for a coding claim and F3-12 has the same outcome. It also gives O17's,
  in step 8's "Storage never granted" row. C13 checks label validation, which
  isn't one of the rules.
- Why it matters: C12 can be recorded as failing first while two of its four
  examples passed from the start.
- Response: split C12 by obligation, leave `Fails before` blank for O16 and
  O17, and say what C13 fails against.

### TR-012 · MINOR · open

- About: O6
- Evidence: test-plan.md § Obligations O6 says each statement holds "for every
  combination". The agreed scope adds "apart from the exceptions #1304 lists as
  known limits 10 and 11". test-plan.md § Assumptions doesn't say that
  deleting a limit isn't modeled.
- Why it matters: a reader would take the sweep as covering a deleted limit,
  which is one of the exceptions.
- Response: name the two exceptions in O6 or under `Assumptions`.

### TR-013 · MINOR · open

- About: O20
- Evidence: test-plan.md § Obligations O20 cites "not covered here is Unknown"
  and expects the label to be refused. The cited rule gives Unknown for
  evidence, not an error for a mistyped label.
- Why it matters: a reader who checks the source finds a different result.
- Response: cite family P10, whose test shape asks for a clear message on a
  malformed value. Say whether an ID for a part that nobody listed is refused
  too.

### TR-014 · MINOR · open

- About: P1, C8
- Evidence: test-plan.md § Failure families gives P1 only C9. C8 also checks
  source text, for imports and four function names.
- Why it matters: a check that finds nothing looks the same as one that can't
  find anything, such as a file read through a method or an alias.
- Response: add C8 to P1's row, check imports against a list of allowed
  modules, and give the check one sample it has to reject.

### TR-015 · MINOR · open

- About: O8, C3
- Evidence: test-plan.md § Cases C3 turns off "each corrected rule" and expects
  an example to change, without listing the rules. preparation.md § 4 also
  corrects limits 13 and 17, and only C12 covers limit 17.
- Why it matters: a correction with no setting of its own would be left out of
  C3 with no failure.
- Response: list the rules C3 turns off, and count C12's examples among the
  ones that can change.

## Disagreements

1. preparation.md § 6 calls its five points recommendations. This review reads
   points 1 to 3 as already decided by AC2 and step 8, so TR-003 and TR-004 ask
   for cases and not for a decision.
2. O18 and O19 write down rules the draft doesn't spell out. This review reads
   O18 as following from "Unknown counts toward nothing until the developer
   answers". It reads O19 as the decision on limit 17 in preparation.md § 4,
   which the agreed scope leaves to this issue. The maintainer still sees both
   under E1.
3. `exceptions/spec.md` says its answer changes "If the check becomes something
   users run", and the plan says #1438 will call the script. Nothing in this
   change makes it a user command, so this isn't a finding. The reason needs
   another look if #1438 ships the script.
