Make a personal coding skill usable, and show that agents follow it

## Goal

A developer has a personal coding skill that captures the engineering judgment they confirmed, and can use it in a project they choose. The agent follows it there, and still follows the project's own rules.

## Context

The history analysis skill (#1438) can write a personal coding skill, but nobody has yet taken one from a real history to a working session. [The evaluation](https://github.com/aamarin/wfctl/blob/7f75a49b51efdd4e3761c79438919ee4968098d4/docs/architecture/scans/1504-evaluation.md) found that existing tools are enough to do that by hand. In its trials, agents followed a made-up skill in 12 of 12 runs, and in none of the 5 runs without it. In 3 of the 12, nothing mentioned the skill, and Claude chose it by itself.

Whether the skill makes code easier to maintain is a separate question, and #1518 covers it. **Delivery doesn't wait for that answer.**

## Visualization

![The developer approves each version, and existing tools install and load it.](https://raw.githubusercontent.com/aamarin/wfctl/7f75a49b51efdd4e3761c79438919ee4968098d4/docs/architecture/drawings/1504-personal-coding-skill-sequence.svg)

## Scope

Covers:

1. A documented way to run the analysis skill, approve the text, copy the skill to another machine, and use it in one project.
2. A dry run with a made-up skill in wfctl itself, in a separate worktree, with its normal instructions, installed skills, and the maintainer's settings.
3. The first session with the real skill, once the maintainer authorizes it.

Installing by hand and typing `/personal-coding-skill` are enough here.

The rest of the original scope moved, and nothing was dropped:

| Work | Issue |
| --- | --- |
| One command for setup, progress while reading, and shipping the analysis skill with wfctl | #1517 |
| Installing and updating private skills, trust, noticing changes, turning a skill on for one project, and recording when | #1513 |
| Loading the skill at the right workflow steps, and after a compaction | #1442 |
| Whether personalized guidance helps the developer | #1518 |

Dependencies: #1500 lands first. #1305 produces the real skill, and needs its own authorization. #1513, #1442, #1517, and #1518 don't block this.

## Decisions and constraints

Decided by the maintainer on 2026-12-31:

- The personal coding skill is an ordinary private skill. It gets no approval system or wfctl component of its own.
- The skill and its evidence stay private. The approved skill can be kept in a private repository the developer owns. Evidence, drafts, and reports stay on the machine that ran the analysis.
- The repositories the skill is learned from can differ from the ones that use it.
- Correctness, security, and the project's own requirements come first.
- A copied skill is never trusted or turned on automatically.
- **Until #1513 notices changed skills, these steps stand in for it:**
  1. The developer approves the exact text before it's used, and approves each intended revision.
  2. The skill sits in a private folder that holds nothing else.
  3. A separate approved copy of that whole folder is kept somewhere else.
  4. The two folders are checked before each evaluation session, as shown below. The session starts only if the check succeeds.
- The maintainer accepts that a change made during a session could go unnoticed.

`developer-confirms-profile-guidance` binds this work: nothing enters the skill until the developer confirms its exact text.

The approved folder is made from the approved text, and the private folder is copied from it (using `cp -r`), never the other way. After a revision, both are deleted and made again.

**The check before each session** confirms that the folders are separate copies with the same content:

```bash
test ! <approved folder> -ef <private folder> &&
test -z "$(find <approved folder> <private folder> \( -type l -o -type f -links +1 \))" &&
diff -r --no-dereference <approved folder> <private folder> && echo "OK to start"
```

The first line fails if both paths lead to the same folder. The second fails if either folder is a link, or holds a symbolic or hard link. The third fails if any file differs, is missing, or was added. Start the session only if the command prints `OK to start`, which means every line succeeded. The evaluation uses the same check. It replaced a plain `diff -r`, which follows links and can miss a private copy that points at the approved one.

- Verified: with the maintainer's own settings, agents followed a made-up skill in 3 of 3 runs (2026-12-31).
- Verified: #1505's baseline ended on 2026-12-31, before any personal coding skill was in use.

## Acceptance criteria

- [ ] The developer can get the analysis skill and run it by following its guide. Verified by #1305's run.
- [ ] They can confirm, change, reject, or defer each inferred preference. A guess about how they think is marked as a guess, and anything they don't answer isn't saved. Verified by #1438's runs on made-up history and by #1305's run.
- [ ] The approved preferences produce a standard `SKILL.md`, saved only after the developer approves its exact text. Verified by checking the file against the Agent Skills format.
- [ ] They can copy the skill to another machine by hand and use it there. Verified by one copy.
- [x] They can invoke it in a project they choose with what Claude Code already has, with their normal settings. Verified by the dry run.
- [ ] The agent follows the approved preferences, and the project's rules win where the two conflict. Verified by the evaluation's trials and one session in the chosen project.
- [x] They can run a session without the skill, and another project isn't affected. Verified by the dry run.
- [ ] No skill text, evidence, or path appears in this repository, the project that uses the skill, the spec folder, or the state folder. Verified by searching them after the dry run and after the first real session.

### What's left

**This issue is waiting for #1305 to produce the approved skill.** [The guide](https://github.com/aamarin/wfctl/blob/main/history_analysis/README.md#give-your-personal-coding-skill-to-a-coding-agent) for using it merged in #1531. We tried its steps with a made-up skill, and nobody has used a real one yet. Six criteria are left, in this order:

| Criterion | What will show it | Depends on | Owner |
| --- | --- | --- | --- |
| Run the analysis by following its guide | The first run, and the maintainer's comparison of its steps with the guide | The maintainer's authorization of the run. #1305 recommends finishing #1529 first, and the maintainer hasn't decided that yet | #1305 |
| Confirm, change, reject, or defer each preference | The same run | The analysis | #1305 |
| A standard `SKILL.md`, saved after its exact text is approved | The same run | The confirmed preferences | #1305 |
| Copy the skill to another machine and use it there | One copy | The approved skill, and a private repository to copy it through | #1504 |
| The agent follows the preferences, and the project's rules win | One session in the chosen project | The copy, and the maintainer's authorization to turn on the real skill | #1504 |
| Nothing private is left behind | A search after that session | The session | #1504 |

Once #1305 reports an approved skill, and the maintainer authorizes using it:

1. On the machine with the project, get the skill from the private repository, and read its `SKILL.md` again.
2. Follow [the guide](https://github.com/aamarin/wfctl/blob/main/history_analysis/README.md#give-your-personal-coding-skill-to-a-coding-agent) to make the two copies, check them, and start a session with the skill.
3. Give the agent a normal task from that project where at least one preference applies. The maintainer says whether the result follows it.
4. Check that the agent still followed the project's own rules, above all where a preference conflicts with one. If nothing in the task conflicts, the report says so.
5. Run the check again after the session. Then search this repository, the project, the spec folder, and the state folder for the skill's text and paths.

If the developer confirms no preference, there's no skill to use, and this issue waits for another run.

**Limits we're leaving as they are.** Nobody has tried the copy to another machine. The check can't notice a change made during a session, which #1513 covers. The manual steps change again only for a material privacy, security, or functional problem.

The original criteria that moved:

| Original criterion | Now in |
| --- | --- |
| One command starts the flow with no clone of this repository | #1517 |
| No history is read before the developer agrees, inside that command | #1517 |
| Progress is shown while commits are read | #1517 |
| Turning the skill on for one project doesn't affect another project or another user | #1513 |
| The dates a project turned the skill on or off can be read later | #1513 |
| The guidance arrives at the steps where it applies, including after a compaction | #1442 |

## References

- #1302: the parent epic, with its privacy rules.
- #1438 and #1371: the analysis skill, and the rules for what counts as evidence.
- #1305: the first run on real history.

## Changes since filing

2026-12-31: the maintainer renamed the profile to a personal coding skill, dropped the separate concept, allowed the approved skill in a private repository, and accepted loading it for the whole session in the first evaluation. #1513 covers installing it from a private repository ([comment](https://github.com/aamarin/wfctl/issues/1504#issuecomment-8260726643)).

2026-12-31: after a reassessment, the proposal is an ordinary skill that the developer invokes by hand in the first evaluation. Both proposed records are withdrawn. The maintainer hasn't accepted this yet, and no acceptance criterion changed ([comment](https://github.com/aamarin/wfctl/issues/1504#issuecomment-8261839993)).

2026-12-31: the maintainer accepted the evaluation, approved the steps that stand in for a change check, and narrowed this issue to the first usable version. Six criteria moved to the issues in the table above, and measuring the benefit moved to #1518 ([comment](https://github.com/aamarin/wfctl/issues/1504#issuecomment-8262871943)).

2026-12-31: the maintainer named PFMS as the project for the dry run and the first use. Turning on the real skill there still needs its own yes ([comment](https://github.com/aamarin/wfctl/issues/1504#issuecomment-8264725024)).

2026-12-31: the maintainer picked wfctl itself for the first dry run with a made-up skill, and asked for a stronger check of the two folders before it. The check now also finds links between them. No acceptance criterion changed.

2027-01-01: the links now point at the evaluation and the drawing in #1531, which use the stronger check. No requirement, criterion, or limit changed.

2027-01-01: #1531 merged, and the two criteria that the dry run verifies are checked. The maintainer made using the real skill the priority, and "What's left" now lists each remaining criterion with its dependency and owner. No requirement, criterion, or limit changed.

