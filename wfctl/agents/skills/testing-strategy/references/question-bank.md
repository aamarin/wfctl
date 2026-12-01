# Discovery question bank

The questions the `testing-strategy` skill can ask, grouped by the evidence
that may already answer them. Read the evidence first. Ask a question only if
the repository doesn't answer it and the answer would change the policy. If the
repository answers it, write the answer under `## Evidence` on the notes page
with the file it came from, and don't ask.

## README and AGENTS.md

- Which command runs the tests, and does every change have to pass it?
- Is there a definition of done beyond the tests, such as a linter or a type
  check?
- Are any changes already treated as needing no new test, such as a typo in a
  document only people read?

## CI configuration

- Which jobs must pass before a change merges?
- Does any job cover one area of the code on its own?
- Does CI run anything a contributor doesn't run locally, such as a second
  language version or a slow suite?

## Test setup

- Where do the tests live, and what kinds are there: unit, integration,
  end-to-end, property, or snapshot?
- Does a change that alters behavior have to add a test that fails first?
- Is there a coverage or mutation threshold, and does every change have to
  meet it?

## Accepted records and the domain page

- Does an accepted record already set a testing rule, or one for one area?
- Which contexts does the domain page name? Those are the areas the skill can
  offer interviews for.
- Does any record mark a part of the system as hard to undo or as a safety
  check?

## Exemptions

- Which kinds of change, if any, need no additional behavioral test?
- Who classifies a change as exempt, and who validates that classification?
- Who authorizes an exception to a rule?

## Area reasons

Once the repo-wide policy is accepted, the skill offers an area interview only
for an area where the repository shows one of these reasons, and names the
reason when it offers:

1. A mistake there is hard to undo, such as money math, deleting or migrating
   data, or publishing a release.
2. It's a safety check, such as a guard that blocks a pull request or an
   approval prompt.
3. The repository already treats it as special, such as its own CI job, its
   own review group in `wfctl.json`, or an accepted record about how to test
   it. A `testing-policy*` record isn't one, since a policy is what these
   reasons argue for.

For each offer, name the evidence and the area you tie it to, such as "the
`ledger-tests` CI job, which runs only the tests for `billing`". If you
can't tell which area a piece of evidence belongs to, for example a review
group whose name isn't a context, ask the maintainer instead of guessing.

The maintainer can ask for an interview for any other area. A repeat bug
isn't a reason yet, since nothing tracks repeat bugs the same way across
repositories.
