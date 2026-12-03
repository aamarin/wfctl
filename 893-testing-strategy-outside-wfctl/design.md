# testing-strategy finishes outside wfctl

Contexts: design-method

## Problem Statement

`/testing-strategy` finishes its run in any repository that uses wfctl, and
when the repository can't answer something, the skill names who decides it and
what the maintainer should do next.

## Recommended Direction

The #876 quickstart ran the skill unattended against pfms and reached four
cases the skill gives no rule for. This change gives each one a rule. All four
are edits to `wfctl/agents/skills/testing-strategy/SKILL.md` and its wrapper,
plus tests. wfctl's code doesn't change, and the policy record format doesn't
change, since #877 and #890 read it.

Four decisions:

1. **Records with no area to attach to.** If the repository has accepted
   records that show an area reason but no domain page with a `Contexts` line,
   the skill names each record and its reason, and tells the maintainer to
   write a domain page with `/model-the-domain` and run the skill again, or to
   name an area. It doesn't invent area names from the records.
2. **Two files disagree.** If two files give different answers to the same
   question, the skill cites both under `## Evidence` and treats the question
   as one the repository doesn't answer. Attended, it asks the maintainer,
   quoting both. Unattended, the question becomes an open decision with the
   stricter default. No file type outranks another.
3. **No second reviewer.** The boundary drawing's validator is never the agent
   that classified the change, and never left blank. If the repository names
   no other reviewer, the maintainer validates each exemption claim at the PR,
   and the drawing says so.
4. **`uv run`.** The skill keeps its four bare grants and tells the agent to
   type each `wfctl` command with nothing in front of it, even if the
   repository's docs say `uv run wfctl`. The record
   `docs/architecture/design/893-testing-strategy-runs-bare-wfctl.md` holds the
   decision. A first draft granted the `uv run` form too, and the security
   review found that it let a run with prompts off execute code it had edited.

The design was answered under `auto_approve`, so each decision below carries
its basis, and the maintainer approves it at the PR. The handoff named two
starting points, and both held up. Case 2 asks the maintainer rather than
ranking files. Case 4 first followed the grant `start-session` ships, and the
maintainer dropped that after the security review.

## Behavior

### Case 1: accepted records, no domain page

Today, a pfms run lists the records on the notes page and prints only:

```
No contexts on the domain page, so no area interviews are offered. Name an area to ask for one.
```

The line is true, but it hides that the run found reasons for area policies
and dropped them. After this change, when at least one accepted record shows
one of the three area reasons, the run prints this instead:

```
No contexts on the domain page, so no area interviews are offered. These accepted records show a reason for an area policy:
  - account-deletion-controls: a mistake there is hard to undo
  - release-branch-deploys: a mistake there is hard to undo
To tie them to areas, write a domain page with a Contexts line (/model-the-domain does this), then run /testing-strategy again. Or name an area.
```

With no such record, the run prints today's line unchanged, which stays true.
The notes page's `## Evidence` names each record, its reason, and "no area to
tie it to". `## Areas` opens with today's no-contexts line.

The line prints in both modes. It's not an interview offer, so section 9's
"offer no area interview" doesn't suppress it. It prints whether or not the
repo-wide policy is accepted, since writing the domain page doesn't depend on
the policy, and the area interview still waits for the accept (section 8.1).

Level-3 consequence: section 8 step 2 needs the record reasons collected
before it prints, so section 1 step 3's reading of accepted records feeds the
area-reason check even when there are no contexts. Section 12 gains one line
form.

### Case 2: two files disagree

First, the skill checks whether the two files answer the same question. pfms's
`AGENTS.md` lists `pnpm test:e2e` as the E2E command, and the same file says
"Nothing gates `e2e/`, so it is verified by hand." Those answer different
questions, which command runs the suite and whether a change must pass it, so
the skill cites both and there's no conflict. A conflict is two answers to one
question from the bank, such as one file saying every change runs the E2E
suite and another saying the suite is unused.

Attended, for a real conflict:

```
Two files disagree on whether every change has to pass the E2E suite:
  - AGENTS.md:294 lists `pnpm test:e2e` as a required check
  - docs/tooling-decisions.md:<line> says end-to-end tests are unused
Which one is true?
```

The answer goes under `## Answers` with the date, and both citations stay
under `## Evidence`.

Unattended, the same question becomes an open decision:

```
- Every change passes the E2E suite (`pnpm test:e2e`). Decides: the maintainer. Default: every change passes it, since AGENTS.md:294 requires it and docs/tooling-decisions.md:<line> says the suite is unused.
```

Level-3 consequence: section 3 gains a step between "the repository answers
it" and "ask", and section 9's open-decision item can carry the two citations.

### Case 3: one maintainer, no second reviewer

The template's drawing has a box, `<independent reviewer> validates the
classification`. The skill fills it in this order:

1. A reviewer the repository names, such as a second person in `CODEOWNERS`
   or a review group the maintainer confirms validates exemption claims.
2. Otherwise, the maintainer, at the PR.

The box is never the agent that classified the change, and never blank. For
pfms the drawing reads:

```
change ──▶ agent classifies it ──▶ the maintainer validates the classification, at the PR
```

Attended, the skill confirms the fallback with the maintainer, since who
validates is a question that changes the policy. Unattended, `## Exemptions`
follows section 9 as it does today (an exemption doesn't apply until the
maintainer decides), and the drawing names the maintainer at the PR, since the
drawing needs a validator before any exemption exists.

Level-3 consequence: section 4 step 5 states the fallback order, and the
template's placeholder stays as it is.

### Case 4: wfctl through `uv run`

Today, in a checkout whose docs run wfctl through `uv run`, an unattended run
copies that form, prompts on `uv run wfctl status --json`, and stops there.
After this change the run types `wfctl status --json`, which the skill already
grants, and reaches its closing lines with no prompt.

## Boundaries and Ownership

No boundary moves. The maintainer already decides what the policy requires
(`records-hold-testing-policy.md`). Cases 2 and 3 send questions the skill was
answering silently, or not at all, back to the maintainer, which applies that
ownership rather than changing it. Case 1 sends the area question to the
domain page, where `branch-contexts-select-records.md` already puts it. This
was recorded with `wfctl arch none --context design-method`.

## Level 3: checked and assumed

| Checked | Assumed |
|---|---|
| Section 8 step 2 prints the no-contexts line and stops (`SKILL.md`, section 8). | Every repository that runs the skill has a bare `wfctl` on its `PATH`. |
| `model-the-domain` fills the domain page's `Contexts` line once the person accepts it (`model-the-domain/SKILL.md` line 110). | pfms has a file that calls E2E tests unused, as the issue says. The quickstart rerun confirms or corrects which file. |
| pfms `AGENTS.md:294` lists `pnpm test:e2e`, and `AGENTS.md:363` says nothing gates `e2e/`. | |
| `start-session` grants `uv run wfctl` and `uv run --project * wfctl` forms; no other shipped skill grants `uv run`. | |
| The grant test compares the skill and wrapper lines against `_GRANTS` and checks no pattern matches `wfctl arch accept testing-policy`. | |
| wfctl's own `testing-policy.md` has the code review group validate and the maintainer confirm at the PR (`maintainer-edits.md` in the #876 spec folder). | |

## Software design decisions

- docs/architecture/design/893-testing-strategy-runs-bare-wfctl.md — the skill keeps its bare grants and always types bare `wfctl`

Cases 1 to 3 change what the skill says and asks, and make no structural
choice, so they write no record.

## Considered

1. Case 1, derive area names from the record names. We didn't choose this
   because a `governs` field naming something that isn't on a domain page
   prints on every branch, so the policy would bind everywhere while claiming
   to bind one area.
2. Case 1, fold the records' stricter rules into the repo-wide policy. We
   didn't choose this because it makes every change carry rules meant for one
   area, and the maintainer didn't ask for that.
3. Case 2, rank file types, with CI configuration winning because it runs. We
   didn't choose this because CI shows what's enforced, not what the
   maintainer intends, and a gap between the docs and CI may be a bug on
   either side.
4. Case 2, the most recently changed file wins. We didn't choose this because
   a newer edit isn't more authoritative, and a file edited for an unrelated
   reason would win.
5. Case 3, an agent review group validates by default. We didn't choose this
   because an agent would be confirming another agent's classification, and
   wfctl's own maintainer added a confirmation at the PR for that reason.
6. Case 3, drop the validation edge for a solo repository. We didn't choose
   this because that edge is the one the agent can't cross on its own, which
   is what the drawing exists to show.
7. Case 4, the alternatives are in the record.

## Key Assumptions to Validate

- [ ] A rerun against pfms, unattended, writing to a scratch folder, reaches
      all four cases and prints the new lines. Run it after
      `uv run wfctl install-skills`.
- [ ] A run in a checkout whose docs say `uv run wfctl` types bare `wfctl`
      and finishes without a prompt.
- [ ] The edited sections don't touch section 7, so the branch merges cleanly
      with #891.

## MVP Scope

In: the four rules in `SKILL.md`, one new closing line form in section 12, tests for each rule a file
can show, and a release note.

Out: any change to `policy-record-template.md`'s record skeletons, section 7,
and wfctl's code.

## Not Doing (and Why)

- No change to the policy record format, since #877 and #890 read it.
- No edit to section 7, since #891 removes it.
- No `wfctl_command` config key, for the reason in the record.

## Open Questions

None. Each decision above is proposed, and the maintainer approves or changes
it at the PR.
