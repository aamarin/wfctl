# Test design techniques and failure families

A test plan draws its cases from two places: the techniques below, applied to
each obligation, and the failure families, which are causes that keep
producing defects in agent tooling. This page gives both.

## Techniques

Each technique turns one obligation into the cases that show it. Use the ones
that fit the obligation, and name the technique in the case when it isn't
obvious.

1. **Equivalence classes.** Split the inputs into groups the code should treat
   the same way, and test one input from each group. For example, a branch
   name with an issue number, one without, and one naming a closed issue.
2. **Boundary values.** Test the edges of each group: empty, one, the limit,
   and one past it. For example, a review group with 20 reviewers and one with
   21.
3. **Decision tables.** When the outcome depends on several conditions
   together, list each combination that changes the outcome and test each row.
   For example, auto-approve on or off against a record that is proposed or
   accepted.
4. **State transitions.** When something moves between states, test each
   allowed move and at least one refused one. For example, a plan moving from
   missing to current to stale and back.
5. **Error guessing from the families.** Read each family below and ask
   whether the change is exposed to it. This is where most escaped defects in
   agent tooling come from.

## Failure families

These eleven families come from wfctl's defect evaluation in issue #871, which
classified 66 escaped defects and found that these causes account for 57 of
them. Each family has a one-line definition and the shape of a test that
guards against it.

A plan gives every family a row: the case that guards against it, or `no` with
the reason it doesn't apply. A light plan considers P1, P2, P3, P4, and P7
first, since together they hold more than half of the escaped defects.

| Family | Definition | Test shape |
| --- | --- | --- |
| P1 | A check matches text and misses another valid way to write the same thing, or matches more than it should | Test the alternate forms: quoted, wrapped, the short and the long flag, a symlinked path, and a near-miss that must not match |
| P2 | Silence, a skipped step, or a missing file is read as success | Skip the step or remove the file, and assert the result doesn't read as success |
| P3 | A file's presence, size, or a count stands in for the condition it was meant to show | Give it a file that exists but is empty or wrong, and assert the condition reads as unmet |
| P4 | Two components compute the same fact and disagree | Give both components the same input and assert they give the same answer |
| P5 | A gate trusts an input that the actor it gates can change | Change the input from the gated actor's side, and assert the gate still reads the trusted copy |
| P6 | A fallback inherits state that belongs to something else | Trigger the fallback where the other thing's state exists, and assert it isn't used |
| P7 | A shipped step can't be invoked by the agent that is told to run it | Invoke each step the instructions name, the way the agent would, and assert it runs |
| P8 | A second agent host or shell is assumed to behave like the first | Run the same command under each supported host or shell, such as bash and zsh, and compare |
| P9 | An install leaves state behind across versions or repeat runs | Install twice, and upgrade from an older version, then assert the result matches a clean install |
| P10 | A hand-edited or wrongly typed value crashes code that promises not to crash | Feed the wrong type, an empty value, and a malformed value, and assert a clear message instead of a crash |
| P11 | A skill's instructions contradict the environment, the code, or themselves | Follow the instructions on an installed tree and check each command, path, and name they give exists and agrees |

## Families a repository adds

A repository's accepted testing policy can name more families, in a
`testing-policy` record found through `wfctl arch context`. Each one gets its
own row in the plan, under the name the policy gives it, with the same rule:
a case that guards against it, or `no` with the reason.
