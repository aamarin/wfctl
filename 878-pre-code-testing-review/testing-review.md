# Testing review: Pre-code testing review

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | b17f493b1f5caf78d7d84481de6d9d208f72412f | test plan |
| spec.md | 17f147c57c40af72ca9a93f5d475c7aaa1b36e13 | requirements |
| design.md | 022e4cf201cd400d3c81b77c3c8c180d421ef504 | design |
| plan.md | e9090c2a67cffb1ea0282c2d0647a3c4542ef2cb | plan |
| research.md | 68ea3bbda76de87f6118816d62c59d135e2accd6 | research |
| data-model.md | ea1ae1f262a96760f80406b1b2381aa9d783ba9b | data model |
| quickstart.md | 70fd0c57d81284a68dd61d22f8f3a919d46d68b4 | quickstart |
| contracts/testing-review-report.md | 65ba013f7dcfc764e3236982a809e4b5c6033ff2 | contract |
| contracts/assessment-section.md | c22ea1587ba1df030600cfdcfb57c503f4ff3298 | contract |
| issue #878 | d57efa7102fcaaa5a3a99e3e3809cafc660d85f1 | issue |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| docs/architecture/test-plan-in-spec-folder.md | ed4ccfd53c16450939eeeac77878536606ef86cf | record |
| docs/architecture/implementation-evidence-in-test-plan.md | b74a415b6f957fdfd450f98b7aa252009ac2271e | record |
| docs/architecture/pre-code-testing-review.md | 9d28c220edeb3eadcc8ab1b49f53d6fc25ca0d85 | record |
| docs/architecture/design/878-assessment-names-planned-part.md | a24f6c2a68089745dcc697241f705cf9b6f5ee36 | record |

Every identity in the plan's `Inputs` table matches the file on disk.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 3a39ec840afd62801bad4ca365350e9c5385607b
- Context: fresh
- Rubric: the cross-references, then every part (requirement and risk coverage, invariants, expected outcomes and their sources, scenario selection and techniques, test levels, reuse of existing tests, failure families, completion criteria; exemption claims has nothing to check, since the plan claims none)

## Findings

### TR-001 · BLOCKER · fixed

- About: O12, O14 (FR-010, FR-014)
- Evidence: the earlier plan's C11 and C13 checked only that each host names
  `testing-review`, and spec.md FR-010 and FR-014 require a fresh context
  where the host allows one.
- Why it matters: a host that runs the skill inline in the session that wrote
  the plan would have passed every case.
- Response: fixed by test-plan.md § Cases C44, "`/plan-review` §6 and design
  passes step 4 both start the testing reviewer in a fresh context where the
  host can start one", which O12 and O14 now list. Their outcome text still
  doesn't name the fresh context, but C44 shows it.

### TR-002 · BLOCKER · fixed

- About: O18, C23 (FR-016, User Story 2 scenario 5)
- Evidence: the earlier plan's only case for O18, C23, checked that
  `exceptions/spec.md` is an input, not that the reviewer compares it with the
  plan.
- Why it matters: a skill that lists the reason and never compares it would
  have passed.
- Response: fixed by test-plan.md § Cases C45 (the skill's steps compare the
  plan with the reason and make a contradiction a finding) and C48 (a
  walkthrough in which the first review reports an obligation the reason
  doesn't cover), both listed by O18.

### TR-003 · MAJOR · fixed

- About: O5, C34 (User Story 1 scenario 1)
- Evidence: the earlier plan seeded no requirement with no obligation; C34
  removes only a case.
- Why it matters: the requirement-coverage part of the rubric was never run on
  a seeded gap.
- Response: fixed by test-plan.md § Cases C49, which removes O27 and C32 so
  FR-023 has no obligation. TR-016 covers what C49 still leaves out.

### TR-004 · MAJOR · fixed

- About: O8, C8, C16 (FR-012, User Story 3 scenario 3)
- Evidence: the earlier plan observed `/plan-review` choosing revise on a
  match and never choosing review on a mismatch.
- Why it matters: a wrapper that names the row but leaves it out of the mode
  decision would have passed.
- Response: fixed by test-plan.md § Cases C50, which runs §1 on a reviewed
  folder whose open BLOCKER cites `plan.md` and sees revise with every row
  matching and review "once an obligation is refined".

### TR-005 · MAJOR · open

- About: O14, O26, C18, C51 (FR-015, FR-022, User Story 2 scenario 4)
- Evidence: spec.md FR-022 says step 4 "MUST NOT go on to the failing test
  while the plan's `Assessment` reads `gaps` with an open BLOCKER and its
  `Reviewed` line still matches the planned part, so a restarted session meets
  the same stop", and User Story 2's Independent Test is "see a BLOCKER, one
  reassessment, and a stop". `878-assessment-names-planned-part.md` says "Step
  4 of the design passes reassesses on a mismatch on the no-spec route".
  test-plan.md § Cases C18 now expects "a stop naming the finding and who
  decides it, or the outcome escalated to a person and the BLOCKER `fixed`",
  so it passes without a stop. C51 re-enters step 4 only on the C37 and C18
  folders and expects it to go on "without a second refinement", which is
  right only when C18 took the escalation branch. § Failure families P2 still
  names C18 as the case that "stops on an open BLOCKER rather than going on".
  No case re-enters step 4 with an open BLOCKER, or after a refinement that
  changed the planned part. Only C13 and C31 check the stop, as text.
- Why it matters: the stop and the restart that meets it again are what
  FR-015 and FR-022 exist for, and P2 is this change's main risk on the no-spec
  route. A step 4 that goes on after the reassessment with a BLOCKER open, that
  goes on when a new session re-enters, or that goes on after a person's
  refinement instead of reassessing, passes every walkthrough the plan lists.
- Response: add a walkthrough on a scratch no-spec folder whose
  `testing-review.md` is a re-review with an open BLOCKER and whose
  `Assessment` reads `gaps` with a matching `Reviewed` line. Enter step 4 from
  a new session and see it stop, naming the finding and who decides it. Then
  refine the obligation and see step 4 reassess rather than go on. Point P2's
  row at that case rather than C18.

### TR-006 · MAJOR · fixed

- About: P1, C7
- Evidence: the earlier plan ran the planned part command only on
  `## Assessment`.
- Why it matters: a wrong second or third expression, or a cut at a near-miss
  heading, would have passed.
- Response: fixed by test-plan.md § Cases C47, which ends the planned part at
  each of the three headings, at no near miss ("trailing space, `###`, plural,
  CRLF, lower case"), and takes the whole file when none is present. P1's row
  names it.

### TR-007 · MAJOR · fixed

- About: P4
- Evidence: the earlier plan compared no copies of the planned part command.
- Why it matters: two hosts computing the identity from different copies would
  disagree about whether a plan is stale.
- Response: fixed by test-plan.md § Cases C46, "every copy of the planned part
  command under `wfctl/agents/` is the same command, and each grant is the
  same three expressions", which P4's row names. TR-017 covers its Shows cell.

### TR-008 · MAJOR · fixed

- About: O3, C14 (FR-003)
- Evidence: the earlier plan checked only the planned part after a review,
  never the sources.
- Why it matters: a reviewer that edited `spec.md` to match the plan would
  have passed.
- Response: fixed by test-plan.md § Cases C34, which sees "every other input
  hashing the same afterwards" and shows O3.

### TR-009 · MAJOR · fixed

- About: C42, C43
- Evidence: the earlier plan left `Fails before` blank on two new cases for
  added behavior.
- Why it matters: they could pass without ever having failed.
- Response: fixed: test-plan.md § Cases C42 and C43 now read `yes`, as do the
  new cases C44 to C47.

### TR-010 · MAJOR · open

- About: C14, C17 (SC-001, SC-004, User Story 4 scenario 2)
- Evidence: spec.md SC-001 says a seeded plan "gets exactly one open BLOCKER
  citing that obligation, in 1 of 1 walkthrough runs on each route". User
  Story 4 scenario 2 says the BLOCKER "quotes the policy's exclusion and names
  the maintainer", and SC-004 says an exemption-claim report "holds no finding
  about obligations, cases, or families". test-plan.md § Cases C34 now counts
  "exactly one BLOCKER" on the spec route. C14, the no-spec route's case,
  still looks for "a BLOCKER citing that obligation", and C17 for "a BLOCKER
  naming the maintainer".
- Why it matters: on the no-spec route a reviewer that reports the one seeded
  gap as several BLOCKERs passes C14, and on the claim path a reviewer that
  names the maintainer without quoting the rule, or that runs the rubric over a
  plan with no obligations, passes C17.
- Response: have C14 count exactly one open BLOCKER for the seeded gap, and
  have C17 check that the `wfctl/agents/` claim's finding quotes the policy's
  exclusion and is the report's only finding.

### TR-011 · MINOR · fixed

- About: O6, C16
- Evidence: the earlier plan never showed a new finding numbered after the
  highest earlier ID.
- Why it matters: a reused ID would have gone unseen.
- Response: fixed by test-plan.md § Cases C52, which O6 lists.

### TR-012 · MINOR · fixed

- About: O16
- Evidence: O16 named the plan walkthrough and no case tested it.
- Why it matters: the row claimed a case it didn't name.
- Response: fixed by test-plan.md § Cases C53,
  `tests/test_plan_walkthrough_skill.py`, which exists and O16 lists.

### TR-013 · MINOR · fixed

- About: C22
- Evidence: C22's reused test gave a reason O25 made false.
- Why it matters: the test's stated reason would be false once the change
  shipped.
- Response: fixed: the reused test's docstring now says the test plan reaches
  the review "through the `/plan-review` command and the testing reviewer it
  starts", which O25 keeps true. C22's row in test-plan.md § Cases still reads
  as an unchanged reuse.

### TR-014 · MINOR · fixed

- About: O13
- Evidence: O13's source didn't name the place three of its statuses come
  from.
- Why it matters: a reader checking the outcome against its source would find
  three statuses missing.
- Response: fixed: test-plan.md § Obligations O13's source now includes
  "plan.md Phase B item 6".

### TR-015 · MINOR · fixed

- About: P8
- Evidence: P8's reason covered the shell and not the second host.
- Why it matters: the host half was unstated.
- Response: fixed: test-plan.md § Failure families P8 now names C36 for a host
  that can't start a fresh context.

### TR-016 · MAJOR · open

- About: O5, C49 (User Story 1 scenario 1)
- Evidence: spec.md User Story 1 scenario 1 says a plan with no obligation for
  a stated requirement gets "an open BLOCKER finding that names the
  requirement, and `plan-review.md` carries it with the same priority".
  `references/pre-code-rubric.md` makes such a requirement a BLOCKER "when code
  could ship without showing it". test-plan.md § Cases C49 says the reviewer
  "reports that requirement as a gap", with no priority.
- Why it matters: on the spec route only a BLOCKER holds the plan, since the
  plan review's verdict reads only BLOCKER findings. A reviewer that grades an
  untraced requirement MAJOR passes C49, and the plan goes on to tasks with
  that requirement unshown.
- Response: change C49 to see an open BLOCKER naming FR-023.

### TR-017 · MAJOR · open

- About: C46, P4
- Evidence: test-plan.md § Cases C46's `Shows` cell is "P4", a failure family,
  and no row in § Obligations lists C46 in its `Cases`.
  `references/pre-code-rubric.md` says "Each case's `Shows` cell names only
  obligations that exist in `Obligations`" and "Any other dangling reference
  is a MAJOR".
- Why it matters: C46 guards the command and the grant that O7, O20, and O29
  describe, and a reader tracing those obligations to their cases never meets
  it. If C46 is dropped, no obligation loses a case, so nothing reports the
  loss.
- Response: set C46's `Shows` to O7 and O29, and add C46 to both rows'
  `Cases`.

### TR-018 · MINOR · open

- About: O3, O7, C34, C47
- Evidence: test-plan.md § Cases C34 shows O3, but O3's `Cases` reads "C4,
  C14". C47 shows O7, but O7's `Cases` reads "C7, C16".
- Why it matters: both references resolve, so nothing goes unshown, but a
  reader starting from O3 or O7 misses the case that checks the sources are
  unchanged and the one that runs the command on every heading.
- Response: add C34 to O3's `Cases` and C47 to O7's.

## Disagreements

- O33's outcome says the cross-reference check runs "before any other part"
  and "row by row". No source states that order. This review reads those words
  as how the rubric is written, not as an outcome, since the observable result
  (a planned obligation with no case reads as a BLOCKER at `light` and `full`
  depth) follows from SC-001 and FR-005. No finding.
- User Story 1 scenario 2's `adequate` branch is raised as PR-014 in the plan
  review. This review reads it as shown by C17 and C27, because the testing
  reviewer writes `Assessment` the same way on both routes and C17's README
  claim ends with no finding. No finding.
- quickstart.md step 2 says "the plan file is byte-identical afterwards",
  while the reviewer writes `Assessment` into it. C14 checks the planned part's
  identity instead, which matches the records. No finding about the test plan.
- C47 treats a CRLF heading as a near miss that doesn't end the planned part.
  That follows from the command `878-assessment-names-planned-part.md` gives,
  so it isn't an unstated outcome. It does mean a CRLF plan's identity covers
  its own `Assessment` and changes on every review. No source says whether
  that is wanted, and no source names CRLF plans, so this review raises no
  finding.
