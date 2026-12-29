# Testing review: History analysis skill

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 4e5e7fdae4368622e5372747caa0eab089f39177 | test plan |
| agreed-scope.md | d7c64ffcb46770bd5ab5761e7d898d8b3444c074 | agreed scope of issue #1438 |
| design.md | a74e74dc411a76d8d1e56a1dbe404c6d6a929943 | design |
| spec.md | ccf25313feb7a18adc641d8d2697370b595b8ba9 | requirements |
| plan.md | 5b1feec2ed27ac2154119b39086584eed16c4950 | implementation plan |
| research.md | fd2fff000e023e6815988e67c062c84cb54d6400 | research |
| data-model.md | 3df2bc63ea256203fd6f49ec3f6d06c5e917e62d | data model |
| quickstart.md | 8773bdd422656267cd43afa67e0c4642733e0cde | usage |
| contracts/commands.md | cc8ac9b85668e07dd00128cb26860e366c5131c3 | contract |
| contracts/validation.md | 6a1a4739130fda97527b9130c13414a84e801909 | contract |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/history-use-follows-permission.md | 32da5d39aafff90e22fcbaf770a90a6a1261c5f2 | architecture record |
| docs/architecture/developer-approves-saved-guidance.md | 457eb4e3c5efa0fcf88bd9c55efe57083cfa6e03 | architecture record |
| docs/architecture/design/1438-history-analysis-own-folder.md | 77ac0aac24efcf4993d139f7be3bff4739e8a4a5 | level-3 design record |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f | evaluation |
| docs/architecture/scans/1304-evaluation.md at ba5eee4a | a76c58843ea925b91a225cc83a666c6283fc6bc2 | #1371's procedure, which the plan cites |
| docs/architecture/scans/1371-evidence-rules/evidence_rules.py at ba5eee4a | 831ae4730b78aae5087f68865ae7a4c952103fe9 | #1371's script, which C35 runs |
| tests/test_evidence_rules.py at ba5eee4a | c47ad33428951b900c2b2959800e29a8167783ce | #1371's examples, which C35 runs |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: first
- Context: fresh
- Rubric: every part. Exemption claims had nothing to check, since the plan claims none. Reuse had nothing to check, since no case is marked `reused`

## Findings

### TR-001 · BLOCKER · open

- About: O39, C43, developer-approves-saved-guidance.md threat T5
- Evidence: test-plan.md § Obligations O39 says "only what was shown before `save`
  is written". Its only case, test-plan.md § Cases C43, reads "each of the four
  answers gives its result, for a rule and for a description".
  developer-approves-saved-guidance.md lists T5 under Must keep catching: "A rule or
  a description that changes after the developer sees it and before it's saved". No
  other case covers it, and no obligation cites T5.
- Why it matters: code that reads `candidates.json` again at `save` passes every
  case, and writes wording the developer never saw.
- Response: add a case that changes `candidates.json` between the display and
  `save`, and checks that the files hold only what was shown. Cite T5 in O39.

### TR-002 · BLOCKER · open

- About: O4, O16, C3, C14, SC-002
- Evidence: test-plan.md § Obligations O4 says "A project is sent only with every
  permission and answer, and `send`", but test-plan.md § Cases C3 covers only an
  unlisted project and "each missing permission or answer". O16 is the one
  obligation that cites SC-002, and C16 and C17 both start after `save`. spec.md
  SC-002 says "nothing reaches the prepared material before the developer types
  `send`". C12 covers no terminal and C14 covers `finish`. C60 tries other answers,
  but only for `discard`.
- Why it matters: code that treats any answer except `finish` as `send` passes every
  case. Content sent to a model can't be taken back.
- Response: add a case at the `send` prompt where an empty line and another word
  send nothing, and `run/prepared/` is empty until `send`. Do the same for `save`.
  Cite SC-002 in O4.

### TR-003 · BLOCKER · open

- About: O44, C46, FR-045 to FR-047
- Evidence: test-plan.md § Obligations O44 says "The four results are counted apart,
  by run and by type". Its only case, test-plan.md § Cases C46, reads "a run of
  questions scores no discoveries". spec.md FR-046 defines a correct candidate, and
  FR-047 says any other candidate "MUST count as a wrong interpretation". spec.md
  User Story 6 scenario 3 asks for the right pattern with an invented reason to
  count as one.
- Why it matters: a scorer that never reports a wrong interpretation or a miss
  passes, and SC-005 and SC-006 are then judged with it after the paid runs.
- Response: add cases on hand-written results for a correct candidate, a wrong
  interpretation, a miss, a candidate that matches no key item, and the order in
  contracts/validation.md § The scoring.

### TR-004 · BLOCKER · open

- About: Policy, Completion criteria
- Evidence: testing-policy.md § Rules says "If a change edits this repository's
  `wfctl.json`, the author also runs" `uv run wfctl check config`. plan.md § Source
  Code says `wfctl.json` changes. test-plan.md § Policy and § Completion criteria
  don't name the command, and `wfctl verify` doesn't include it.
- Why it matters: every completion criterion can be met with this policy rule
  skipped.
- Response: add `uv run wfctl check config` to the completion criteria.

### TR-005 · BLOCKER · open

- About: O15, C15, AC3
- Evidence: test-plan.md § Cases C15 tests the cutoff only with UTC times,
  "2022-12-31T23:59:59Z is read and 2023-01-01T00:00:00Z isn't". Git stores each
  date with its own offset. spec.md FR-060 says "dated January 1, 2023 or later",
  and neither it, the records, nor #1371's step 6 says which time zone decides.
- Why it matters: a commit at 23:30 on December 31, 2022 at UTC-5 is from 2023 in
  UTC. Code that compares either way passes C15, and one of them gives the wrong
  result.
- Response: escalate which time zone decides, and then add a case with an offset on
  each side of the boundary.
- Decides: maintainer

### TR-006 · MAJOR · open

- About: O59, C67, FR-070, AC6
- Evidence: test-plan.md § Obligations O59 says "A rule is saved only if the
  developer says it still holds and where it came from". test-plan.md § Cases C67
  covers "`no`, `not sure`, and no answer on whether a rule still holds", and
  nothing on where the rule came from. spec.md FR-070 says "If it no longer holds,
  or they aren't sure about either answer, it MUST stay in the report".
- Why it matters: code that ignores `came_from` passes. The part of AC6 nothing
  shows is the second question.
- Response: extend C67 with `came_from` set to `not sure` and left out.

### TR-007 · MAJOR · open

- About: O32, C36, FR-027, AC4
- Evidence: test-plan.md § Obligations O32 says "the report shows the changes for
  and against". Its only case, test-plan.md § Cases C36, reads "a backport and a
  copy in another project count once". AC4 asks to "show supporting and contrary
  examples".
- Why it matters: a report that drops the contrary changes passes. The part of AC4
  nothing shows is the contrary evidence.
- Response: add a case where a candidate has a contrary change, and check that the
  report lists both sides with the fields FR-027 names.

### TR-008 · MAJOR · open

- About: O35, C39, FR-030, AC5
- Evidence: test-plan.md § Obligations O35 says "Each statement has one label". Its
  only case, test-plan.md § Cases C39, covers a confirmed rule whose reason stays a
  hypothesis. AC5 asks to "Show the difference between an observed pattern, a
  hypothesis about reasoning and a confirmed preference".
- Why it matters: a report with no label on an observed pattern passes. The part of
  AC5 nothing shows is the three labels side by side.
- Response: add a case with one statement of each kind, and check that each has its
  label and only that one.

### TR-009 · MAJOR · open

- About: O37, C41, FR-033
- Evidence: test-plan.md § Obligations O37 says "at most ten questions, with the
  rest deferred". Its only case, test-plan.md § Cases C41, reads "a sparse history
  writes no SKILL.md".
- Why it matters: a report with 30 open questions passes.
- Response: add a case with ten questions and one with eleven, and check that each
  question names its date, choice, and alternative.

### TR-010 · MAJOR · open

- About: O3, O15, C2, FR-004, FR-023, FR-060
- Evidence: spec.md FR-004 says "The report MUST list every project that was
  missing, denied, or left out, as a gap with the reason". test-plan.md § Cases C2
  covers a missing project and missing parts, and C3 and C68 don't say that the
  refused or left-out project is in the report. FR-060 says "The report MUST say how
  many changes and projects were left out, and why", and no obligation in
  test-plan.md § Obligations states that. Only C14 checks counts, after `finish`.
- Why it matters: a finished report can leave out a denied project or every excluded
  change, and the developer can't tell that evidence is missing.
- Response: extend C2 with a denied project and a project left out for AI help, and
  add the left-out counts to O15 with a case after `save`.

### TR-011 · MAJOR · open

- About: O4, C3, FR-005, AC2
- Evidence: test-plan.md § Obligations O4 needs "every permission", and test-plan.md
  § Cases C3 says "each missing permission or answer refuses the whole project".
  spec.md FR-005 names four permissions, publication included, and says "This
  version MUST publish nothing". FR-006 requires only "access, model analysis for
  the named model, and storage".
- Why it matters: a test written from C3 would refuse a project with `publication`
  left blank, which FR-006 doesn't ask for. Nothing tests that the scripts publish
  nothing, so AC2's separate publication permission isn't shown.
- Response: name the three required permissions in O4 and C3, let a blank
  `publication` through, and add a case that nothing is published or sent over the
  network by the scripts.

### TR-012 · MAJOR · open

- About: O17, C18, C62, AC2
- Evidence: test-plan.md § Obligations O17 covers "an ended permission, a deletion
  request, or lost evidence". test-plan.md § Cases C18 says only "a stop note", and
  C62 covers "not sure" and another person's work. AC2 asks to test "withdrawn
  permissions", and spec.md FR-021 says "Any stop note MUST have the effect of
  FR-015".
- Why it matters: code that acts only on a stop note about private content passes.
  C25 covers an ended permission only after a run has finished.
- Response: run C18 once for each kind of stop note, with an ended permission and a
  deletion request named.

### TR-013 · MAJOR · open

- About: AC2, C2, C35
- Evidence: AC2 asks to test "missing code". spec.md § Edge Cases says a discussion
  whose code isn't in the project is "listed as a gap, and never supports a claim
  about how they write code". No row in test-plan.md § Obligations states that. C2
  covers missing exports, and C35 reaches the counting half only through #1371's
  examples.
- Why it matters: nothing shows that the report lists the discussion as a gap, or
  that our own data gets the right label.
- Response: add an obligation and a case for a review whose code is absent.

### TR-014 · MAJOR · open

- About: O11, C11, FR-012
- Evidence: spec.md FR-012 says the run stays in "one private folder that only the
  developer can read", that "The report MUST name the folder", and that the guide
  tells the developer to leave it out of backups. test-plan.md § Obligations O11 and
  § Cases C11 cover only where the folder is.
- Why it matters: a folder that every account on the machine can read passes, while
  it holds copies of private projects.
- Response: add the folder's permissions, the location in the report, and the backup
  line in the guide to O11, with a case for each.

### TR-015 · MAJOR · open

- About: O6, C6, FR-007, FR-059
- Evidence: test-plan.md § Obligations O6 includes "the size", and test-plan.md §
  Cases C6 doesn't. spec.md FR-007 also asks for "each license header from someone
  else", and says "Issues MUST be read only for that list of accounts". O14 puts the
  count by project before `send`, but C14 checks the counts only in the report after
  `finish`.
- Why it matters: the list the developer approves can lack the size, license
  headers, or counts. Issue text can also reach the prepared material, and no case
  would notice.
- Response: add the size, license headers, and counts by project to C6, and add a
  case where planted issue text reaches neither the list nor the prepared material.

### TR-016 · MAJOR · open

- About: P4, O6, C6, C10
- Evidence: spec.md User Story 2's independent test says to "compare the prepared
  material with the list". test-plan.md § Failure families gives P4 only C35, "since
  only one module applies the rules". plan.md has `_check.py` build the list and
  `_prepare.py` write the material, so two components work out what gets sent.
- Why it matters: the developer's approval rests on the list. If the material holds
  a file or a change the list didn't show, every case still passes.
- Response: add a case that compares the prepared material with the approved list
  item by item, and name it in P4.

### TR-017 · MAJOR · open

- About: O4, O57, O3, FR-006
- Evidence: spec.md FR-006 says "A project's forks and copies MUST be left out with
  it". In test-plan.md § Cases, only C68 mentions a fork, for AI help. C2, C3, and
  C4 leave out or refuse a project with no fork listed.
- Why it matters: a project refused for client material can still be sent through
  its listed copy.
- Response: add a listed fork to C2, C3, and C4.

### TR-018 · MAJOR · open

- About: O57, C5, FR-076
- Evidence: spec.md FR-076 says "If one is, or may be, another person's, `analyze`
  MUST delete the run before anything is sent". test-plan.md § Cases C5 covers
  accounts that are another person's. C4's "isn't sure" is about the `others_wrote`
  answer, before the copy.
- Why it matters: code that keeps going after "not sure" at the account question
  passes, and another person's work could reach the model.
- Response: add "not sure" and a blank answer at the account question to C5.

### TR-019 · MAJOR · open

- About: O58, C68, FR-068, AC3
- Evidence: spec.md FR-068 limits the rule to help "from before the cutoff", and
  says "A sign with no clear date MUST count as before the cutoff". test-plan.md §
  Cases C68 has a sign in a change "dated 2023 with work from 2022", but no sign
  without a date, and no sign that belongs only to work from 2023 or later.
- Why it matters: code that ignores undated signs passes. So does code that drops
  every project where AI was used after the cutoff, which would refuse projects the
  developer can use.
- Response: add an undated sign that leaves out the project, and a sign on work only
  from 2023 or later that doesn't.

### TR-020 · MAJOR · open

- About: O30, C34, FR-024, AC3
- Evidence: spec.md FR-024 says "If they claim only part of a commit, it MUST ask
  who or what wrote the rest", and § Edge Cases says "Only the pieces the developer
  names as their own can count". No row in test-plan.md § Obligations states either
  one, and test-plan.md § Cases C34 doesn't have a partial claim.
- Why it matters: code that credits the whole commit after a partial claim passes.
- Response: add a case where the developer claims one function of a commit, and a
  choice shown only in the rest doesn't count.

### TR-021 · MAJOR · open

- About: O31, C35, FR-026
- Evidence: spec.md FR-026 says the analysis skill "MUST NOT carry its own version
  of them". The level-3 record 1438-history-analysis-own-folder.md § Verification
  asks for a test "by swapping in a script that refuses everything and checking that
  no candidate survives". test-plan.md § Cases C35 checks only that each example
  "gives its expected result".
- Why it matters: a second copy of the rules gives the same results until #1371's
  script changes, so C35 can't see it.
- Response: add the swap test the record describes.

### TR-022 · MAJOR · open

- About: O63, C71, FR-069
- Evidence: test-plan.md § Obligations O63 covers "the cutoff, the condition on
  other contributors, and the AI question". Its only case, test-plan.md § Cases C71,
  moves only the cutoff.
- Why it matters: another module can apply the other two limits, and C71 still
  passes.
- Response: turn off each of the three limits in `_rules.py` in the test, and check
  that nothing else still applies it.

### TR-023 · MAJOR · open

- About: O34, C38, C66, FR-074, AC4
- Evidence: test-plan.md § Obligations O34 is at the `unit` level and says the
  report "says what a name distinguishes, how responsibilities are divided".
  test-plan.md § Cases C66 checks that text in a report. plan.md says "The agent
  only reads and proposes", so a unit test can check only text it supplied itself.
- Why it matters: C66 shows that a report can hold an explanation, not that an agent
  following the skill produces one. That part of AC4 has no case that could fail for
  it.
- Response: keep C66 for the format, and have a walkthrough such as C51 check that
  the agent's report explains a name, a division of work, and a passed-over simpler
  version.

### TR-024 · MAJOR · open

- About: O42, C52, FR-042, AC7
- Evidence: test-plan.md § Obligations O42 says "The project’s checks pass, and no
  shared file changes". test-plan.md § Cases C52 doesn't mention either one. spec.md
  FR-042 says the personalized skill "MUST tell an agent that project rules and
  checks come first", and no case reads `SKILL.md` for that line.
- Why it matters: C52 can be recorded as passing with the project's checks never
  run. AC7's "without affecting other users or overriding project checks" isn't
  shown.
- Response: have C52 run the project's checks and compare the shared files before
  and after, and add a test for the opening line in `SKILL.md`.

### TR-025 · MAJOR · open

- About: E1, C51, C53, C54
- Evidence: test-plan.md § Escalations E1 says "The ten agent runs behind C51 to
  C54". spec.md § Validation Strategy lists the ten: "two on the earlier histories,
  one to write the new case, two on its first developer, one on its second, one to
  grade, and three on using the personalized skill". C51's run of the example isn't
  among them, and no case covers the two on the earlier histories. FR-063 needs
  C54's check in "a run on the made-up example".
- Why it matters: the maintainer would approve a count that leaves out the run that
  shows a second developer can follow the guide (AC1). The two earlier-history runs
  would cost tokens with no expected result.
- Response: list each run beside its case, correct the total in E1, and add a case
  for the earlier histories or drop those runs.

### TR-026 · MAJOR · open

- About: history-use-follows-permission.md threat L1, O62, C70
- Evidence: history-use-follows-permission.md § Must let through lists L1, "A
  private project that only the developer wrote in". In test-plan.md § Obligations,
  only the withdrawn O5 cites L1, with an older meaning. C70 lets private projects
  through only in a mixed list with `public_ran_short`.
- Why it matters: code that refuses a list with only private projects passes C70,
  and blocks work the record lets through.
- Response: add a case where a list with one private project that meets every
  condition reaches `send`.

### TR-027 · MAJOR · open

- About: developer-approves-saved-guidance.md threat S2, O41, C45
- Evidence: developer-approves-saved-guidance.md lists S2 under Must keep catching:
  "Text in the history that claims a preference is confirmed". test-plan.md §
  Obligations O41 cites only S1 and T8, and test-plan.md § Cases C45 covers a
  made-up quote and an approval from the agent. C7's text clears a project, which is
  a different claim.
- Why it matters: the missing answer in C58 shows this only in passing, and the
  plan's own source calls for every listed form to be covered.
- Response: add a commit message that claims a confirmed preference to C45, and cite
  S2 in O41.

### TR-028 · MAJOR · open

- About: O60, C69, developer-approves-saved-guidance.md
- Evidence: developer-approves-saved-guidance.md says a description "has to name at
  least one rule that's saved in the same run, and it can't name one that isn't".
  test-plan.md § Cases C69 covers a description that "explains only a rejected rule"
  and one that explains a saved rule, but not one that names both.
- Why it matters: code that checks for any saved rule passes, and `SKILL.md` can
  point to a rule that isn't there.
- Response: add a description that names a saved rule and a rejected one.

### TR-029 · MAJOR · open

- About: O29, C33, FR-039
- Evidence: spec.md FR-039 says that if the agent proposes a rejected rule from
  other choices, "`analyze` MUST show the earlier rejection". test-plan.md §
  Obligations O29 and § Cases C33 cover only the same choices.
- Why it matters: the developer can be asked to approve an idea they already
  rejected, with nothing telling them so.
- Response: add the second half of FR-039 to O29, with a case.

### TR-030 · MAJOR · open

- About: O28, C32, FR-040
- Evidence: spec.md FR-040 says `analyze` refuses "while a finished report or
  `SKILL.md` is in the private folder". test-plan.md § Cases C32 refuses "while a
  finished report is there".
- Why it matters: if the developer moved the report away, code that looks only for
  the report starts a run and can overwrite the edited `SKILL.md`.
- Response: add a case with only `SKILL.md` there.

### TR-031 · MAJOR · open

- About: O51, C55, P3, FR-063
- Evidence: spec.md FR-063 says "If no session is there when the agent ends, it MUST
  delete the run". test-plan.md § Cases C55 tests only "an empty `run/agent/`".
  quickstart.md points both the agent's settings and its temporary files at that
  folder, so it can hold files with no session in it.
- Why it matters: code that checks only whether the folder is empty passes. The
  sessions could then be somewhere the scripts can't delete, and the run would still
  finish.
- Response: add a case where `run/agent/` holds a settings file and no session, and
  name it in P3.

### TR-032 · MAJOR · open

- About: P5, O41, C45
- Evidence: plan.md says `_finish.py` "checks every quote against the prepared
  change". data-model.md puts `changes/` in the same `prepared/` folder the agent
  works in. test-plan.md § Failure families gives P5 only C45 and C69, and neither
  one changes the evidence itself.
- Why it matters: if the agent edits a prepared change, by mistake or otherwise, an
  invented quote matches it. The check then trusts a file that the agent it checks
  can write.
- Response: add a case that edits a prepared change before the quote check and
  expects the quote to be refused, or say in P5 why the record puts this out of
  scope.

### TR-033 · MAJOR · open

- About: P1, O26, C30
- Evidence: test-plan.md § Failure families names C30 for P1, but test-plan.md §
  Cases C30 has only the exact form: "eight words in a row from a source, a name
  from the account list, or a name in `never_write`".
- Why it matters: a copied line that's wrapped differently, or a listed name in
  lower case, can get past a check that passes C30. Nothing tests seven words, which
  must not match.
- Response: add wrapped text, a change of case, and a seven-word near miss to C30.

### TR-034 · MAJOR · open

- About: P6, O19, C22
- Evidence: plan.md says `analyze` "saves both process IDs and start times, so the
  next start after a crash ends the right agent". test-plan.md § Cases C22 has only
  the original agent still running, and test-plan.md § Failure families gives P6
  only C32.
- Why it matters: code that ignores the start time passes, and can end an unrelated
  program that now has the same process ID.
- Response: add a case where the saved process ID belongs to another process, which
  must keep running while the run is deleted.

### TR-035 · MAJOR · open

- About: P10, C3, C44
- Evidence: test-plan.md § Failure families says P10 covers "wrong types and empty
  values in `sources.toml` and `candidates.json`". data-model.md also has
  `state.json`, `decisions.json`, and `discarded.json`, and spec.md FR-002 reads
  exports the developer made. FR-057 says the next start "MUST delete the run before
  it reads anything else".
- Why it matters: a crash can leave `state.json` cut short. If the next start fails
  on it, the evidence stays on the machine at every later start too.
- Response: add a cut-off `state.json` to C22, and malformed `decisions.json`,
  `discarded.json`, and export files to P10's cases.

### TR-036 · MAJOR · open

- About: P8, O18, O19
- Evidence: test-plan.md § Failure families marks P8 `no` because "the scripts name
  no agent". plan.md gives the target platform as "Linux and macOS terminals", and
  test-plan.md § Assumptions says "macOS and Windows weren't tried". The reason
  covers a second agent and not a second operating system. The CI jobs in
  .github/workflows/ci.yml run on `ubuntu-latest`.
- Why it matters: signals, terminals, file locks, and process start times are where
  the two systems can differ, and they're what the deletion relies on. Every case
  can pass with cleanup broken on macOS.
- Response: give P8 a row for macOS that runs C18 and C20 to C24 there, or have
  plan.md drop macOS as a target.

### TR-037 · MAJOR · open

- About: P2, O38, C42
- Evidence: research.md § 8 says that without `difftastic`, "the report says the
  check didn't run". test-plan.md § Failure families gives P2 five cases, and none
  skips that check.
- Why it matters: for a language other than Python, a skipped layout check reads the
  same as one that found nothing, so a formatting change can look like a choice.
- Response: add a case with `difftastic` missing, and check that the report says so.

### TR-038 · MAJOR · open

- About: O2, C1, FR-002
- Evidence: spec.md FR-002 says the skill "MUST read Gerrit reviews only in the
  made-up example". test-plan.md § Obligations O2 and § Cases C1 show only that
  Gerrit input is read.
- Why it matters: code that accepts a Gerrit export on a real source list passes,
  although #1371's rules don't cover it.
- Response: add a case where a Gerrit export outside `--example` is refused.

### TR-039 · MINOR · open

- About: O57, O15, O60, SC-008, SC-009
- Evidence: test-plan.md § Obligations cites SC-001 to SC-007 and leaves out SC-008
  and SC-009 from spec.md. O57 and O15 show the outcome of SC-008, and O60 shows
  SC-009, so only the reference is missing.
- Why it matters: someone checking the success criteria against the plan would read
  two of them as uncovered.
- Response: add SC-008 to O57 and O15, and SC-009 to O60.

### TR-040 · MINOR · open

- About: C47
- Evidence: test-plan.md § Cases marks C47 `yes` under `Fails before`. Its first
  half, "the wheel leaves the folder out", already holds, since
  1438-history-analysis-own-folder.md § Verified says "A test build during the
  design confirmed that a new top-level folder stays out of the wheel".
- Why it matters: the test can fail first only because the folder is missing, and
  the plan contract doesn't accept that as evidence.
- Response: split C47, and leave `Fails before` blank for the wheel half.

## Disagreements

1. E3 still reads as open under `Escalations`, although the maintainer answered it under
   `Open clarifications`. The plan contract says to leave an answered entry as it is, so
   this isn't a gap.
2. The plan leaves the limits of #1305's evaluation untested, except for C64. The spec and
   both records say the scripts don't enforce them, so this isn't a gap either.
