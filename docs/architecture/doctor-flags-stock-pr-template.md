---
status: accepted
diagram: data-flow
governs: install-and-drift, consumer-repo
---

# Doctor reports an unedited PR template that a newer wfctl replaced

## Decision

`wfctl doctor` reports when a repository's PR template is byte-identical to a
template an earlier wfctl release seeded, and prints the command that replaces
it with the current one. A template that matches no shipped version has been
edited by the project, so doctor says nothing about it, and nothing replaces it.

`install-config` stays seed-once. It still refuses to overwrite an existing
template, and only the user's `--force` replaces one.

## Boundary

```mermaid
flowchart LR
    subgraph wfctl["wfctl wheel"]
        H["hashes of every<br/>shipped template"]
        D["doctor"]
    end
    subgraph repo["consumer repository"]
        T[".github/pull_request_template.md"]
    end
    H -. "read" .-> D
    T -. "read and hashed" .-> D
    D -->|"older stock template: print the update command"| U["user runs install-config --force"]
    U --> T
    D --x|"replace an edited template"| T
```

The dotted arrows are files read when doctor runs. The crossed edge is what
doctor never does: it reports, and only the user replaces the file.

## Context

`install-config github` seeds the PR template once and never touches it again
(`install-modes.md`). Previously, that meant a repository seeded before #1109
keeps the old template forever, and nobody is told the shipped one changed.

#1109 rewrites the template and asks how existing installations receive the
update without overwriting a project's own choices. A seeded template is
either still the stock file, or the project has edited it. Only the first can
be replaced safely, and nothing records which one a repository has.

## Direct baseline

Change nothing in install or doctor. `opening-a-change` already reads older
templates correctly, since a template with no omit markers gets every section
answered (`template-marks-optional-sections.md`). A user who wants the new
template runs `install-config github --force` after reading the release note.

We didn't choose this because the release note reaches the user once, and an
unedited template stays out of date in every repository whose user missed it.
The update is safe in exactly that case, so leaving it to chance costs the
user the new format for no benefit.

## Owns truth

wfctl knows which template contents it has shipped, since each release carries
the file. The repository's file shows only its current contents, and a user
can't tell by reading it whether those contents are stock or edited.

The repository can't record this either. `install-config` writes no manifest
for a seed, and repositories seeded before this change have nothing to read.
Comparing contents against every shipped version works for all of them,
including the ones that predate this record.

## Considered

- Replace an unedited template automatically, during `install-skills`. We
  didn't choose this because seed-once means wfctl owns nothing after the
  write, and a silent rewrite of a committed file shows up as an unexplained
  diff in the user's next commit.
- Record the seeded template's hash in the manifest at seed time. It is sound
  for new seeds. We didn't choose this because no repository seeded so far has
  the entry, and those are the repositories this change has to reach.
- Report any template that differs from the current shipped one. We didn't
  choose this because an edited template is the project's own, and a report on
  every run that it differs nags the user about a choice they made.

## Consequences

wfctl ships a list of the content hashes of every PR template it has released.
A test fails when the current shipped template's hash isn't on the list, so a
change to the template can't ship without it.

doctor's message is informational and doesn't change its exit code, since a
stale stock template breaks nothing.

## Log

- 2026-12-09  proposed    — the level-2 gate for #1109
- 2026-12-09  accepted    — by the agent under auto-approve, with no person asked
