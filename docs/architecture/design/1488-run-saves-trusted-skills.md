---
status: proposed
governs: evidence-and-derivation, design-method, install-and-drift, consumer-repo
---

# Each review run saves the whole trusted skills folder

## Context

`review-panel-from-trunk` says reviewers read a trusted copy of the rubric and of the skills it points to. A rubric points to other skills in two ways: `../<skill>/…`, relative to its own file, and `.agents/skills/<skill>/…`, relative to the worktree. The second form is a problem, since a reviewer working in the worktree would open the branch's copy.

## Verified

1. wfctl ships 50 skills, 1.3 MB in all (`wfctl/agents/skills/`, 9d778827).
2. `code-review` and `reviewing-security` link to three and two other skills. Following every link from either one, or from `testing-review`, reaches 21 skills, 840 KB. wfctl ships all of them (a script over the shipped skills, 2bd83b7f).
3. `code-review` links to `clean-code` and `resolving-engineering-findings` only as `.agents/skills/<skill>`. `reviewing-security` links to `architecture-decisions` only as `../architecture-decisions/references/threat-model.md`.
4. `git checkout-index` applies the worktree's `.gitattributes`. In a test repository on 2026-12-30, an uncommitted `*.md text eol=crlf` changed the text it wrote for a file from `main`. `git cat-file` returned the file as committed.
5. The import check lets no `evidence` module import `install`, and lets `cli.py` import both.
6. `is_private_report` in `evidence/_folders.py` counts any file it doesn't know in a run's folder as a report.
7. pip and uv save a hash for every file they install, and record where the package came from. A package built from a branch matches its hashes, and the source names the checkout or the commit (`research.md` R14 in the feature's spec folder, nine installs on 2026-12-30).
8. `install/_provenance.py` already reads that source for `doctor`.
9. Four places in the shipped skills mention `../drawings/` or `../../drawings/`, which would land in the skills folder but isn't a skill. All three rubrics reach one of them.

## Assumed

- A reviewer follows a `../` link relative to the file that holds it. `reviewing-security` already depends on this. A live scenario where a reviewer opens the worktree's copy would show it's wrong.

## Direct baseline

Save only the rubric's own folder. The reviewer follows the rubric's links from there, and every linked skill is missing or comes from the worktree.

## Decision

`review start` builds one folder, `rubric/`, beside the run's reports:

1. It copies each skill the installed wfctl package can supply. `review-panel-from-trunk` says when the package can. wfctl checks the hash of the same bytes it copies, and leaves out a skill that fails. An editable install has no hashes, so wfctl follows the links in the skill's folder path and leaves the skill out if it leads into the checkout under review.
2. It replaces each skill the trunk tracks with the trunk's copy, from `.agents/skills/`. If the trunk doesn't have the skill there, wfctl looks in `wfctl/agents/skills/`, where wfctl's own repository keeps its skills. It reads the files with `git cat-file`, so nothing in the worktree can change their text.
3. In the copy, it replaces the folder's name `.agents/skills/` with the matching `../` path wherever a name follows it, so no such path leads back to the worktree. It does the same for a `../` path that climbs to `.agents/` and comes back. It doesn't work out where the path ends or whether it's a link. The rewrite depends only on the file's place in the folder, so two runs with the same skills save the same bytes.

wfctl then follows the links from the rubric to each skill they reach, until it finds no new one. If the rubric or any skill it reaches isn't in the copy, `review start` refuses. It also refuses if the trunk tracks one of them, or the skills folder itself, as a symbolic link, so the package's text never stands in for a skill the trunk tracks. The check covers both `.agents/skills/` and `wfctl/agents/skills/`, and the folder above each. wfctl looks in the second only for a skill the first doesn't have, so a link there doesn't affect the others.

A link is `.agents/skills/<skill>`, or a `../` path that lands in another skill's folder. A `../` path can also land on a name that isn't a skill, such as `../../drawings/`. If the copy has no folder with that name, wfctl treats the path as a link only when it ends in `<name>/SKILL.md` or the worktree has a skills folder with that name. Otherwise, it ignores the path. A plain path, such as `references/limits.md`, is a link to a file in the skill's own folder. In a file that sits beside the skills, such as `rules.md`, it's a link to another file or skill there. If a linked file is only in the worktree, or the trunk tracks it as a symbolic link or a submodule, `review start` refuses. A character that can be markup or part of a name, such as the `_` in `_limits.md_`, is read both ways. If the text leaves a skill's name in doubt, such as `my-skill*` or `[skill-name]`, it's a link only when the copy or the worktree has that skill. A skill that the package ships and can't supply still counts as a skill, so a link to it is refused and not ignored.

The warning covers the rubric and the skills it links to directly. wfctl compares the files in the trusted copy with the worktree's, before the rewrite. A file only the worktree has isn't a difference.

The run record holds the rubric's source, its path relative to the run's report folder, the copy's hash, and whether the worktree's version matched. `install` reads the package's folder, saved hashes, and source, and `cli.py` passes them in, so `evidence` still doesn't import `install`. The code that builds the copy decides whether the package can supply a skill, since that also depends on the checkout and the trunk.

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
- **Work out where each path ends, and rewrite only links.** An example path would keep its text. We built it and dropped it, because plain text doesn't always show where a path ends. After three corrections it still refused a link to a skill named `résumé`, and each spelling it misread led to the worktree.
- **Check only the rubric's own links.** It reads fewer files. We didn't choose it because a second link could still lead to a skill only the worktree has, with no warning.
- **Treat every `../` path into the skills folder as a skill.** It's a simpler rule. We didn't choose it because the mentions of `../../drawings/` would make wfctl refuse every review.
- **Check the package once, before copying anything.** It's one result for the whole package. We didn't choose it because one changed file would stop reviews that never read it, including in a repository whose trunk tracks every skill.
- **Count only `../` paths that end in `SKILL.md`.** We didn't choose it because the security rubric's link to the threat model rules would never be checked.

## Consequences

The saved copy and its hash show which instructions a run was given. They don't show that a reviewer opened or followed them.

Each run uses about 1.3 MB of local disk, and wfctl keeps it as long as the run's reports. The machine we measured has 656 saved runs, which would come to about 0.9 GB. Reading and writing the copy took under 0.05 seconds.

The copy holds no review findings, so the code that finds reports has to skip `rubric/`. Otherwise every run would seem to hold hundreds of reports.

The saved text isn't byte for byte the trusted text, because its links are rewritten. That's why the comparison with the worktree happens before the rewrite.

If a project's own rubric leads to a skill the project hasn't committed to the trunk, that review can't start until it does. The message names the file that holds the link.

wfctl refuses for a path it can read, and it can miss a few. It misses a path with no space around it in a language that uses none, a wildcard, and, outside a Markdown link, a name with a space or a file with no extension. It also misses the bare name of a skill nobody has when markup such as `*` follows it, since that could be a wildcard. If such a path leads to a skill or file with no trusted copy, the review starts and the reviewer finds nothing there. The panel skill tells the reviewer to report that.

The replacement also changes an absolute path or a web link that goes through `.agents/skills/`, so it no longer leads to the skills folder. A path held in a variable, the folder's name with no skill after it, or a path through another folder of skills, such as `.claude/skills/` or wfctl's own `wfctl/agents/skills/`, isn't changed. The copy can lack a skill that only such a folder has. For these, the panel skill tells each reviewer to open skills only from the saved copy, and nothing checks that they did.

If the trunk tracks `wfctl` itself as a symbolic link or a submodule, wfctl doesn't look for skills behind it, and reviewers get the package's text. In most projects that have a `wfctl` at the top, it's the tool, so refusing it would stop every review there.

An example path in the copy, such as `.agents/skills/<skill>`, reads as `../<skill>`.

## Verification

1. A test edits a linked skill in the worktree and checks that the copy holds the trusted text.
2. A test builds the copy from the shipped skills, and checks every link in every file. Each one leads to a file inside the copy, and no shipped rubric is refused.
3. A test links a rubric to a skill, and that skill to one only the worktree has. `review start` refuses.
4. A test uses a rubric with `../` paths that aren't links to skills. The review starts.
5. A test starts a run, and checks that `rubric/` isn't counted as a report, both by the function that looks for unsaved reports and by the count `wfctl store state` prints.
6. Tests install the package three ways: normally, from the branch, and with a changed file or missing metadata. Only the first supplies the rubric.
7. A live scenario shows a reviewer reading the copy. It uses the maintainer's subscription, so it waits for their approval.

## Log

- 2026-12-30  proposed  — #1488 level 3
- 2026-12-30  proposed  — revised while planning. The trunk's files are read with `git cat-file`, and the disk use is measured
- 2026-12-30  proposed  — revised after plan review round 1. wfctl follows links to the end, and the record says which text is a link, how the worktree is compared, and what happens with a symbolic link. The run record's path is relative
- 2026-12-31  proposed  — revised after plan review round 2 and the maintainer's change to `review-panel-from-trunk`. A normal install supplies skills wherever it is, and wfctl checks each skill against the install metadata. The report check names the command that counts reports
- 2026-12-31  proposed  — revised after code review round 1 and security review rounds 2 and 3. A link can also be a plain path to a file in the skill's own folder, and a linked file or a skills folder that has no trusted copy stops the review
- 2026-12-31  proposed  — revised after code review rounds 2 to 4 and security review round 4. wfctl replaces the folder's name everywhere and no longer works out where a path ends first, so a spelling it can't read never leads to the worktree
- 2027-01-01  proposed  — revised after the maintainer's decision on two CodeRabbit findings. wfctl refuses a skill in an editable install that leads into the checkout, and checks both of the trunk's skills folders for links and submodules
