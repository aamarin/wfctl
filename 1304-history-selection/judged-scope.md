Research how to collect a developer's authorized evidence across projects

## Goal

The maintainer has a reviewed, reusable method for collecting evidence of a developer's mental models, problem-solving approaches, and engineering judgment from every project that developer authorizes. It says which sources to read, what each permission allows, who made each choice, and how a preference traces back to its evidence.

## Context

Parent epic #1302. A developer's judgment shows up across many projects, not only in the repository where wfctl is running. Some of those projects are personal, some belong to an employer, and some were written with an agent.

Two kinds of evidence answer different questions:

1. **Code the developer wrote themselves** shows their coding practices. It's strongest when the same choice appears in projects with different rules.
2. **AI-assisted projects and session transcripts** show corrections, reasoning, preferences, and rejected alternatives.

Neither can be taken at face value. An agent can commit through the developer's account, so commit authorship doesn't prove that a person wrote the code. Code a person did write may still follow an employer's standard, a project's convention, or a framework's requirement.

## Visualization

| Class | What puts a change there | What it can support |
| --- | --- | --- |
| Human-authored | The developer confirms that specific decision, alone or in a group where each one has its own answer | Coding practices |
| AI-assisted | A coauthor line, a bot account, a matching transcript, or the developer's statement | Corrections, reasons, and rejected alternatives. Accepted output is never a preference |
| Unknown | Everything else, including a commit with only the developer's name on it, even inside a period they've confirmed | Nothing, until the developer confirms that decision |

## Scope

This issue asks for research and a recommendation. It doesn't approve code changes, new issues, or reading anyone's history.

It covers:

1. **Sources.** Define how a developer lists their evidence sources, independently of the repository where wfctl runs. A source is a local repository, an authorized remote repository, a review host, or a transcript folder. Each one is read-only and has its own repositories, branches, authors, and date range.
2. **Permissions.** Define four separate permissions for each source, none granted by default:

   | Permission | What it allows |
   | --- | --- |
   | Access | Read the source on this machine |
   | Model analysis | Send its content to a named model |
   | Storage | Keep copies or excerpts, where, and for how long |
   | Publication | Share anything derived from it. Personal information, private discussions, and proprietary material are never published |

3. **Classification.** Test the three classes above on synthetic examples. #1305 measures how much of a real history stays unknown.
4. **Whose choice it was.** Propose how to tell a personal preference from an employer standard, a project convention, a framework requirement, or a historical constraint.
5. **Traceability.** Define what links a preference to its evidence, and what happens to the preference when its evidence is deleted or its permission is withdrawn.
6. **Separation.** Define when professional and personal evidence stay apart, and whether a preference learned from one can be used in the other.
7. **Copies of one decision.** Say when a cherry-pick, backport, or fixup counts as the same decision.
8. **What each source can show.** Say which evidence supports a claim about how the developer models a domain, decomposes a problem, or assigns responsibilities, and which shows only a cosmetic convention. Naming, vocabulary, and structure can be evidence of either.

It doesn't cover designing or building a collector or any other shared infrastructure, inferring preferences (#1305), or writing evaluation tasks (#1306).

Depends on nothing, and can run in parallel with #1306 and #1307, since it reads no history. #1305 waits on this method and on #1371, which corrects the procedure before any real history is read.

## Relationship with #1043

#1043 is researching private session reflections, which are short records of a developer's questions, corrections, and decisions. In the future, they could capture the developer's reasons and rejected alternatives while they still have them in mind, so less would have to be reconstructed from history.

They would only help from the day they start. An agent's reflection is also the agent's account, so it would need the developer's own words or their confirmation to count. This is an observation. It adds no work to either issue, and neither one waits on the other.

## Starting point for telling preferences from constraints

We found no validated method. These are the signs to test:

| Where the choice came from | Sign to look for |
| --- | --- |
| Employer standard | A written guide or linter rule, or the same choice across teams. It's absent from the developer's personal projects |
| Project convention | Others in the project made the same choice in the same period |
| Framework requirement | The framework's documentation or scaffolding calls for it, and no workable alternative existed |
| Historical constraint | The pattern was already there, or the language version or dependency at the time ruled out the alternative |
| Reviewer request | The change followed a review comment |
| Personal preference | None of the above, a real alternative existed, and the choice repeats across projects with different rules |

When the signs disagree or are missing, the answer is unknown, and #1305 can ask the developer.

## Decisions and constraints

- **Verified** with the maintainer on 2026-12-22. This issue is research-only. No implementation or historical analysis starts from it. Each needs its own approval.
- **Verified** with the maintainer on 2026-12-22. Historical analysis is an independent research objective, so no result in #1308 cancels it.
- **Verified** with the maintainer on 2026-12-22. Commit authorship isn't treated as proof of human authorship.
- **Verified** with the maintainer on 2026-12-22. The rules for reading history are:
  1. Once history analysis is approved in #1305, public repositories the developer owns need no approval of their own.
  2. Private personal repositories need the developer's explicit approval.
  3. Employer-owned repositories need explicit approval each time, and must comply with company policies.
  4. Personal information, private discussions, and proprietary material are never published.
- The developer's permission doesn't replace the employer's. For an employer-owned source, the developer confirms that company policy allows the access and the model analysis.
- The list of sources can itself be private, since it may name an employer's repositories. It stays out of every repository and synced folder, and so does the evidence.
- Transcripts can hold credentials and other people's words, so they need explicit authorization even for a public repository.
- **Verified** with the maintainer on 2026-12-22. The research method is accepted, including the four permissions and the separation of professional and personal evidence. How well it works on a real history is still inconclusive.
- **Verified** with the maintainer on 2026-12-22. A historical decision counts as human-authored only when the developer confirms that decision. Confirming a period, such as "I used no AI tools here before March 2024", shows which decisions to ask about first and proves nothing about who wrote them.
- **Verified** with the maintainer on 2026-12-22. Related decisions can be confirmed as a group. The answer covers only the decisions on a list the developer was shown, where each one is individually identifiable and can be confirmed, rejected, or left unknown on its own. A decision without an answer stays unknown, and one with conflicting answers doesn't count until the developer resolves the conflict.
- **Verified** with the maintainer on 2026-12-22. #1305's effort limit doesn't change. If confirmation is too expensive, the report says so, and the attribution rule stays as it is.
- **Verified** with the maintainer on 2026-12-22. Accepting the research doesn't approve the procedure for use. The report's step-by-step procedure is a draft with four open material problems, which #1371 resolves. #1305 reads no real history until then.
- **Assumed** that a developer can recognize their own past decisions well enough to confirm them one by one. If they can't, those decisions stay unknown, and #1305 may have too little evidence.
- Every example uses synthetic repositories and transcripts.
- **Effort limit:** one report, checked with synthetic examples, and about 30 minutes of the developer's time to review the permissions. Any test script is thrown away afterward.
- **Deliverable:** the method, a list of the architecture decisions a collector would need, and a recommendation on whether one is worth building. The decisions are listed, not designed.
- The amendment to `private-history-selection` on this issue's branch isn't approved, so nothing builds on it.

## Acceptance criteria

- [ ] The report defines a source list that works from any repository, with two local repositories, one remote, and one transcript folder. Verified by walking through a synthetic example from two different working folders and getting the same scope.
- [ ] Each of the four permissions can be granted or refused alone. Verified by a synthetic source that can be read but not sent to a model, and showing where the method stops.
- [ ] A commit with only the developer's name on it is classed as unknown until they confirm that decision, even inside a confirmed period. Verified with a synthetic commit that an agent made through the developer's account during a confirmed period.
- [ ] Every item in a synthetic scope lands in exactly one class, and unreadable or expired items are reported as gaps. Verified by reconciling the totals.
- [ ] The report gives a rule or an honest "unknown" for each origin in the table above. Verified with one synthetic example of each, reviewed by someone who didn't write the rule.
- [ ] A sample preference traces to its evidence and back, and the report says what happens when that evidence is withdrawn. Verified in both directions on the synthetic example.
- [ ] The report says how professional evidence stays apart from personal evidence, and names what needs an employer's answer. Verified by the maintainer's review.
- [ ] No real history was read. Verified by the report's list of inputs.

## References

- [SWE-chat](https://arxiv.org/pdf/2604.20779) found that users pushed back in 46% of turns across about 18,000 real sessions.
- [Suh et al.](https://arxiv.org/pdf/2411.04299) found that detecting AI-written code from its text doesn't work well.
- [Bogomolov et al.](https://arxiv.org/pdf/2001.11593) found that a model identifying authors had learned much of the context rather than the person.
- [Mining Software Repositories for Accurate Authorship](https://ftp.cs.wisc.edu/paradyn/papers/Meng13Authorship.pdf) explains the limits of last-editor attribution.

## Changes since filing

2026-12-22: this issue is now research-only, and it designs no shared infrastructure. Its sources can span many projects, with four separate permissions and three evidence classes. It no longer reserves tasks for evaluation, since #1306 writes new ones, and the criteria about a planted answer and a built report moved to the later collector issue ([what changed and why](https://github.com/aamarin/wfctl/issues/1304#issuecomment-7936199279)).

2026-12-22: the maintainer accepted the method. Confirming a repository and date range no longer counts as proof of human authorship, so each decision needs its own confirmation, alone or in a group. The assumption about confirming whole periods was replaced, the acceptance criterion for unknown commits was tightened, and the relationship with #1043 was added ([what changed and why](https://github.com/aamarin/wfctl/issues/1304#issuecomment-7936882906)).

2026-12-22: the estimate of how much history stays unknown moved to #1305, which already has a criterion for it, since this issue reads no real history. The rules for confirming a group of decisions were made explicit. No acceptance criterion changed ([what changed and why](https://github.com/aamarin/wfctl/issues/1304#issuecomment-7938582215)).

2026-12-22: the maintainer accepted this issue's research and left its procedure as a draft that isn't approved for use. #1371 corrects the four open problems and blocks #1305. No acceptance criterion changed (#1371).
