# Research: doctor and accept report a testing policy that isn't shaped like one

## R-001: Where the check runs

Decision: one function, `policy_shape_problems(record)`, in `wfctl/arch/_records.py`.
`validate` and `accept_blockers` both call it.

Rationale: the drawing rules and the threat-code rules already work this way.
`validate` reports a proposed record's problems as doctor warnings, and
`accept_blockers` refuses the same problems at accept. `accept_problems` reads
`accept_blockers`, so `acceptable` (the promotable listing) and the design gate in
`_evidence.py` pick the check up with no edit. As a result, a branch that adds a
malformed proposed policy is held at brainstorm, with the first problem as the
reason, the same as a record with a broken drawing.

Alternatives considered: putting the problems in `kind_refusals`, which prints
each as its own `✗` line with a `Fix:` line. We didn't choose it because that
function is about diagram kinds, and `accept_problems` would still reach the
listing and the gate through either path.

## R-002: How sections are found

Decision: `_section_bounds(lines, "## <name>")`, which skips fenced blocks and
matches case-insensitively.

Rationale: it's how `## Log` and `## Boundary` are already found, so a record's
sections read the same to every check. #959 changes the walk under it for HTML
comments, and this check takes that change with no edit.

## R-003: How frontmatter keys are read

Decision: `_frontmatter(record.body)`, the same line scan that sets `status`.

Rationale: a key the scan doesn't read can't change how wfctl treats the record,
so the check reports exactly the keys wfctl sees. An indented line or a `#`
comment is not a key to it, and so isn't reported.

## R-004: The skill's own check in the test suite

`tests/test_testing_strategy_skill.py` already holds wfctl's committed policies
and the template skeletons to the shape, through its own helpers
`_assert_policy_keys` and `_assert_scope_sections`. Those helpers read `governs`
by key presence, which is why the design does the same. Case C10 runs
`policy_shape_problems` over the same skeletons and records, so the two copies
can't disagree on any record the suite reads.
