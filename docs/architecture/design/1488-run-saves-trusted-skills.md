---
status: proposed
governs: evidence-and-derivation, design-method, install-and-drift, consumer-repo
---

# Each review run saves the whole trusted skills folder

## Context

`review-panel-from-trunk` says reviewers read a trusted copy of the rubric and of the skills it points to. A rubric points to other skills in two ways: `../<skill>/…`, relative to its own file, and `.agents/skills/<skill>/…`, relative to the worktree. The second form is a problem, since a reviewer working in the worktree would open the branch's copy.

## Verified

1. wfctl ships 50 skills, 1.3 MB in all (`wfctl/agents/skills/`, 9d778827).
2. `code-review` and `reviewing-security` link to three and two other skills. Following every link from either one reaches 21 skills, 840 KB.
3. `code-review` links to `clean-code` and `resolving-engineering-findings` only as `.agents/skills/<skill>`.
4. `git checkout-index` applies the worktree's `.gitattributes`. In a test repository on 2026-12-30, an uncommitted `*.md text eol=crlf` changed the text it wrote for a file from `main`. `git cat-file` returned the file as committed.
5. The import check lets no `evidence` module import `install`, and lets `cli.py` import both.
6. `is_private_report` in `evidence/_folders.py` counts any file it doesn't know in a run's folder as a report.

## Assumed

- A reviewer follows a `../` link relative to the file that holds it. `reviewing-security` already depends on this. A live scenario where a reviewer opens the worktree's copy would show it's wrong.

## Direct baseline

Save only the rubric's own folder. The reviewer follows the rubric's links from there, and every linked skill is missing or comes from the worktree.

## Decision

`review start` builds one folder, `rubric/`, beside the run's reports:

1. It copies the installed wfctl package's skills. It skips this step if the package is inside the worktree.
2. It replaces each skill the trunk tracks with the trunk's copy, from `.agents/skills/` or, in wfctl's own repository, `wfctl/agents/skills/`. It reads the files with `git cat-file`, so nothing in the worktree can change their text.
3. In the copy, it rewrites each `.agents/skills/<skill>` link as the matching `../` link, so no link leads back to the worktree. The rewrite depends only on the file's place in the folder, so two runs with the same skills save the same bytes.

It then reads the links in the rubric's own folder once. If the rubric or a skill it links to isn't in the copy, `review start` refuses. If the worktree's version of any of them differs from the trusted text before the rewrite, it warns.

The run record holds the rubric's source, its path in the copy, the copy's hash, and whether the worktree's version matched. `cli.py` passes the package's folder in, so `evidence` still doesn't import `install`.

A plugin's rubric and the rubric of a group only the branch lists aren't copied. The record names their source instead.

## Diagram

```mermaid
flowchart LR
  subgraph baseline
    s1["review start"] -- "copies one skill" --> c1[("rubric folder")]
    r1["reviewer"] -- "reads" --> c1
    r1 -- "follows .agents/skills links" --> w1[("worktree's skills")]
  end
  subgraph decision
    p2[("installed package's skills")] -- "copied by" --> s2["review start"]
    t2[("trunk's skills")] -- "copied by" --> s2
    s2 -- "writes, links rewritten" --> c2[("rubric/ (new)")]
    r2["reviewer"] -- "reads, and follows every link" --> c2
  end
```

The decision removes the arrow from the reviewer to the worktree's skills. When a rubric gains a link to another skill, the baseline needs a change to what gets copied, and the decision needs none.

## Considered

- **Copy only the skills the rubric links to.** We didn't choose it because following every link still copies 840 KB of 1.3 MB, and a skill named without a path would be left out with no error.
- **Save one copy per distinct content and share it between runs.** It uses less disk. We didn't choose it because one edit to the shared copy would affect every later run, so each run would have to check it again.
- **Tell reviewers to read `.agents/skills/` paths from the copy.** It needs no rewrite. We didn't choose it because a reviewer that misses the instruction reads the branch's text, and nothing would show it.

## Consequences

The saved copy and its hash show which instructions a run was given. They don't show that a reviewer opened or followed them.

Each run uses about 1.3 MB of local disk, and wfctl keeps it as long as the run's reports. The machine we measured has 656 saved runs, which would come to about 0.9 GB. Reading and writing the copy took under 0.05 seconds.

The copy holds no review findings, so the code that finds reports has to skip `rubric/`. Otherwise every run would seem to hold hundreds of reports.

The saved text isn't byte for byte the trusted text, because its links are rewritten. That's why the comparison with the worktree happens before the rewrite.

A link written a third way, such as an absolute path, isn't rewritten.

## Verification

1. A test edits a linked skill in the worktree and checks that the copy holds the trusted text.
2. A test checks that every link in the shipped rubrics leads to a file inside the copy.
3. A test runs `wfctl store reviews` after a run, and checks that `rubric/` isn't counted as a report.
4. A live scenario shows a reviewer reading the copy. It uses the maintainer's subscription, so it waits for their approval.

## Log

- 2026-12-30  proposed  — #1488 level 3
- 2026-12-30  proposed  — revised while planning. The trunk's files are read with `git cat-file`, and the disk use is measured
