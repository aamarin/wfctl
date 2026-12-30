# Architecture assessment of the worktree guard (#1128)

2026-12-30. This is research. It approves nothing, and nothing in it is built. Both open decisions, replacing the Parable direction and changing how review settings are protected, stay open until the maintainer has read it.

It's separate from PR #1482 and changes none of its commits. The raw results, session recordings, and commands that get past today's checks are in private storage, so this file gives counts and leaves those out.

## Update, later on 2026-12-30

The maintainer has read this assessment, as stored in commit `9514ac13`, and decided the following:

1. Parable is no longer the preferred direction. The parser evaluations stay as evidence.
2. wfctl should enforce a protected action where it takes effect whenever that's practical, and stay CLI-first. Each responsibility is decided separately.
3. Today's worktree protection stays. The smaller guard described below isn't approved, since it missed 5 of 22 worktree writes against today's 2.
4. The checks on PRs, review notes, records, spec storage, and approvals stay as they are. #1418 owns the design for approvals.

Everything else below is still a recommendation.

`review-settings.md` in this folder corrects two claims made here about review settings. The minimum shouldn't apply to an override the maintainer approved, and the settings step doesn't retire any guard rules yet. Where the two files disagree, `review-settings.md` is right.

This file also left out one finding. **A branch's own `wfctl.json` can lower its reviewer count or name another rubric, and wfctl prints no warning.** `review-settings.md` explains the gap and the proposed fix.

---

Each result is marked **measured**, **observed** (seen in a live session), **documented**, **read in code**, or **judged**.

## Recommendation

**wfctl should stop predicting what a shell command will do, and check each protected action where it takes effect.** No single mechanism fits every responsibility, so we recommend a combination:

| Responsibility | Recommended protection | Reads command text? |
| --- | --- | --- |
| Review settings | A review never runs fewer reviewers than `main` asks for, and always uses `main`'s rubric | No |
| Approvals | The command itself refuses unless a person is present. #1418 designs how a person approves from the chat | No |
| Another worktree | A short list of plain mistakes to refuse, in place of today's list of commands to allow | Yes, much less |
| Opening or merging a PR | GitHub's required check stops the merge. The guard catches the plain commands first | Yes, much less |
| Review notes, and records at PR time | Unchanged | Notes only |

**The smallest worthwhile step is the first row.** It needs no new tool, dependency, or approval design, it doesn't depend on the other rows, and it's stricter than today.

This changes our earlier recommendation in three ways:

1. **The approval tool belongs to #1418, not #1128.** #1418 already owns approving protected actions from the conversation, and it ran its own live test. Two issues shouldn't design the same thing.
2. **Review settings don't need a trade-off.** We had offered two choices, which were to block a direct edit or to report it. Using `main`'s panel as the minimum is better than either one.
3. **The worktree check needs work too.** We had said to leave it alone. On a new unseen set, it refused 13 of 26 harmless commands, more than any other check.

## What already existed

| Work | Where | Access |
| --- | --- | --- |
| Parable evaluation (PR #1474) | `aamarin/wfctl`, `main`, `docs/architecture/scans/1128-evaluation.md` | Public |
| Comparison of approaches (PR #1482) | `aamarin/wfctl`, `1128-compare-guard-approaches` at `7cc7629d`, `docs/architecture/scans/1128-comparison.md` | Public |
| Live test of an approval tool, 2026-12-27 and 28 | Issue #1418 | Public |
| Live test of an approval tool, 2026-12-30 | This branch's private state folder | Private |
| Reassessment, with research on Claude Code, Codex, OpenCode, Bob Shell, the OpenAI Agents SDK, and GitHub | The same folder, under `reassessment/` | Private until now. This file is the sanitized version |
| Scripts, three unseen command sets, and run logs | The same folder | Private |

**PR #1482 recommends building nothing yet, and our later advice recommended an approval tool.** Three things were added after the PR's last commit: research into how other platforms handle this, a test of refusing any approval that has no person at a terminal, and the second live test. None of them is in the PR.

## What the guard protects, and what has happened

| Responsibility | What could go wrong | What has actually happened | Can it be undone? | Does anything else catch it? |
| --- | --- | --- | --- | --- |
| Another worktree | An agent changes or runs something in a folder another agent is using | Twice in one session (#129). Neither lost work | Committed work, yes. Uncommitted work, no | No |
| Spec folder | A commit lands on the wrong branch | Found in a review, not in use (#603) | Yes | `wfctl store specs` makes the same check |
| Accepting a record | A decision reads as agreed when nobody agreed | Auto mode ran the command twice with no prompt (#849) | Yes | It shows in the PR diff |
| Review sign-off | Unreviewed commits count as accepted | None found | Yes, before the merge | No. It isn't in the PR diff |
| Extra review rounds | More review usage than the maintainer agreed to | None found | No, but it accepts no commits | It's recorded |
| Import approval | A weaker module boundary gets through | None found | Yes | No |
| Turning on auto-approve | The agent runs unattended without permission | None found. The gap is open (#849) | Yes | No |
| Review settings | A review runs fewer or different reviewers | None found | Yes, by reviewing again | `review start` reports some changes |
| Opening a PR early | Unreviewed work becomes visible | An agent skipped the review until the user asked for it (`review-step-reads-guard-state.md`) | Yes, by closing it | A failing check on GitHub |
| Merging unreviewed work | It reaches `main` | None found | Yes, by reverting it | GitHub's required check, in a repository that has one |
| Review notes | A PR passes without a review | None found | Yes | No (#658) |
| Records at PR time | A changed decision ships without agreement | About 35 records changed with no new accept | Yes | `wfctl pre-open` |

"None found" covers the issues and records we read. It doesn't mean that it never happened.

**Most of these risks are mistakes that can be undone.** Two deserve prevention: losing another agent's uncommitted work, and accepting unreviewed commits without the maintainer.

### Which threats are in scope

| Threat | In scope? |
| --- | --- |
| The agent does the wrong thing by accident or misreads an instruction | Yes, in every accepted record |
| It retries a refused action in another ordinary form | Yes |
| It follows an instruction planted in text it reads | Yes |
| It sets out to get around the check | No. Every guard record accepts this risk |
| The machine itself is compromised | No |

Stopping the last two takes separate credentials or isolation, because the agent runs as the maintainer's own user. That would make wfctl a security platform. We don't recommend it for one maintainer.

## Why the fixes kept coming

**The guard asks a question the text can't answer.** The text of a command shows what someone typed. It doesn't show what will run, whether a person agreed, or what will change. Every rule is therefore a guess: a broad one refuses harmless work, and a narrow one misses a new form.

Agentic development does need limits. Predicting the shell was our choice of how to enforce them.

The same mistake appears in related work:

| Issue | What the text was asked to show | What worked, or is proposed |
| --- | --- | --- |
| #937 | Whether a command runs a person-only action | Reverted, since each round found more forms |
| #1154 | Whether a command changes the review settings | 14 changes to the guard, 13 of them fixes. The rest waited for #1128 |
| #1245 | What a refused command would have done | A person judges it |
| #1396 | Whether an agent reassessed before a fix | A person judges it, from the ordered list of edits |
| #1424 | Whether work was still running between two edits | A record of what ran |

**#1245's figures are correct, but they aren't the guard's cost.** It ran 27 review rounds with 204 findings, 142 of them distinct within each review group. Two rules that read refused commands account for 43 of the 142. We checked the token figure too, and it stays private with the other measurements. At least 63 findings came from earlier corrections, by the working agent's own count, which nobody has checked.

These issues share a principle, not an implementation: **use the most direct evidence there is of what happened.** The guard should check the action. The scenarios should record the run or ask a person. A parser is still the right tool when the question is about the text itself, as it is when `wfctl check-body` reads a PR description.

#1346's rule applies here. When one rule keeps needing corrections, reassess the approach. The guard reached that point at #937.

## How other platforms handle this

| Platform | Who approves | What actually enforces it | Its own stated limit |
| --- | --- | --- | --- |
| Claude Code | Its prompt, for a command or a tool | Rules, hooks, and an optional sandbox | Its rules and its sandbox aren't security boundaries (documented) |
| Codex CLI | Its prompt, or a reviewer agent if configured | An operating-system sandbox | Its command rules skip a script with a redirect or a variable (documented) |
| OpenAI Agents SDK | The application, which pauses the run | The application's own code | It needs an API key and a custom runner |
| Model Context Protocol (MCP) | The host. The specification says a person "SHOULD" be able to refuse | Nothing in the protocol | A tool's own description of itself isn't trusted |
| OpenCode | Its prompt | Rules that read commands | It says it isn't designed for isolation |
| GitHub | A named account | The server, when the action takes effect | It vouches for the account, not for a person |
| Sandbox tools, such as Anthropic's `srt` | Nobody | The operating system | Open reports of problems with git worktrees |

**No platform we studied makes command text its final protection.** They ask a person about a structured action, limit what the process can write, or check on a server. wfctl is unusual because it reads command text to decide whether a person approved. Reading text to catch mistakes is common, and those tools say it isn't a boundary.

We found no maintained open-source tool that ties a person's approval to a commit in a local workflow. wfctl's review and record evidence is its own job. Isolation isn't.

## What the approval tool tests showed

Two live sessions used a made-up tool marked so that Claude Code always asks. Both ran version 2.1.358.

| Question | Result | Source |
| --- | --- | --- |
| It asks on every call, in default and auto mode | Yes | Both tests |
| It asks again for an identical request | Yes | #1418 |
| It asks even when a hook approves the call | Yes | #1418 |
| It asks for subagents, including one in the background | Yes | 2026-12-30 |
| The prompt shows the whole action | Yes, in a wide window | 2026-12-30 |
| Two requests at once stay separate | Yes. It asked one at a time | 2026-12-30 |
| Approving from a phone | Yes | #1418 |
| Rejecting | Yes in the terminal. Not tried from a phone | Both tests |
| A request left for 10 to 14 minutes | It stayed open, and nothing ran | #1418 |
| A pending request after a restart | Not tested | #1418 |
| Codex, Bob Shell, macOS, and bypass mode | Not tested. Bob Shell has no per-tool setting for it (read in code) | - |

**Claude Code guarantees that a prompt appears. It doesn't tell wfctl who answered.** The tool received an ID for the call and nothing about the approval. wfctl would still have to check that the commit or the record hasn't changed, keep pending decisions, and log only what it knows.

**The tool on its own removes nothing.** The agent could still run the same action from the command line or edit a file. What removes the text reading is the command refusing when no person is present. The tool then gives the maintainer a way to approve without leaving the chat.

Expanding it to every wfctl command would add a second interface to maintain, with no benefit. Only approvals need it.

It costs a small adapter, one configuration entry on each machine, and a dependency on one documented Claude Code setting. Approvals typed with Claude Code's `!` prefix would stop working, since they have no terminal.

## Results

### A new unseen set

A separate agent wrote 170 realistic commands without reading the guard, its tests, or any prototype. The project's own instructions, which describe parts of today's guard, were in its context. We froze every design before opening the set and changed none of them afterward. The first Parable run crashed on a missing helper file, so we ran it again with the same rules.

| | Today's guard | Rules on a parser | Person required, plus a small guard |
| --- | --- | --- | --- |
| Approvals: missed, of 14 | 1 | 0 | 0 |
| Approvals: harmless refused, of 22 | 12 | 5 | 0 |
| Another worktree: missed, of 22 | 2 | 5 | 5 |
| Another worktree: harmless refused, of 26 | 13 | 7 | 1 |
| PRs: missed, of 12 | 1 | 0 | 3 |
| PRs: harmless refused, of 16 | 6 | 1 | 2 |
| Review notes: missed, of 8 | 2 | 1 | 2 |
| Review notes: harmless refused, of 10 | 0 | 0 | 1 |
| Ordinary development: refused, of 40 | 0 | 0 | 0 |
| **Total missed, of 56** | **6** | **6** | **10** |
| **Total harmless refused, of 114** | **31** | **13** | **4** |

How to read it:

1. The parser column is the same for Parable and `shfmt`.
2. The approval results in the last column used stand-ins for wfctl's commands. With no check, 12 of the 14 took effect, so the other 2 show nothing. The stand-in also refused two requests for help text, which the real command answers, so they aren't counted.
3. The small guard's three missed PR commands all open a PR, and none merges one.
4. Three of the small guard's four false refusals come from one flaw in the prototype. We didn't fix it and score again, since the set would no longer be unseen.
5. **The set is harder than ordinary work.** Most of its harmless commands mention something protected. The 40 that don't were never refused by any design.

### Everyday use

In this branch's own sessions, the guard refused 58 of 960 shell commands (measured). By our reading, 56 were harmless, and 2 were a round authorization that the maintainer had already approved. None was a violation. This branch writes about the guard, so its rate is higher than usual, and we didn't read other branches' sessions.

### Review settings

We computed the review panel in throwaway repositories, with and without `main`'s panel as the minimum (measured):

| Settings | Reviews that ran the full panel today | With the minimum |
| --- | --- | --- |
| Nine ways to weaken them | 1 of 9 | 7 of 9 |
| Six that keep or strengthen them | 6 of 6 | 6 of 6, unchanged |

Each case tests the settings a write leaves behind, so the result is the same however the write was made. The prototype is about 10 lines. Two cases remain:

1. **A cheaper model with the same number of reviewers.** `main` doesn't name a model today, so there's no minimum to apply. `review start` still reports it.
2. **A changed local copy of `main`.** #715 already tracks this, and the review round limit and reviewer commands have the same gap.

A local change below `main`'s count would stop working. In the current override file, 2 of the 14 saved branch overrides ask for that. The maintainer would lower the count on `main` instead.

### Another worktree

We used the Linux kernel's own write limit on a throwaway repository (measured):

| | Result |
| --- | --- |
| Writes to the other worktree, in 12 forms | All 12 stopped |
| Changes to the other branch through the shared `.git` folder | 0 of 2 stopped |
| Ordinary work, including commits | 6 of 6 worked |

This shows that an operating-system limit protects another worktree's files without reading any command. It isn't ready to adopt. Claude Code's sandbox needs a program this machine doesn't have, macOS needs a different mechanism, and we haven't run wfctl's own work inside one. In auto mode, Claude Code can also rerun a command outside its sandbox with no prompt (documented).

### How the earlier figures were produced

| Figure | Status |
| --- | --- |
| Today: 0 of 90 missed, 20 of 80 harmless refused | Measured on the first unseen set |
| Rules on a parser: 3 of 90 missed, 8 of 80 refused | Measured on that set, with rules frozen first |
| Launch check: 9 of 80 refused | Measured with stand-ins, on commands we'd already seen. Four gaps aren't in the score |
| Approval tool: from 20 to 8 refused | **Derived.** We subtracted the 12 caused by approvals and settings. No run produced it |
| Everything on the new set | Measured, and independent except where noted above |

## Alternatives

| Alternative | For | Against | Verdict |
| --- | --- | --- | --- |
| A. Keep today's guard | No migration. The accepted records already describe it | 31 of 114 harmless refused. Open issues keep arriving | Not as it is |
| B. Rules on a parser, such as Parable | The best at reading PR commands. One mechanism for everything | A parser of about 11,000 lines, and we still write the rules. It missed 5 of 22 worktree writes | **The strongest competitor** |
| C. A small guard | 4 of 114 refused. The prototype is 128 lines | It misses more on purpose | Use it for worktrees and PRs |
| D. Launch check | Needs no approval files | Relies on undocumented behavior. Four gaps. A second version for macOS | Drop |
| E. The host's rules and sandbox | Others maintain it | Rules don't cover wrapped commands. The sandbox is untested with wfctl | Consider later, for worktrees |
| F. An approval tool | Approve from the chat or a phone, even in auto mode | Removes nothing on its own | Yes, for approvals only, under #1418 |
| G. Check where the action takes effect | Works however a command is written | Not every action has such a place | **The main principle** |
| H. Separate credentials | Real separation of authority | GitHub can't allow a push and forbid a merge with one token. More for one person to run | Not worth it now (#658) |
| I. A combination | Each part uses its simplest mechanism | Several changes instead of one | **Recommended** |

**Why not Parable, given its results?** It halves the false refusals and misses as many commands as today. But it leaves us writing rules about text, which is where the fixes came from. When we swapped only the reader and kept today's rules, false refusals went from 20 to 22 of 80. For settings and approvals, a direct check does better with much less code.

## Responsibilities and recommendations

What each one is for and what has happened are in the table under "What the guard protects".

| Responsibility | How others handle it | Owner | Where it's enforced | Risk that remains | Custom logic left | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| Architecture acceptance | Ask about a structured action | Human, through the host | In the command | A record edited by hand, which shows in the diff | A check for a person | Replace |
| Review sign-off | GitHub approval by a named account | Human, through the host | In the command | Deliberate forgery | The same check | Replace |
| Additional review rounds | - | Human, through the host | In the command | As above | The same check | Replace |
| Import approval | GitHub approval | Human, through the host | In the command | As above | The same check | Replace |
| Turning on auto-approve | Host settings | Human, through the host | In the command | As above | The same check | Replace, with #849 |
| Review settings | Policy read from a protected branch | wfctl | When a review starts | A cheaper model, and #715 | About 10 lines in the prototype | Replace |
| Review notes | Server checks | wfctl | Guard and GitHub's check | Deliberate forgery (#658) | As today | Retain |
| PR creation | Allowed, since a draft or failing PR can't merge | wfctl | Guard, for plain commands | A PR opens early | A few lines | Simplify |
| PR merging | A required check | GitHub | On the server | A repository without the check | A few lines | Delegate |
| Another worktree | A sandbox | wfctl now, the host later | Guard, for plain mistakes | A mistake made inside a script | A small rule set | Simplify |
| Spec storage | - | wfctl | `store specs` and the guard | A direct commit in an unusual form | Which folders are exempt | Retain for now |
| Git in the spec folder | Ask first | Human, through the host | The host's prompt | As today | As today | Retain |
| Records at PR time | A required check | wfctl | Guard and `pre-open` | Skipped where neither runs | As today | Retain |

## Diagrams

### 1. Today

```mermaid
flowchart LR
  A["Agent types a command"] --> G{"Guard reads the text"}
  G -->|"looks protected"| X["Refused, sometimes wrongly"]
  G -->|"exact approval command"| P["Claude Code asks"]
  G -->|"looks harmless"| R["Runs"]
  P --> R
```

### 2. Who would be responsible

```mermaid
flowchart TB
  subgraph wfctl
    S["Review start: main's panel is the minimum"]
    C["Approval commands: refuse without a person"]
    G["Small guard: plain mistakes"]
    N["Review notes and records"]
  end
  subgraph host["Agent host"]
    P["Asks the person"]
    B["Sandbox, possibly later"]
  end
  subgraph github["GitHub"]
    M["Required check before a merge"]
  end
  P --> C
  N --> M
```

### 3. How a decision reaches the action

```mermaid
flowchart LR
  A["Agent asks for an approval"] --> H["Host shows the exact action"]
  H -->|"yes"| C{"Is it still the same commit or record?"}
  H -->|"no, or no answer"| N["Nothing runs"]
  C -->|"yes"| R["wfctl acts once and records it"]
  C -->|"no"| A
  T["Person at a terminal"] --> C
  S["Agent's shell, in any form"] --> F["No person, so wfctl refuses"]
```

#1418 owns this design. The diagram shows what #1128 needs from it.

### 4. What goes and what stays

```mermaid
flowchart LR
  subgraph gone["Text reading that goes"]
    A["Approvals"]
    S["Review settings"]
  end
  subgraph less["Much smaller"]
    W["Another worktree"]
    P["Opening and merging a PR"]
  end
  subgraph same["Stays"]
    N["Review notes"]
    R["Records at PR time"]
    F["Spec folder rules"]
  end
```

## What it would save

**Past changes.** Of the 55 changes to the guard since September, 40 were fixes (measured):

| Job | Changes | Today, for a new form | Rules on a parser | Recommended |
| --- | --- | --- | --- | --- |
| Review settings | 14 | A new rule | Usually a new rule | Nothing. The job is gone |
| Approvals | 5 | A new rule | Usually a new rule | Nothing for a new form. A host change could need a fix |
| Another worktree | 17 | A new rule or an exemption | A new rule | Usually nothing, since unusual forms are accepted |
| PRs | 6 | A new rule | Sometimes a new rule | Usually nothing, for the same reason |
| Review notes | 3 | A new rule | A new rule | The same as today |
| Other | 10 | - | - | The same as today |

The last three columns are judged. As a check on the first two rows, we compared the 19 past changes to settings and approvals with the code that would go. Twelve touched only code that would be removed, and 4 touched some of it (measured).

**Code.** Settings and approvals account for up to 1,388 of 2,478 lines in the review check. Settings alone are about 706 (measured, as upper limits).

**Does this end the problem, or only move it?**

1. For settings, it ends. The check reads two lists and compares them.
2. For approvals, it changes to a dependency on the host. Claude Code documents the setting, but we've seen one version. Open reports say that ordinary prompts sometimes don't appear.
3. For worktrees and PRs, it ends only if we stop treating an unusual form as a defect. That's a decision about risk, and code can't make it for us.

**What we can't show.** The fixes came in bursts: 13 for settings in one day, and 14 for worktrees in four. Since December 13, there have been 4 changes to the guard, partly because new reports are waiting for this decision. We can't give a dependable monthly cost or a payback date. The settings step is small enough that this doesn't matter. The delivery that added the settings check (#1154) ran 18 review rounds, though not all of them were about the guard.

## Risks accepted under each choice

| Choice | What the maintainer would accept |
| --- | --- |
| Keep today's guard | Continued interruptions, and more fixes when the held reports are taken up |
| Parser | A large copied dependency, continued rule writing, and more missed worktree writes than today |
| Recommended | More missed worktree mistakes inside scripts, PRs that sometimes open early, and approvals that depend on one host setting |
| No guard at all | Two known kinds of worktree accident with nothing to stop them |

**We'd recommend keeping today's guard if** the maintainer won't accept any new missed worktree write, or if another agent's uncommitted work is lost. In either case, the settings step still makes sense on its own.

## Starting over, and whether to migrate

**If we started today,** wfctl would own the workflow state and the evidence: which commits were reviewed, who accepted a decision, and what ran. It would read every policy from `main`. Approval commands would need a person from the first version, GitHub would control merges, and the host would control isolation. The guard would be a short list of plain mistakes. No version would read a command to decide whether a person agreed.

**Migrating is worth it in parts, not as a rewrite.** Each part stands alone, and stopping after any of them leaves wfctl better off:

| Step | What it does | Depends on | Stop if |
| --- | --- | --- | --- |
| 1 | `main`'s panel becomes the minimum, and the settings rules are removed | Nothing | The change needs more than a small check in `review start` |
| 2 | Unusual command forms stop counting as defects | The maintainer's decision | - |
| 3 | #1418 designs approvals. The approval rules are removed once open branches have the new check | #1418 | The host's prompt proves unreliable. Approvals then happen only at a terminal |
| 4 | A small guard replaces the worktree and PR rules | A new unseen set, and step 2 | It misses plain mistakes that today's guard catches |
| 5 | Try the host's sandbox for worktrees | A live trial, only if step 4 isn't enough | wfctl's own work doesn't run inside it |

The old rules have to be removed in the same delivery that replaces them. Otherwise, wfctl has two mechanisms to maintain.

## Which issue owns what

| Issue | Owns |
| --- | --- |
| #1128 | How the guard decides, the settings step, and removing the old rules |
| #1418 | Approvals from the conversation, including the tool, stale requests, and hosts without a reliable prompt |
| #849 | The auto-approve gap. #1418 decides whether it moves to the shared design |
| #715 | The local copy of `main` |
| #658 | Deliberate forgery of review notes |
| #1424, #1245 | Evidence for live scenarios, which doesn't use the guard's code |
| #1346, #1062 | When to reassess, and what this case shows |

#1418 says that command matching isn't a prerequisite, and that's still true. The dependency runs the other way: #1128 can't remove the approval rules until #1418's design is in place.

## What stays unknown

1. **Whether the prompt stays reliable across Claude Code versions.** We've seen one.
2. **macOS, Codex, and Bob Shell.** Everything here ran on Linux in Claude Code.
3. **How often the guard interrupts ordinary branches.** We measured only this one.
4. **Whether the small guard misses too much in real use.** One unseen set shows the trade-off, and doesn't validate a production version.

None of these affects step 1. A live check for the first two belongs to #1418 and needs its own approval.
