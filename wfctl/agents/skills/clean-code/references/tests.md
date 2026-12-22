# Tests

Use this reference when deciding what a test proves, which behaviour is worth
one, and why a suite is hard to change.

Tests are production assets. Keep them readable, deterministic, and easy to
change alongside legitimate behaviour.

## One behavioural concept

A test tells one coherent story. It may need several assertions to prove that
story — the useful rule is one *concept*, not one `assert`.

Split a test where a failure could represent unrelated behaviour, or where the
setup and the assertions describe independent scenarios. Those are the two
symptoms; the count of assertions is not one.

Use names, fixtures, builders and small helpers to create a domain-specific
testing vocabulary. Keep that vocabulary simpler than the production behaviour
it explains — a test helper that needs its own tests has stopped helping.

## Desirable properties

Prefer tests that are:

- fast enough to run at the intended feedback point;
- independent in state and ordering;
- repeatable across ordinary environments;
- self-checking, needing no manual interpretation;
- written close enough to the behaviour change to guide and protect it.

These are trade-offs across test levels, not properties to force into every
test. A necessary integration or concurrency test may be slower; isolate it and
make its role clear rather than pretending it is a unit test.

## Choosing the level

Write each test at the lowest level that can show the behaviour with enough
confidence. A unit test runs fast and points at the cause when it fails, so it
is the default. Move up to an integration, system, or end-to-end test when the
behaviour depends on something a lower level would have to fake: a subprocess,
a file system, a database, a network call, a configuration the program reads,
or two components agreeing on a format. *Software Engineering at Google*
(ch. 14) gives fidelity as the reason larger tests exist, and adds that unit
tests alone can't verify that compatibility.

Test a behaviour, not a method. One test per behaviour a caller relies on,
through the interface that caller uses, survives a refactor that a test per
method breaks (*Software Engineering at Google*, ch. 12).

## Assertions

Take each expected value from what the requirement, the issue, or the decision
says, never from what the code returns when you run it. A test whose expected
value was copied from the output confirms whatever the code does, bugs
included. When nothing states the expected value, ask the person who owns the
requirement instead of choosing one. Before you ask, read
`.agents/skills/start-session/references/asking-the-user.md` (or `../../start-session/references/asking-the-user.md` relative to this file, if `.agents/skills` isn't present) and follow it.

Assert on outcomes a caller can observe: a return value, output, a file
written, a state change. Assert on an interaction, such as a call made to a
collaborator, only when the interaction is the behaviour, such as a message that
must be sent exactly once. Interaction tests break when the implementation
changes and the behaviour doesn't (*Software Engineering at Google*, ch. 12).

Cover the normal case, the boundaries, invalid and missing input, failures and
their cleanup, and any override a person is allowed to make. A failing test
has to fail because the behaviour is wrong, with a message that says what was
expected, not because something it needs is missing.

## Fixtures and test data

Build the data a test needs inside the test, or with a small builder whose
defaults are valid, so a reader sees what matters to this test without opening
another file. Name values by their role (`expired_token`, not `token2`). Shared
fixtures are fine for setup that no test reads, such as a temporary directory.
A fixture that several tests change is shared mutable state, which the section
on isolation rules out.

Prefer clarity over removing repetition in tests. Repeating three lines of
setup is cheaper than a helper the reader has to trace to understand one test
(*Software Engineering at Google*, ch. 12).

## Test doubles

Use the real implementation when it's fast, deterministic, and has simple
dependencies, which *Software Engineering at Google* (ch. 13) states as its
first preference. Use a double when the real one is slow, needs a service the
test can't start, or can't produce the failure the test needs, such as a
timeout or a full disk. Prefer a fake, a working lightweight version, over a
stub or a mock.

Never replace the thing whose behaviour the test is about. A test that mocks
the parser to test the parser passes whatever the parser does.

## Isolation and determinism

Each test runs on its own, in any order, and in parallel where the suite
allows it. It doesn't depend on another test having run, and it doesn't leave
state another test reads: temporary files go in a per-test directory, and
environment variables are set and restored by the test. Pin what changes
between runs, such as the clock, random seeds, the locale, and the terminal's
colour settings, so the same code gives the same result on every machine. A
test that can't be isolated says so in its name or a marker, and the repository
records why.

## When to run which tests

Run the tests for the behaviour you're changing while you write it, since they
give feedback in seconds. Once the change works, run the tests for everything
it touched. Run the full suite once before the change merges. Each repository
says which commands do this; a suite too slow for this cadence is a problem to
measure and fix, not a reason to skip a step.

## Coverage is a diagnostic

Coverage shows which code ran, not whether a test checked it. Use it after the
tests pass to find decisions in the changed code with a branch no test took,
and prefer branch coverage to line coverage where the tool has both, since a
line that ran can still hide a branch that didn't. A check tested only on its
allowed path still has its denied path untested. For each untested decision, add
a test when it carries risk, give the reason it needs none, or ask about it
when nobody has said what it should do. *Software Engineering at Google*
(ch. 11) puts it plainly: coverage "is not a substitute for thinking critically
about how well your system is tested."

## What is worth covering

Prioritise:

- boundaries and off-by-one conditions;
- invalid, empty, missing, maximum and minimum inputs;
- a regression case near a discovered bug, at the mechanism that failed;
- failure translation and cleanup;
- authorisation, ordering, transaction and concurrency invariants;
- code whose change risk is high despite a low branch count.

## What a test should not be coupled to

A test coupled to implementation detail fails when the implementation is
improved and passes when the behaviour breaks in a way the implementation
preserved. Assert on observable behaviour — what a caller can see — rather than
on the steps taken to produce it.

## An ignored test is unresolved evidence

A skipped, ignored or flaky test is a finding nobody closed. Track its reason,
its owner and its exit condition, or fix it. Do not normalise an unexplained
red build: a suite that is expected to be partly red has stopped being a
signal.

## Review prompts

- Is important behaviour untested, and which behaviour specifically?
- Are boundaries and failure paths covered, or only the happy path?
- Does a regression fix have a test near the mechanism that failed?
- Do any tests assert on implementation steps rather than observable
  behaviour?
- Is a slow test sitting at a level where faster evidence would do?
- Does every skipped or flaky test carry a reason, an owner and an exit
  condition?
