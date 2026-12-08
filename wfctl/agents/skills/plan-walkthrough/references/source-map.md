# Source Map

This skill is a synthesis. No upstream source text or skill directory is
vendored here.

## Dice: The Hidden Cost of Vibe Coding

Source:
https://www.dice.com/career-advice/the-hidden-cost-of-vibe-coding-what-junior-developers-stop-learning

Ideas carried forward:
- AI can remove productive learning friction while still producing plausible code.
- Owning code means explaining the change, its rationale, its assumptions, its
  edge cases, and its failure behavior.
- Passing tests does not replace understanding the requirement and the system.
- Debugging, architecture reasoning, requirements interpretation, and judgment
  are skills worth keeping.

## Anthropic: How AI Is Transforming Work at Anthropic

Source:
https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic

Ideas carried forward:
- AI can shift engineers from writing code toward reviewing and supervising it.
- Safe supervision still depends on experienced engineering judgment.
- Plausible generated solutions can be clever while still carrying hidden risk.

## Anthropic: Agentic Coding and Persistent Returns to Expertise

Source:
https://www.anthropic.com/research/claude-code-expertise

Ideas carried forward:
- Expertise stays visible in framing, verification, and correction.
- The skill therefore stresses precise questions, explicit evidence, and
  correcting unsupported assumptions.

## gstack

Source:
https://github.com/garrytan/gstack

Ideas carried forward conceptually:
- Ask one forcing question at a time.
- Push vague answers rather than accepting a fluent first response.
- Skip questions the available context already answers.
- Challenge the strongest important claim, not a weak strawman.

No gstack runtime, telemetry, prompts, or source files are copied into this
skill.

## BMad Method

Source:
https://github.com/bmad-code-org/BMAD-METHOD

Ideas carried forward conceptually:
- Structured elicitation can draw on first-principles reasoning, Socratic
  questioning, assumption audits, pre-mortems, failure analysis, and boundary
  sweeps.
- Refinement should be explicit rather than silently rewriting the person's
  work.

No BMad runtime or catalog is copied into this skill.

## GitHub Spec Kit

Source:
https://github.com/github/spec-kit

Relationship:
- Clarification asks what is ambiguous or underspecified.
- Cross-artifact analysis checks consistency across the artifacts produced.
- The plan walkthrough has a different role: it asks the plan owner to explain
  the consequential reasoning in their own plan or change.

## Sources for the proposed question standard

The four sources below back the question standard proposed in wfctl issue
#1041. The skill doesn't use its
question moves yet. Each entry lists what the proposal would carry forward
if it's adopted.

## Tawfik et al.: Role of Questions in Inquiry-Based Instruction

Source:
https://doi.org/10.1007/s11423-020-09738-9
(Tawfik, Graesser, Gatewood, and Gishbaugher, ETR&D 68, 2020)

Sections read: the full text, chiefly the question taxonomy in Tables 2 - 4.

Ideas proposed:
- The eight deep question categories describe the reasoning a question asks
  for. They sit beside the 11 lenses, which name the subject.
- The expectation category, why an expected event didn't occur, is the shape
  of a bug report, and no lens asked it before.

Rejected:
- Using question depth to gauge a person's level of understanding. The
  walkthrough doesn't assess people.

Limits:
- The authors call the taxonomy "not adequately articulated and validated"
  and propose it as theory. It's mostly about questions learners ask, not
  questions asked of them.

## Shen and Tamkin: How AI Impacts Skill Formation

Source:
https://arxiv.org/abs/2601.20245 (v1 and v3)
https://www.anthropic.com/research/AI-assistance-coding-skills (the post)

Sections read: the post in full, and §1.1, §4.2, §4.3, and §5.2.2 of the
paper verbatim. The rest of the paper was read only as a summary.

Ideas proposed:
- Debugging is a question move of its own, since the post reports debugging
  questions showed the largest gap.
- The agent doesn't diagnose for the person on the first attempt. Using AI
  to debug rather than to understand was among the low-scoring patterns.

Rejected:
- Any claim that the walkthrough builds skill. The study doesn't test it.

Limits:
- 52 mostly junior developers, measured right after one task. The
  interaction-pattern analysis is correlational, with clusters of 2 - 7
  people.
- The AI group scored 4.15 of 27 points lower (§5.2.2). v1 and the post call
  that 17%, and the post gives 50% against 67%. v3 corrects it to 15.4%.
  Quote v3.

## Foundation for Critical Thinking: The Role of Socratic Questioning

Source:
https://www.criticalthinking.org/pages/the-role-of-socratic-questioning-in-thinking-teaching-learning/522

Sections read: the full page, chiefly "The Spirit and Principles of Socratic
Questioning".

Ideas proposed:
- Questioning assumptions, implications, information, and point of view
  becomes the challenge move.
- An assertion is the starting point for the next question.

Rejected:
- "Respond to all answers with a further question." Unbounded follow-up
  turns a walkthrough into an interrogation. A follow-up goes to an answer
  that left a gap, within the two-push limit, or is a single transfer when
  a grounded answer leaves a variation the risk depends on untested.
- A question about the question itself, which turns the walkthrough toward
  the method and away from the change.

Limits:
- The page is adapted from a high school teaching handbook and is guidance,
  not a study.

## Zeller: The Debugging Book, Introduction to Debugging

Source:
https://www.debuggingbook.org/html/Intro_Debugging.html

Sections read: the chapter up to "Refuting a Hypothesis", chiefly "The
Scientific Method" and "Refining a Hypothesis".

Ideas proposed:
- The diagnose move asks for a hypothesis, the observation it predicts, and
  the first check that tells two causes apart.

Rejected:
- Running the full debugging loop inside a walkthrough. The question asks
  for the first hypothesis and check, not a fix.

Limits:
- A textbook chapter on debugging practice, not a study of learning.

## Provenance policy

Treat these sources as conceptual inspiration only. If a later version copies
substantial wording, structure, or source files from an upstream project, add
the license attribution and notices that project's license and this
repository's vendoring policy require.
