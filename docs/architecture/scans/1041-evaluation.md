# Evaluation scan for #1041

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It proposes a standard for the questions the plan and change walkthroughs ask, so the questions help a developer explain, predict, and troubleshoot the work. The same standard has to serve an unattended plan review, where an agent investigates the questions against the repository and no person answers them. The coverage rows below come from the issue's five deliverables and the maintainer's bar for this branch, which asks for the five methods to be marked adopt, adapt, or reject with a source, and for worked examples with follow-ups that depend on the answer, and they were written down before any source was read. A finding that proposes something names the alternative it was weighed against: finding 3 gives what each method rejects, and findings 2, 4, 5, 6, and 7 give the option their proposal replaces. Finding 9 lists edits that follow from those findings, so it names none of its own. Findings 1, 8, and 10 propose nothing, since they report sources, give examples, or name open questions.

Nothing here changes how a skill behaves. The question moves, the follow-up rules, and the reference edits in finding 9 are proposals for the maintainer to accept, change, or reject, and editing `plan-walkthrough` is a separate decision under #1037. The one file this branch changes in the skill is its source map, which the maintainer asked this branch to extend (finding 9, item 6).

## Session 2026-12-08

- Verdict: inconclusive
- Verdict scope: the proposed standard and its examples are usable as the starting point for a pilot, but the method isn't validated. Every cited source has now been read, and rows A - H are resolved. Row I defers validation to package D of #1037, so this evaluation can merge without closing #1041 or presenting the method as validated.
- Scope: the `plan-walkthrough` skill and its five references, the `plan-review` skill and its rubric, the #871 failure-pattern families, #680's scenario lens, and the sources #1041 and #1037 cite.
- Ran against: `plan-walkthrough` and `plan-review` as shipped on `main` at `c7a07390`; Tawfik et al. (2020) in full; v1 and v3 of Shen and Tamkin's paper behind the Anthropic study in part; one Foundation for Critical Thinking article; the Debugging Book's introduction; and, from copies the maintainer provided, Chi et al. (1989), Sillito's 2006 thesis, Bass et al. 3rd ed. ch. 4, the ATAM report and the chapter on it in Clements et al., Graesser and Person (1994), Paul and Elder's guide, and Ambrose et al. (2010). Finding 1 says what each establishes.
- Detail: this branch ran no pipeline step, so everything the evaluation established is in this file.

**The 11 lenses already say what to ask about. What the walkthrough lacks is a choice of what kind of reasoning a question asks for, and a rule for what to ask next given the answer.** Five of the eight question patterns the issue proposes restate a lens under another name, so adopting them as a second catalog would give the agent two lists to reconcile. The proposal keeps the lenses as the subject of a question and adds six question moves: explain, trace, predict, challenge, diagnose, and transfer. A question pairs one lens with one move, names a concrete decision or behavior, and gives a scenario when the move needs one. The answer classes the skill already uses then pick the follow-up.

All five methods the issue asks about are adopted or adapted, each with a source read here. Reading the primary sources corrected three earlier claims: Chi's study grouped learners by problem-solving success, not by explanation quality; Sillito's question categories aren't an order to ask in; and Bass et al.'s scenarios come from a different chapter than first cited. Finding 1 lists each correction.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Sources: original text read, section and limits recorded, what each says kept apart from what wfctl borrows | Resolved: all eleven sources read, Shen and Tamkin and Zeller in part, and two in a different edition or version than first cited (finding 1) |
| B | The published question taxonomy and Socratic questioning mapped to the 11 lenses, with what is missing or redundant | Resolved (finding 2) |
| C | Self-explanation, Socratic questioning, prediction and tracing, debugging, and transfer, each marked adopt, adapt, or reject with its source | Resolved: every verdict rests on a source read here, and the change-mode ordering is dropped (finding 3) |
| D | Question templates, where each applies, and follow-up rules that depend on the answer | Resolved (findings 4 and 5) |
| E | Selection and stopping guidance that avoids repeating other skills and keeps attended comprehension checks | Resolved (finding 6) |
| F | Attended and unattended use compared with the walkthrough and plan-review contracts, the three-round budget kept as a budget, and no human-only evidence satisfied by an agent | Resolved: the three-round ceiling is plan review's budget, and the investigation spends from it rather than running a loop of its own (finding 7) |
| G | Worked examples from a plan walkthrough and a change walkthrough, each with follow-ups that depend on the answer, covering tracing, predicting state, evaluating evidence, diagnosing a failure, and transfer | Resolved (finding 8) |
| H | Proposed updates to the skill's references, with the diagrams kept beside the method | Resolved as a proposal (finding 9) |
| I | Validation on representative wfctl and PFMS walkthroughs, with yield and cost coordinated with #1038 | Deferred: no walkthrough ran with the standard; this is package D of #1037 (finding 10) |

### Findings

#### 1. All eleven sources were read, and three earlier claims didn't hold

The table separates what each source says, as read, from what this evaluation borrows. Five sources were first unavailable and two were seen only through a publisher page, and the maintainer provided copies of all seven. Two of those copies are a different version than first cited: Sillito's PhD thesis rather than the 2008 journal paper on the same study, and the 3rd edition of Bass et al. rather than the 4th. The rows cite what was read.

| Source | What was read | What it says, as read | What wfctl borrows |
| --- | --- | --- | --- |
| Tawfik, Graesser, Gatewood, and Gishbaugher, ["Role of questions in inquiry-based instruction"](https://doi.org/10.1007/s11423-020-09738-9), ETR&D 68, 2020 | Full text | A three-tier taxonomy of 16 question categories: shallow (verification, disjunctive, concept completion), testing (example, feature specification, quantification, definition, comparison), and deep (interpretation, causal antecedent, causal consequence, goal orientation, instrumental/procedural, enablement, expectation, judgmental), in Tables 2 - 4. Deep questions "focus on interactions across the variables" and the answer "goes beyond the words in the question and immediate context". The authors call the taxonomy "not adequately articulated and validated" and propose it as theory. It is mostly about questions learners generate, and it suggests using a learner's questions to gauge their level of understanding. | The eight deep categories, as the reasoning each move asks for (finding 2). Not the use of question depth to gauge a person's level, which #1037 rules out as personnel assessment. |
| Shen and Tamkin, ["How AI Impacts Skill Formation"](https://arxiv.org/abs/2601.20245), arXiv 2601.20245 v1 and v3, and Anthropic's [post on it](https://www.anthropic.com/research/AI-assistance-coding-skills) (January 29, 2026) | The post in full; the first ~40% of v1 and v3 verbatim and the rest as a summary | A randomized trial with 52 mostly junior developers, 26 per group, learning the Trio library with or without an AI assistant (§4.3). The quiz had 27 points and covered debugging, code reading, and conceptual questions (§4.2). The AI group scored 4.15 points lower, with d = 0.738 and p = 0.010 (§5.2.2). v1 called that a 17% difference, and the post gives it as 17% lower and as 50% against 67%. v3, posted on November 23, 2026 with the note "Corrected numerical issues", gives 15.4%, which matches 4.15 of 27. The point gap, d, and p are the same in both versions. The post says debugging showed the largest gap; the paper says so in the part read only as a summary. Three interaction patterns scored high: conceptual inquiry, generation then comprehension, and hybrid code-explanation. Three scored low, including "iterative AI debugging", where the person used AI to debug rather than to understand. The authors call the pattern analysis correlational, with clusters of 2 - 7 people, measured right after the task. | Debugging as a move of its own (finding 3), and the rule that the agent doesn't diagnose for the person on the first attempt. Not a claim that the walkthrough builds skill, which the study doesn't test. |
| Foundation for Critical Thinking, ["The Role of Socratic Questioning in Thinking, Teaching, and Learning"](https://www.criticalthinking.org/pages/the-role-of-socratic-questioning-in-thinking-teaching-learning/522) (adapted from *Critical Thinking Handbook: High School*) | Full text | Questions organized around the elements of thought: purpose, question, information, inferences, concepts, assumptions, implications and consequences, and point of view. It tells the questioner to "respond to all answers with a further question" and to "treat all assertions as a connecting point to further thoughts". | Questioning assumptions, implications, information, and point of view, as the challenge move (finding 3). Not the rule to answer every answer with another question. |
| Zeller, *The Debugging Book*, ["Introduction to Debugging"](https://www.debuggingbook.org/html/Intro_Debugging.html) | First ~57% verbatim | A scientific method for debugging: formulate a question, invent a hypothesis, derive a prediction, test it in an experiment, and repeat. "Debugging is a game of falsifying assumptions." | The hypothesis and prediction steps, as the diagnose move. |
| Bass, Clements, and Kazman, *Software Architecture in Practice*, 3rd ed., ch. 4, "Understanding Quality Attributes" | §4.4 - §4.6 and the chapter list | §4.4 (pp. 68 - 69) specifies a quality attribute requirement as a six-part scenario: source of stimulus, stimulus, environment, artifact, response, and response measure. It notes "it is common to omit one or more of these six parts". Chapters 5 - 11 each give a general scenario and a design checklist for one attribute. The 3rd edition has no tactics-based questionnaires, so the earlier claim about them, taken from the 4th edition's table of contents, is dropped. | Four of the six parts (stimulus, environment, artifact, and response) as the frame for a predict or trace question (finding 4). The book uses scenarios to specify requirements; using them to frame a question is this evaluation's adaptation. |
| Kazman, Klein, and Clements, *ATAM: Method for Architecture Evaluation*, CMU/SEI-2000-TR-004, 2000; and Clements, Kazman, and Klein, [*Evaluating Software Architectures*](https://www.sei.cmu.edu/library/evaluating-software-architectures-methods-and-case-studies/), 2002, ch. 2 | The report's §7 and the book's ch. 2 | The analysis identifies risks, non-risks, sensitivity points, and tradeoff points (report §7.1 - §7.2). A sensitivity point is "a property of one or more components (and/or component relationships) that is critical for achieving a particular quality attribute response", and sensitivity points "tell a designer or analyst where to focus attention". | Sensitivity points as a reason to pick a decision to ask about (finding 6). Not the evaluation ceremony, which #1041 already rules out. |
| Graesser and Person, ["Question Asking During Tutoring"](https://doi.org/10.3102/00028312031001104), AERJ 31(1), 1994, pp. 104 - 137 | Full text | "Student achievement was positively correlated with the quality of student questions after students had some experience with tutoring, but the frequency of questions was not correlated with achievement" (abstract). Table 5 shows the number of questions correlating negatively with exam scores in the first half of tutoring (r = -.56) and the share of deep-reasoning questions correlating positively only in the second. The data is correlational, from one college research methods course. | Nothing directly, since it's about questions students ask. It's consistent with judging questions by quality rather than count (finding 6). |
| Sillito, "Asking and Answering Questions During a Programming Change Task", PhD thesis, University of British Columbia, 2006 (the study behind Sillito, Murphy, and De Volder, [IEEE TSE 34(4), 2008](https://doi.org/10.1109/TSE.2008.26), which wasn't read) | Full text | 44 kinds of questions in four categories, by how much of the code a question needs (§5.1, pp. 50 - 51): finding focus points, building on those points, understanding a subgraph, and questions over groups of subgraphs. The thesis says "the order in which we present the categories is not representative of how the questions were necessarily asked", and its participants "often jumped around between various activities". 9 graduate students and 16 industrial programmers, observed on Java code. | The four categories as a check that a change walkthrough doesn't stay at the first one (finding 3). Not an order to ask in, which the thesis rules out. |
| Chi, Bassok, Lewis, Reimann, and Glaser, ["Self-Explanations: How Students Study and Use Examples in Learning to Solve Problems"](https://doi.org/10.1207/s15516709cog1302_1), *Cognitive Science* 13, 1989, pp. 145 - 182 | Full text | Students studied worked mechanics examples from a textbook and thought aloud. They were grouped "post hoc on the basis of their problem-solving successes" (p. 158), four Good and four Poor, and the Good students produced more explanations and related them to principles. The isomorphic test problems varied one feature of an example, such as changed gravity or a changed force direction, and the chapter problems were harder ones in the same subject. The authors contrast explanations students produce themselves with elaborations supplied to them, which "generally does *not* facilitate problem solving" (p. 176). The result is correlational, with eight students. | The person explaining a mechanism and its principle, then a variation in one dimension (finding 3). Not grading people by their explanations. |

Paul and Elder's *Thinker's Guide to the Art of Socratic Questioning* (2006) has no six-part list of Socratic question types. Its "Further Questions for Socratic Dialogue" gives nine kinds: clarification, purpose, assumptions, information and evidence, viewpoints, implications and consequences, the question, concepts, and inferences. That's the elements of thought plus clarification, which finding 2 already maps. The copy of *How Learning Works* provided is the first edition (Ambrose, Bridges, DiPietro, Lovett, and Norman, 2010), not the 2023 second edition first cited. Its chapter 7, on how students become self-directed learners, bears on help after a recorded gap, which is package B's to design.

#1037 quotes the post's 50% against 67%. Those figures match v1 of the paper, and v3 corrected the percentage, so #1037 now gives the point gap from v3.

Three claims taken earlier from #1037's and #1041's descriptions didn't hold once the sources were read. Chi's study didn't group learners by explanation quality. Sillito's categories aren't an order to ask in, so finding 3 drops the change-mode ordering it had drawn from them. And Bass et al.'s scenarios are in chapter 4 of the 3rd edition, which has no tactics-based questionnaires.

#### 2. The taxonomy maps onto the lenses, and only "expectation" has no home

Tawfik's 16 categories describe the reasoning a question asks for. The 11 lenses describe the engineering subject the question is about. The two don't compete, since every deep category except expectation lands on one or more lenses:

| Category | Lenses it already serves | Move (finding 4) |
| --- | --- | --- |
| Goal orientation: why did an agent take this action | 2 Intent, 3 Rationale | Explain |
| Causal antecedent: what led to this state | 1 Comprehension, 6 State | Explain, Diagnose |
| Instrumental/procedural: how is the goal reached | 1 Comprehension, 6 State | Trace |
| Causal consequence: what if X occurs, or doesn't | 7 Failure, 9 Edge cases, 10 Change impact | Predict |
| Enablement: what resource lets this work | 4 Assumptions, 5 Boundaries | Challenge |
| Interpretation: what can be inferred from this data | 8 Evidence | Challenge |
| Judgmental: what value does this idea have | 3 Rationale, 11 Scope | Explain (explain, don't reopen) |
| Expectation: why didn't the expected event occur | none | Diagnose |

The table shows three things.

1. **Expectation is the gap.** No lens asks why something the person expected didn't happen, which is the shape of a bug report. Lens 1's "if this breaks in production, where would you start" and lens 7's "what would you inspect first during an incident" are the nearest probes, and both ask where to look, not why the expectation failed. That gap is where the diagnose move comes from.
2. **The shallow and testing tiers are mostly redundant.** A verification, definition, or concept-completion question can be answered by reading the plan back, which `question-quality.md` already rules out as recitation. Two testing categories keep a role. Comparison sits under lens 3, since explaining a rejected alternative is a comparison. Quantification sits under lens 9, since a budget, a cap, or a count is often where the edge case is.
3. **No category names ownership, state lifecycle, or scope as a subject.** The table places lenses 5, 6, and 11 by the reasoning a question about them asks for, such as enablement for ownership. The subjects themselves are engineering ones the taxonomy doesn't name, which is why the lenses stay as the subject axis rather than being replaced by the taxonomy.

The issue's candidate table repeats this split from the other side. Of its eight patterns, five restate a lens: intent (lens 2), preconditions and assumptions (lens 4), alternatives and judgment (lens 3), evidence (lens 8), and relationships and ownership (lens 5). The other three, causal mechanism, consequences and counterexamples, and troubleshooting and transfer, ask for a kind of reasoning rather than a subject. Those three, split where they hold two moves, become the moves in finding 4.

The Socratic questioning article organizes its questions around eight elements of thought rather than question types. Seven of them land on a lens:

| Element of thought | Lenses | Move |
| --- | --- | --- |
| Purpose | 2 Intent | Explain |
| Information | 8 Evidence | Challenge |
| Inferences | 1 Comprehension, 8 Evidence | Challenge |
| Concepts | 1 Comprehension | Explain |
| Assumptions | 4 Assumptions | Challenge |
| Implications and consequences | 7 Failure, 10 Change impact | Predict |
| Point of view | 3 Rationale, 5 Boundaries | Explain |

The eighth, the question itself, has no lens, and we don't adopt it. A question about the walkthrough's own question turns the conversation toward the method and away from the change. Concepts get a narrower role than the article gives them, since `plan-walkthrough` already prefers a question that needs an operational explanation over one that can be answered with vocabulary, so a concept question is worth asking only when the term decides how the system behaves.

#### 3. All five methods are adopted or adapted, and each rejects one part

| Method | Verdict | What is kept | What is rejected, and why | Source |
| --- | --- | --- | --- | --- |
| Self-explanation | Adapt | The person explains the mechanism behind a decision and how it follows from the principle the design records give. After a grounded explanation, a new scenario can exercise it when a variation the decision's risk depends on is untested. The analogy fits closely: Chi's learners studied worked examples someone else wrote, and a developer reviewing an AI's plan or diff is in the same position. The explaining has to be the person's own, since Chi found supplied elaborations didn't help problem solving. | Grading people by their explanations. Chi grouped learners by problem-solving success and then compared their explanations, and a walkthrough doesn't grade the person. | Chi et al. 1989, pp. 158 and 176, read; Tawfik's causal antecedent and goal orientation categories, read |
| Socratic questioning | Adapt | Treat an assertion as the starting point for the next question, and question its assumptions, implications, information, and point of view. | "Respond to all answers with a further question." Unbounded follow-up turns a walkthrough into an interrogation, and conflicts with the two-push limit in `question-quality.md`. Here a follow-up goes to an answer that left a gap, or is a single transfer when a grounded answer leaves a variation the risk depends on untested (finding 5). | FCT article, read |
| Prediction and tracing | Adopt | The person states the outcome of a concrete scenario before looking it up, then checks it against the code, a test, or a record. Tracing follows one input step by step to its end state. Lens 1 and `question-quality.md` already ask for walkthroughs of an execution; what's new is the prediction made before the check, which is what separates understanding from reading the answer off the screen. | Predicting syntax or API trivia, which the skill already rules out. | Tawfik's causal consequence and instrumental/procedural categories, read; the scenario frame from Bass et al. 3rd ed. §4.4, read |
| Debugging | Adopt | Given a symptom, the person names a hypothesis, what they'd expect to observe if it held, and the first check that tells two causes apart. | The agent diagnosing for the person on the first attempt. In Shen and Tamkin's study, using AI to debug rather than to understand was among the low-scoring patterns, and debugging showed the largest gap. | Shen and Tamkin, read in part; Zeller, read in part |
| Transfer | Adapt | Near transfer: the same mechanism with one dimension of the scenario changed, such as a second pass through a loop, another agent host, a renamed branch, or a different config. Chi's isomorphic problems vary an example the same way, such as changed gravity or a changed force direction. The question asks what changes in the explanation and what doesn't. | Far transfer to an unrelated domain. A question about a problem the change doesn't touch stops being about the work and becomes a quiz. Chi's far transfer stayed in the same subject, as harder problems. | Chi et al. 1989, pp. 156 - 158, read; Tawfik on experts noticing "structures across analogous contexts", read |

Sillito's four categories describe how much of the code a question needs, from one starting point to groups of related code, and the thesis says they aren't an order developers follow. So we don't take an order to ask in from them. They still give change mode a check: a walkthrough whose questions all sit in the first category hasn't asked how the change fits the code around it. The categories add no move of their own.

#### 4. Six question moves sit beside the 11 lenses

A walkthrough question pairs one lens with one move. The lens says what part of the work the question is about, and the move says what reasoning the answer has to show. Each template is domain-neutral; the agent fills the brackets from the spec, the plan, the records, and in change mode the diff.

| Move | Template | Fits these lenses | Ask it when |
| --- | --- | --- | --- |
| Explain | What does [decision] make happen, and why does [mechanism] produce that result? | Any | Always available. Leads for a decision the person hasn't explained yet. |
| Trace | Take [concrete input or event] at [entry point]. Walk it to [end state], naming each component it passes and what that component decides. | 1, 5, 6 | The behavior crosses a boundary or more than one step. |
| Predict | Suppose [scenario]. Before you look, what does [component] report or store afterwards? Then find where that's decided. | 6, 7, 9, 10 | A failure path, a retry, a second pass, or a partial success is in play. |
| Challenge | What has to be true for [claim] to hold, what enforces it, and what does [evidence] not prove? | 4, 5, 8 | An answer or an artifact relies on an assumption or on evidence that may prove less than it seems. |
| Diagnose | [Expected behavior] didn't happen, and [observed symptom] did. What's your first hypothesis, and what would you check to confirm it or rule it out? | 1, 6, 7, 8 | The change has a failure mode a user or an operator would report as a symptom. |
| Transfer | Now [one dimension] changes: [variation]. What in your explanation still holds, and what changes? | Any | When a grounded answer covers the scenario asked but not a variation the decision's risk depends on, or as the opening question when a #871 family names the variation (P1, P8). |

A scenario names its parts when the move needs one, adapted from four of the six parts of a quality attribute scenario in Bass et al. (3rd ed. §4.4): the stimulus, or what triggers it; the environment, or what the system is doing at the time; the artifact, or what part of the system it reaches; and the response, or what the person expects to observe. Not every question needs all of them. A predict question needs the trigger and the state; a diagnose question needs the symptom.

The lens column is wider than finding 2's mapping on purpose. Finding 2 says which reasoning each lens already asks for, and this table says where each move is worth asking, such as tracing a value across the boundary lens 5 draws.

We didn't adopt the issue's eight patterns as the template set, because five of them restate a lens (finding 2) and would leave two catalogs to reconcile.

The diagram below keeps the issue's method and places the moves in it.

```mermaid
flowchart TD
    A["Spec, plan, records, diff"] --> B["Pick a consequential decision or behavior"]
    H["#871 families that match the change"] --> B
    B --> L["Lens: what the question is about"]
    L --> M["Move: explain, trace, predict, challenge, diagnose, or transfer"]
    M --> S["Concrete scenario, when the move needs one"]
    S --> Q{"Mode"}
    Q -->|Attended| P["Developer answers"]
    Q -->|Unattended| I["Agent investigates against evidence"]
    P --> C["Classify the answer"]
    I --> C
    C --> F["Follow-up by answer class (finding 5)"]
    F --> R["Record the outcome, or route the gap"]
```

#### 5. The answer class picks the follow-up

`plan-walkthrough` already classifies each answer as grounded, partial, asserted, contradicted, or unknown, and allows at most two pushes on one issue. The proposal keeps both and adds which follow-up each class gets:

| Answer | Follow-up | Example follow-up |
| --- | --- | --- |
| Grounded | Usually move on. Ask one transfer question when the answer doesn't yet reach a variation the decision's risk depends on. Its answer is classified like any other, and if it isn't grounded, the gap is recorded and the walkthrough moves on, with no second transfer. | "Now the branch is renamed between rounds. Does the count still hold?" |
| Partial | A trace question narrowed to the missing step, naming where the answer stopped. | "You said it's refused. What does wfctl read to get to four, and what lets the group run again?" |
| Asserted | A challenge question asking for the mechanism or where it's enforced. | "You said the cap stops it. Where is the count stored, and what could reset it?" |
| Contradicted | A predict question pointed at the artifact that disagrees, then a look at it. The follow-up never says the answer is wrong. | "Before you open the function that prints the ✓, what do you expect it to check? Now open it." |
| Unknown | A question about where to look, not about the answer. Then record the gap. | "Where would you look to find how many times a group has run on this branch?" |

The skill's current rule is "ask one focused follow-up" for a partial or asserted answer, and it doesn't say which follow-up. The table gives a default move for each answer class, not a required question. The agent still decides whether a follow-up is worth asking, from the gap the answer left, the risk of the decision, and what the person would learn from it. How deep to go by risk is #873's to define, so this table doesn't add a risk policy of its own. The table keeps the bounded pushes, so the two-push limit still holds for partial, asserted, and contradicted answers. A transfer after a grounded answer and the question after an unknown one are single follow-ups and don't count toward it.

The agent doesn't supply the answer during the first attempt, because that would hide the gap the question is there to find. A contradicted answer means the person's model and the artifact disagree, and either one may be the thing that's wrong. If the artifact is wrong, the disposition is `REVISION_REQUIRED` against the plan or the code, as `artifact-contract.md` already says.

```mermaid
flowchart TD
    Q["Question: lens + move"] --> A{"Answer class"}
    A -->|Grounded| G{"A variation the risk depends on is untested?"}
    G -->|Yes| T["Transfer: vary one dimension"]
    G -->|No| N["Next question"]
    A -->|Partial, asserted, or contradicted| K{"Two pushes already made?"}
    K -->|No| F["Push by class: trace the missing step, challenge the mechanism, or predict then open the artifact"]
    F --> A
    K -->|Yes| X["Record the gap and move on"]
    A -->|Unknown| D["Where would you look? Record the gap"]
    T --> TA{"Transfer answer grounded?"}
    TA -->|Yes| N
    TA -->|No| X
    D --> N
```

The walkthrough is there to help the developer understand and maintain the work, not only to find what they can't explain. So once a gap is recorded, the developer chooses what happens next. They can study the relevant material, ask for an explanation or guided help, and then try a different scenario on the same decision. The answers file records whether the understanding was shown on the first attempt or after help, so the two aren't mixed. The developer can stop at any point, and the outcome stays private and unscored. How the help works is package B's to design, and this evaluation only keeps room for it.

```mermaid
flowchart TD
    Q["Ask a consequential question"] --> A["Developer attempts an answer"]
    A --> U{"Understanding established?"}
    U -->|Yes| N["Record the outcome and continue"]
    U -->|No| G["Record the gap"]
    G --> H{"Developer wants help?"}
    H -->|Yes| S["Study, or a guided explanation"]
    S --> T["Try a different scenario"]
    T --> R["Record the outcome after help"]
    H -->|No| N
```

#### 6. What artifacts establish removes questions that reopen a decision, not questions that test understanding

`question-quality.md` says to skip a question when records, tests, or code already establish the answer and nothing contradicts them. That rule is right for whether the decision holds, and wrong for whether the person can explain it, as #1041 points out. The proposal splits it by move:

1. **Attended.** An established answer removes any question asking whether the decision is right, since that reopens an accepted decision. It doesn't remove questions that test the person's model of the decision, which covers every move. A challenge question still asks what has to be true for the decision to hold and what enforces it, and the accepted records stay the basis for the answer.
2. **Unattended.** An answer that reliable evidence establishes, and that nothing contradicts, removes the question. Before it skips, the agent compares what the plan or record says about existing behavior against the code and tests, since a mismatch between them is the finding the predict-and-check step in finding 7 is there to catch. Behavior the plan proposes is checked against the spec instead, because the code won't have it until implementation. That shows the plan matches the requirements, not that it can be built, so finding 7 adds a check of what the plan depends on. The agent records that it checked and cites the evidence.

In both modes, an accepted decision isn't reopened without a reason, and it can still be challenged when new evidence calls it into question. For example, the code may contradict the record, or a constraint may turn up that the record didn't consider. The agent investigates the evidence and can propose reconsidering the decision through the existing revision and approval process and #874's decision-authority work. It doesn't override the accepted direction itself. If a consequential ambiguity remains after it has investigated the evidence it can reach, it asks the maintainer, giving the trade-offs and a recommended approach.

Selection keeps the existing ranking in `plan-walkthrough` step 5 and adds two inputs:

1. **Sensitivity points.** A decision that is critical for a quality the plan depends on is worth a question even when it looks settled. ATAM calls such a property a sensitivity point and uses it to say "where to focus attention".
2. **The #871 families that match the change.** The walkthrough reads the family table, not the catalog's 111 defects, and asks about a family only when the change's area or trigger matches it. The families are #871's proposals, and #1037 lets a pattern become walkthrough guidance only after its cases are reviewed under #623, so this table waits on that review. Each family suggests a move:

| Family | Move | Template filled for the family |
| --- | --- | --- |
| P1. A check matches text and misses another way of writing it | Transfer | "The same [command] written another way: [quoted / wrapped / alias]. What does the check do?" |
| P2. Silence or a missing file reads as success | Predict | "The step is skipped, or [file] is missing. What does [command] report?" |
| P3. Presence or a count stands in for the condition | Challenge | "What does [file] existing prove, and what does it not prove?" |
| P4. Two components compute the same fact | Trace | "Trace [fact] through [component A] and [component B]. Where could they disagree?" |
| P5. A gate trusts input the gated actor controls | Challenge | "Who can change [input], and what stops them?" |
| P6. A fallback inherits another thing's state | Predict | "[Thing] has none of its own. What does the fallback return, and whose is it?" |
| P7. A shipped step can't be invoked by its agent | Trace | "Walk the agent from [next command] to the step running. What could refuse it?" |
| P8. A second host behaves like the first | Transfer | "The same flow on [other host or shell]. What changes?" |
| P9. Install leaves state across versions | Predict | "Run it twice, or after an upgrade. What's on disk?" |
| P10. A hand-edited value crashes code that promised not to | Predict | "[Value] has the wrong type. What happens?" |
| P11. Instructions contradict the environment | Trace | "Follow the instruction literally in [environment]. Where does it fail?" |

The walkthrough doesn't ask what other steps own. The plan review owns whether the plan covers the spec and agrees with the records, clarify owns ambiguity in the spec, analyze owns consistency across spec, plan, and tasks, and test planning owns which tests to write. A walkthrough question that exposes a defect in any of those goes to the step that owns it, as #1037's scope section says.

Condition 1 of `question-quality.md`'s selection rule keeps a question only when the answer could change the design, the implementation, the verification strategy, or the risk accepted. In attended mode, that leaves out a question about a settled decision even when the answer would show the person can't explain a mechanism the change depends on. The proposal adds that case to condition 1 for attended mode: a question also qualifies when its answer shows whether the person can explain a mechanism the change depends on. The question is about the mechanism, and the answer isn't used to grade the person (finding 3).

Stopping keeps `question-quality.md`'s four conditions, with two changes. First, in attended mode, "the material decisions are grounded" means the person's answers about them are grounded, not that the records establish them. Each material decision ends one of two ways: the person explains it in a grounded answer, or the walkthrough records a gap, with or without help after it. A recorded gap meets the stop condition, and the private answers file marks it unresolved, so a decision the records settle but the person can't yet explain isn't counted as understood. Second, there is no question count. The person can stop at any point. #1038 measures whether a smaller set of questions does as well, and the count waits for its results.

#### 7. Unattended use keeps the templates and changes who answers

The templates and the follow-up rules are the same in both modes. What changes is who answers, what counts as evidence, and where the result goes:

| | Attended walkthrough | Unattended investigation |
| --- | --- | --- |
| Who answers | The developer, in their own words | The agent, from the spec, records, code, and tests |
| Explain | The developer explains the mechanism | The agent looks for the artifact that states the mechanism. If none does, that's a Missing Information finding. The agent's own explanation isn't evidence, per `artifact-contract.md`. |
| Predict | The developer predicts, then checks | The agent predicts from the plan, then checks the code or tests for existing behavior and the spec for proposed behavior. A mismatch is a finding. Where the plan relies on an existing mechanism, an external contract, or an assumption, the agent also checks that dependency against evidence. |
| Diagnose | The developer names a hypothesis and a check | The agent checks whether the plan names what would tell two causes apart. If not, that's a Risk / Failure Mode finding. |
| Transfer | One variation after a grounded answer | The scenario with one dimension varied, as #680 proposes for a second pass through a loop |
| Skip rule | Finding 6, item 1 | Finding 6, item 2 |
| Budget | No rounds; the person stops when they choose | The bounded plan-review budget #1040 proposes (PR #1053). The investigation runs inside the existing independent reviewer and adds no rounds of its own. |
| Output | The private answers file and the marker | Findings in the plan-review report, in its existing categories and priorities, through its existing disposition process |
| Authority | The developer's understanding, kept private | Evidence of technical investigation only, never of the developer's understanding or of anyone's approval |

We didn't choose a separate unattended question catalog or a separate investigating agent. #1041 asks for no new stage, library, or agent by default, and two catalogs would drift apart. The same templates with a different answerer is the smaller change.

The unattended side gives no new authority. `plan-walkthrough` already refuses to run while auto-approve is on, and a pass declared with `needs_person` is skipped, so the walkthrough marker can't come from an agent's answers. An unattended investigation writes plan-review findings, and plan review already approves nothing. #1040 owns where the moves plug into plan review. This evaluation keeps room for help after a recorded gap (finding 5) and leaves the design of that help to package B.

Comparing proposed behavior with the spec shows the plan matches the requirements, not that it's feasible. That's why the agent also checks what the plan depends on, and keeps claims about existing behavior apart from claims about planned behavior. A material dependency left unchecked isn't a clean result. How a review reports evidence that isn't sufficient is for #1040 and #100 to settle, and this evaluation doesn't define it.

We didn't give the investigation a three-round loop of its own, because it would run on top of plan review's and add a second bounded loop. #1037's ceiling for unattended runs applies to plan review as a whole, and the investigation spends from that budget. #1038 measures whether the budget is the right size.

#### 8. Worked examples

Each example is illustrative. All but the scope example use defects from wfctl's history, as they were before their fix, so the follow-ups can point at behavior that went wrong. They don't describe wfctl as it is now. The examples with a defect were picked knowing it, so they show how the method could work and don't show that it finds defects or helps anyone learn (finding 10).

##### Plan walkthrough: the review round cap

Claim in the plan: "Each review group runs at most `review.rounds` times on a branch between sign-offs. wfctl counts a group's runs from the run folders in the branch's state folder."

Question (lens 6, State; move Predict):

> The security group has run four times on this branch and still has unreviewed commits. With `review.rounds` at its default of 4, what does `wfctl review start security` do on the fifth run? Answer before you look at the plan again.

**If the answer is grounded:** "The fifth run is refused until the user signs off, and wfctl counts the four run folders." The answer doesn't say that the state folder is named after the branch, and a rename would reset a count kept there, so the follow-up is a transfer:

> Now the branch is renamed between the third and fourth run. Does the count still hold?

This is #871's D54, where counting under the branch name let a rename reset the cap (#673). A person who can answer it has a model of where the count lives, not only of what it does.

**If the answer is asserted:** "The cap stops it." The follow-up is a challenge:

> Where is the count stored, and what about that location could reset it?

**If the answer is partial:** "It's refused." The follow-up traces the missing step:

> Walk through how wfctl gets to four. What does it read, and what lets the group run again?

**If the answer is unknown:** the follow-up asks where to look, and the gap is recorded:

> Where would you look to find how many times a group has run on this branch?

Which groups owe a review after the security group commits a fix is a separate primary question. The walkthrough asks it in its own turn, once this one is answered, since `plan-walkthrough` asks one primary question per turn.

##### Plan walkthrough: which spec folder a new branch reads

Claim in the plan: "A branch with no spec folder of its own falls back to its parent branch's folder."

Question (lens 6, State; move Trace):

> Take a branch created a minute ago from another feature branch, with no artifacts yet. Walk `wfctl status` from the branch name to the spec folder it reports, naming each place it looks and what makes it stop.

**If the answer is grounded:** the person names each lookup in order and says the fallback stops at the parent's folder. The answer doesn't yet cover a parent with progress of its own, which is where the risk is, so the follow-up is a transfer:

> Now the parent feature has finished three steps. What does `wfctl status` on the new branch say about its progress?

This is #871's D14 and D20, family P6, where the fallback made a new branch report another feature's finished steps (#208, #269).

**If the answer is partial:** the walk stops at "it looks for a folder named after the branch". The follow-up traces the missing step:

> There isn't one yet. Where does the lookup go next, and what does it return?

**If the answer is asserted:** "It finds the right folder." The follow-up is a challenge:

> What in the lookup tells this branch's folder apart from its parent's?

##### Change walkthrough: saving specs when a worktree is removed

Suppose a diff like the one before #601's fix claims: "Removing a worktree saves its spec folder to `specs-trunk` and prints ✓."

Question (lens 7, Failure; move Predict):

> The push to `origin` fails because the network is down. Before you open the code, what does removal print, and where is the spec folder afterwards?

**If the answer is contradicted:** "It prints an error and keeps the worktree." Suppose the diff prints ✓ without checking the push. The follow-up points at the artifact without saying the answer is wrong:

> Before you open the function that prints the ✓, what do you expect it to check? Now open it and compare.

The person finds that it checks nothing. The disposition is `REVISION_REQUIRED` against the code, worded as a gap in the code. This is close to #871's D48, family P2, where nothing pushed the spec folder at all and removal printed ✓ anyway (#601).

**If the diff checks the push and the answer is grounded:** "It checks the push's exit code, prints an error, and keeps the folder." The answer covers a failed push but not a forced removal, so the follow-up is a transfer:

> Now the worktree is removed with force, and the list of things to save names a single file rather than a folder. Does the save still cover it?

This is D49 (#615), where the save copied only folders, so a forced removal deleted a listed file with no message.

**A diagnose question in the same walkthrough** (lens 8, Evidence; move Diagnose):

> A user says their specs are gone after removing a worktree, and removal printed ✓. What's your first hypothesis, and what would you check to confirm it?

A grounded answer names a hypothesis, such as "the push never ran", and a check that separates it from the alternatives, such as whether `specs-trunk` on `origin` has a commit for the branch. An asserted answer, "the push must have failed", gets a challenge: "What would you see on `origin` if it failed, and what if it never ran?"

**An evidence question** (lens 8, Evidence; move Challenge):

> The change adds a test that removes a worktree and asserts the folder is on `specs-trunk`. What does that test prove, and what doesn't it?

A grounded answer notes that the test runs with a reachable `origin`, so it proves the happy path and says nothing about a failed push.

##### Plan walkthrough: whether the extra complexity is needed

Claim in the plan: "Before the MVP ships, the worktree guard recognizes every way of writing `gh pr create`, including quoting, shell wrappers, aliases, and escape sequences."

Question (lens 11, Scope; move Challenge):

> Which approved requirement needs the guard to recognize every way of writing `gh pr create` before the MVP ships?

Once that's answered, the next primary question asks for the design, in its own turn, since the simplest design depends on the requirement the person named:

> What's the simplest design that meets that requirement?

**If the answers are grounded:** the person names the requirement, or says none needs it and names a simpler design. For example, the guard refuses the plain form, and the required `review` check on GitHub fails a PR with unreviewed commits whichever way `gh pr create` was written. The follow-up predicts the cost of deferring:

> Suppose the guard ships recognizing only the plain form. An agent writes `gh pr create` another way. What happens, and what catches it?

A grounded answer traces the command past the guard to the `review` check. That backstop holds only for opening or merging a PR. A refused command that acts locally, such as one that changes another worktree, has no check on GitHub behind it, so a grounded answer about those commands names a different backstop or keeps them in scope. Then one more question asks what would justify revisiting the decision:

> What evidence would tell us it's time to handle the other forms?

A grounded answer names a trigger, such as a wrapped command getting past both the guard and the check in a real run.

**If the answer is asserted:** "It's more secure." The follow-up is a challenge:

> Which threat does each extra form close that the `review` check doesn't, and what does it cost to build and maintain?

These questions use the intent, rationale, and scope lenses, and they need no new move or lens. The walkthrough records the answers and doesn't decide the deferral. How deep to go for a given risk is for #873, and who decides a deferral is for #874.

##### The same plan question, unattended

The agent takes the round cap question above and investigates instead of asking. It predicts from the plan that a rename between runs keeps the count, then checks that against the evidence it can reach, before it records anything as missing:

1. The code, as it was before the fix, counts the run folders in the branch's state folder, and that folder is named after the branch.
2. A test that renames the branch between runs would show whether the count survives. The agent looks for one and finds none.
3. No accepted record says what keys the count.

The evidence answers the question: a rename moves the branch to a new state folder with no run folders, so the count resets. That contradicts the prediction, and the agent records a Risk / Failure Mode finding against the plan, citing the line in the plan and the function in the code. It records the missing test as well. If the code had left the question open, the agent would record what it checked and what stayed unresolved, as a Missing Information finding. The fix that followed, `review-round-issue-key`, adds a tally kept by issue, so a rename no longer resets the count.

The plan's claim and the agent's finding don't stand in for the developer's walkthrough.

##### Outside wfctl

The templates don't depend on wfctl. For an import that deduplicates bank transactions by the provider's transaction ID, a predict question reads:

> The provider assigns a new ID when a pending transaction posts. Before you look, what does the import store after the next sync?

If a grounded answer doesn't yet cover shared connections, the follow-up is a transfer: "Now two accounts share one provider connection. Does the duplicate check still hold?" This example comes from #1041 and doesn't set a PFMS requirement.

#### 9. Proposed reference changes, for a later branch

Items 1 - 5 below are proposals, and none of them is made here. Item 6 is made on this branch, since the maintainer asked for it in the PR.

1. **A new `references/question-moves.md`** holding the six moves, their templates, the follow-up table, and the diagrams. It's the one authoritative copy for both the walkthrough and plan review, since two copies would drift apart. It lives in `plan-walkthrough`, and plan review reads it by its installed path, `.agents/skills/plan-walkthrough/references/question-moves.md`. `design-levels` already points at `.agents/skills/architecture-decisions/references/threat-model.md` the same way. Both skills install into the shared `.agents/` layer, so the path resolves wherever plan review runs. #1040 decides where in plan review the file is read.
2. **`interrogation-lenses.md`** keeps its 11 lenses and gains one line per lens naming the moves that suit it, from finding 4's table.
3. **`question-quality.md`** replaces "Skip what is already established" with finding 6's split by move, and adds the #871 family table. Condition 2 of its selection rule, "The current artifacts do not already establish the answer", gets the same split. Condition 1 gains the attended case from finding 6, and the stop condition "the material decisions are grounded" gains finding 6's reading for attended mode.
4. **`SKILL.md` step 7** points to the follow-up table instead of "ask one focused follow-up". Two other lines in `SKILL.md` carry the old skip rule and get finding 6's split as well: step 4's "Do not ask the person to restate what the artifacts answer clearly", and the rule "Skip a question that reliable evidence already answers". The line "never answer a question yourself" gains the first-attempt limit from finding 5, so that help after a recorded gap doesn't contradict it. Package B designs that help.
5. **`examples.md`** gains the four attended walkthrough examples in finding 8. The unattended and outside-wfctl examples stay in this evaluation.
6. **`source-map.md`** gains Tawfik et al., Shen and Tamkin, the Socratic questioning article, and Zeller. Each entry has a direct link, the sections read, the techniques adopted or adapted, the assumptions rejected, and the source's limits.

The move is visible in each question, which is enough for a developer reading one walkthrough. It may not be enough for a retrospective across many walkthroughs, which needs to recover the same facts reliably. These are candidate fields for that, not required additions:

| Candidate field | Analysis it enables |
| --- | --- |
| Engineering lens | Find subjects that repeatedly expose gaps |
| Question move | Compare how useful each kind of question is |
| Follow-up type and attempts | Find follow-ups that resolve gaps, or that add effort for nothing |
| Reason for help or escalation | Separate missing project guidance from legitimate escalation and learning needs |
| Method version | Compare outcomes before and after a change to the method |

#1055 sets the method for turning artifacts into retrospective analysis, so it decides which of these are needed, reusing what existing records already hold. Whatever it adds keeps the private answers file and the completion-only public marker. Personal answers, comprehension results, and proficiency scores are never published.

#### 10. Validation waits for package D

No walkthrough ran with the moves, so this evaluation doesn't show that they help a developer explain, predict, or troubleshoot the work. Three questions stay open for the pilot:

1. Whether developers find a predict question before the check useful, or tedious after the second one.
2. How often a transfer question is worth asking, and what it costs, before any frequency is set.
3. Whether the unattended investigation finds gaps plan review doesn't, which #1038 measures alongside its cost.

The worked examples in finding 8 were picked knowing the defects, so the pilot needs cases nobody chose with hindsight. It includes frozen unseen cases, picked before the method is applied, and correctly designed features as controls, so a question that flags a problem in sound work counts against the method. #1038 measures technical findings and cost, and package D of #1037 measures attended learning outcomes. #1055 and #1043 decide what evidence to keep from the pilot, without another evaluation framework.

### Follow-ups

1. Make reference changes 1 - 5 in finding 9 on their own branch, if the maintainer accepts them.
2. Hand the moves and the unattended column of finding 7 to #1040, which owns how plan review uses them within its budget.
3. Pilot the standard under package D of #1037, with unseen cases and controls, and with yield and cost measured under #1038.
4. Decide the walkthrough's retrospective fields under #1055 (finding 9).
