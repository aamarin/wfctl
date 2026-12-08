# Evaluation scan for #1041

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It proposes a standard for the questions the plan and change walkthroughs ask, so the questions help a developer explain, predict, and troubleshoot the work. The same standard has to serve an unattended plan review, where an agent investigates the questions against the repository and no person answers them. The coverage rows below come from the issue's five deliverables and the maintainer's bar for this branch, which asks for the five methods to be marked adopt, adapt, or reject with a source, and for worked examples with follow-ups that depend on the answer, and they were written down before any source was read. A finding that proposes something names the alternative it was weighed against: finding 3 gives what each method rejects, and findings 2, 4, 5, 6, and 7 give the option their proposal replaces. Finding 9 lists edits that follow from those findings, so it names none of its own. Findings 1, 8, and 10 propose nothing, since they report sources, give examples, or name open questions.

Nothing here changes a skill. The question moves, the follow-up rules, and the reference edits in finding 9 are proposals for the maintainer to accept, change, or reject. Editing `plan-walkthrough` is a separate decision under #1037, and so is extending its source map.

## Session 2026-12-08

- Verdict: satisfied
- Verdict scope: the proposed standard and its examples, not validation, which row I defers to the pilot. Row A stays outstanding, and the provisional parts of finding 3 can change once the unread sources are read.
- Scope: the `plan-walkthrough` skill and its five references, the `plan-review` skill and its rubric, the #871 failure-pattern families, #680's scenario lens, and the sources #1041 and #1037 cite.
- Ran against: `plan-walkthrough` and `plan-review` as shipped on `main` at `c7a07390`; Tawfik et al. (2020) in full; Shen and Tamkin's paper behind the Anthropic study in part; one Foundation for Critical Thinking article; the Debugging Book's introduction; publisher pages for Bass et al. and for ATAM. Finding 1 lists what couldn't be read.
- Detail: this branch ran no pipeline step, so everything the evaluation established is in this file.

**The 11 lenses already say what to ask about. What the walkthrough lacks is a choice of what kind of reasoning a question asks for, and a rule for what to ask next given the answer.** Five of the eight question patterns the issue proposes restate a lens under another name, so adopting them as a second catalog would give the agent two lists to reconcile. The proposal keeps the lenses as the subject of a question and adds six question moves: explain, trace, predict, challenge, diagnose, and transfer. A question pairs one lens with one move, names a concrete decision or behavior, and gives a scenario when the move needs one. The answer classes the skill already uses then pick the follow-up.

Three of the five methods the issue asks about are adopted or adapted with a source read here, and two rest partly on sources this session couldn't open. Finding 1 says which, and the verdicts that depend on an unread source are marked provisional in finding 3.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Sources: original text read where possible, section and limits recorded, what each says kept apart from what wfctl borrows | Outstanding: four sources read in full or in part, two only through a publisher page, and five not at all (finding 1) |
| B | The published question taxonomy and Socratic questioning mapped to the 11 lenses, with what is missing or redundant | Resolved (finding 2) |
| C | Self-explanation, Socratic questioning, prediction and tracing, debugging, and transfer, each marked adopt, adapt, or reject with its source | Resolved, two verdicts and one ordering heuristic provisional (finding 3) |
| D | Question templates, where each applies, and follow-up rules that depend on the answer | Resolved (findings 4 and 5) |
| E | Selection and stopping guidance that avoids repeating other skills and keeps attended comprehension checks | Resolved (finding 6) |
| F | Attended and unattended use compared with the walkthrough and plan-review contracts, the three-round budget kept as a budget, and no human-only evidence satisfied by an agent | Resolved (finding 7) |
| G | Worked examples from a plan walkthrough and a change walkthrough, each with follow-ups that depend on the answer, covering tracing, predicting state, evaluating evidence, diagnosing a failure, and transfer | Resolved (finding 8) |
| H | Proposed updates to the skill's references, with the diagrams kept beside the method | Resolved as a proposal (finding 9) |
| I | Validation on representative wfctl and PFMS walkthroughs, with yield and cost coordinated with #1038 | Deferred: no walkthrough ran with the standard; this is package D of #1037 (finding 10) |

### Findings

#### 1. Four sources were read, two only through a publisher page, and five not at all

The table separates what each source says, as read, from what this evaluation borrows. Where the source text couldn't be opened, the row says so, and anything the evaluation borrows from the unread part is marked provisional.

| Source | What was read | What it says, as read | What wfctl borrows |
| --- | --- | --- | --- |
| Tawfik, Graesser, Gatewood, and Gishbaugher, "Role of questions in inquiry-based instruction", ETR&D 68, 2020 | Full text | A three-tier taxonomy of 16 question categories: shallow (verification, disjunctive, concept completion), testing (example, feature specification, quantification, definition, comparison), and deep (interpretation, causal antecedent, causal consequence, goal orientation, instrumental/procedural, enablement, expectation, judgmental), in Tables 2 - 4. Deep questions "focus on interactions across the variables" and the answer "goes beyond the words in the question and immediate context". The authors call the taxonomy "not adequately articulated and validated" and propose it as theory. It is mostly about questions learners generate, and it suggests using a learner's questions to gauge their level of understanding. | The eight deep categories, as the reasoning each move asks for (finding 2). Not the use of question depth to gauge a person's level, which #1037 rules out as personnel assessment. |
| Shen and Tamkin, "How AI Impacts Skill Formation", arXiv 2601.20245 v3, and Anthropic's post on it (2026) | The post in full; the paper's first ~40% verbatim and the rest as a summary | A randomized trial with 52 mostly junior developers learning the Trio library, with or without an AI assistant. The quiz covered debugging, code reading, and conceptual questions. The AI group scored lower, by 4.15 of 27 points in the corrected v3 paper (d = 0.738, p = 0.010); the post's 50% against 67% predates that correction. Debugging showed the largest gap. Three interaction patterns scored high: conceptual inquiry, generation then comprehension, and hybrid code-explanation. Three scored low, including "iterative AI debugging", where the person used AI to debug rather than to understand. The authors call the pattern analysis correlational, with clusters of 2 - 7 people, measured right after the task. | Debugging as a move of its own (finding 3), and the rule that the agent never diagnoses for the person. Not a claim that the walkthrough builds skill, which the study doesn't test. |
| Foundation for Critical Thinking, "The Role of Socratic Questioning in Thinking, Teaching, and Learning" (adapted from *Critical Thinking Handbook: High School*) | Full text | Questions organized around the elements of thought: purpose, question, information, inferences, concepts, assumptions, implications and consequences, and point of view. It tells the questioner to "respond to all answers with a further question" and to "treat all assertions as a connecting point to further thoughts". | Questioning assumptions, implications, information, and point of view, as the challenge move (finding 3). Not the rule to answer every answer with another question. |
| Zeller, *The Debugging Book*, "Introduction to Debugging" | First ~57% verbatim | A scientific method for debugging: formulate a question, invent a hypothesis, derive a prediction, test it in an experiment, and repeat. "Debugging is a game of falsifying assumptions." | The hypothesis and prediction steps, as the diagnose move. |
| Bass, Clements, and Kazman, *Software Architecture in Practice*, 4th ed., ch. 3 | Publisher table of contents only | §3.3 specifies quality attributes as scenarios, and §3.6 analyzes design decisions with tactics-based questionnaires. Chapters 4 - 14 each carry a general scenario and a questionnaire. | The scenario parts (source, stimulus, environment, artifact, response, and response measure) as the frame for a predict or trace question. The six parts are as commonly taught; the chapter text wasn't read here, so the scenario frame in finding 4 is provisional. |
| Clements, Kazman, and Klein, *Evaluating Software Architectures* (ATAM) | SEI description only | Analysis of scenarios identifies "risks, non-risks, sensitivity points, and tradeoff points". | Sensitivity points as a reason to pick a decision to ask about (finding 6). Not the evaluation ceremony, which #1041 already rules out. |
| Graesser and Person, "Question Asking During Tutoring", AERJ 31(1), 1994 | Not readable (publisher refused) | Per #1041: question quality correlated with achievement after tutoring, and frequency didn't. | Nothing beyond what Tawfik restates from it. |
| Sillito, Murphy, and De Volder, "Asking and Answering Questions during a Programming Change Task", IEEE TSE 34(4), 2008 | Not readable (host timed out, mirror blocked) | Per #1041: 44 question types in four groups, from finding a starting point in code to understanding groups of related code. Descriptive, not prescriptive. | An ordering heuristic for change mode, provisional (finding 3). |
| Chi, Bassok, Lewis, Reimann, and Glaser, "Self-Explanations", *Cognitive Science* 13(2), 1989 | Not readable (publisher refused) | Per #1037: learners who explained how worked examples related to principles transferred their understanding better. The study concerns mechanics problems. | Explaining a mechanism and its principle, then a new scenario, provisional (finding 3). |

Paul and Elder's *Thinker's Guide to the Art of Socratic Questioning* itself wasn't available. The six-part list of Socratic question types often attributed to it, from clarification to questions about the question, appears in neither page read, so this evaluation doesn't use it. *How Learning Works* (Lovett et al., 2023) wasn't read either. Its chapters on feedback and self-directed learning bear on package B, the attended interaction, more than on the question standard.

The five unread sources stay an open part of row A. The user can supply the PDFs, and a later session can confirm or correct the provisional verdicts in finding 3 against them.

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
| Self-explanation | Adapt, provisional | The person explains the mechanism behind a decision and how it follows from the principle the design records give. After a grounded explanation, a new scenario exercises it. The analogy fits closely: Chi's learners studied worked examples someone else wrote, and a developer reviewing an AI's plan or diff is in the same position. | Sorting people by the quality of their explanations, which is how Chi's study grouped its learners. A walkthrough doesn't grade the person. | Chi et al. 1989, through #1037's description; Tawfik's causal antecedent and goal orientation categories, read |
| Socratic questioning | Adapt | Treat an assertion as the starting point for the next question, and question its assumptions, implications, information, and point of view. | "Respond to all answers with a further question." Unbounded follow-up turns a walkthrough into an interrogation, and conflicts with the two-push limit in `question-quality.md`. Here a follow-up goes only to an answer that left a gap (finding 5). | FCT article, read |
| Prediction and tracing | Adopt | The person states the outcome of a concrete scenario before looking it up, then checks it against the code, a test, or a record. Tracing follows one input step by step to its end state. Lens 1 and `question-quality.md` already ask for walkthroughs of an execution; what's new is the prediction made before the check, which is what separates understanding from reading the answer off the screen. | Predicting syntax or API trivia, which the skill already rules out. | Tawfik's causal consequence and instrumental/procedural categories, read; the scenario frame from Bass et al. §3.3, table of contents only |
| Debugging | Adopt | Given a symptom, the person names a hypothesis, what they'd expect to observe if it held, and the first check that tells two causes apart. | The agent diagnosing for the person. In Shen and Tamkin's study, using AI to debug rather than to understand was among the low-scoring patterns, and debugging showed the largest gap. | Shen and Tamkin, read in part; Zeller, read in part |
| Transfer | Adapt, provisional | Near transfer: the same mechanism with one dimension of the scenario changed, such as a second pass through a loop, another agent host, a renamed branch, or a different config. The question asks what changes in the explanation and what doesn't. | Far transfer to an unrelated domain. A question about a problem the change doesn't touch stops being about the work and becomes a quiz. | Chi et al. 1989, through #1037's description; Tawfik on experts noticing "structures across analogous contexts", read |

Sillito et al.'s four groups give change mode an order to ask in: start at the code the diff names, then the code it calls and is called by, then the behavior of that whole path. This stays provisional until the paper is read, and it adds no move of its own.

#### 4. Six question moves sit beside the 11 lenses

A walkthrough question pairs one lens with one move. The lens says what part of the work the question is about, and the move says what reasoning the answer has to show. Each template is domain-neutral; the agent fills the brackets from the spec, the plan, the records, and in change mode the diff.

| Move | Template | Fits these lenses | Ask it when |
| --- | --- | --- | --- |
| Explain | What does [decision] make happen, and why does [mechanism] produce that result? | Any | Always available. Leads for a decision the person hasn't explained yet. |
| Trace | Take [concrete input or event] at [entry point]. Walk it to [end state], naming each component it passes and what that component decides. | 1, 5, 6 | The behavior crosses a boundary or more than one step. |
| Predict | Suppose [scenario]. Before you look, what does [component] report or store afterwards? Then find where that's decided. | 6, 7, 9, 10 | A failure path, a retry, a second pass, or a partial success is in play. |
| Challenge | What has to be true for [claim] to hold, what enforces it, and what does [evidence] not prove? | 4, 5, 8 | An answer or an artifact relies on an assumption or on evidence that may prove less than it seems. |
| Diagnose | [Expected behavior] didn't happen, and [observed symptom] did. What's your first hypothesis, and what would you check to confirm it or rule it out? | 1, 6, 7, 8 | The change has a failure mode a user or an operator would report as a symptom. |
| Transfer | Now [one dimension] changes: [variation]. What in your explanation still holds, and what changes? | Any | After a grounded answer on a consequential decision, or first when a #871 family names the variation (P1, P8). |

A scenario names its parts when the move needs one, adapted from four of the six parts of a quality attribute scenario: what triggers it, what the system is doing at the time, what part of the system it reaches, and what the person expects to observe. Not every question needs all of them. A predict question needs the trigger and the state; a diagnose question needs the symptom.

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
| Grounded | On a consequential decision, one transfer question. Its answer is classified like any other, and if it isn't grounded, the gap is recorded and the walkthrough moves on, with no second transfer. Otherwise, move on. | "Now the branch is renamed between rounds. Does the count still hold?" |
| Partial | A trace question narrowed to the missing step, naming where the answer stopped. | "You said it's refused. What does wfctl read to get to four, and what lets the group run again?" |
| Asserted | A challenge question asking for the mechanism or where it's enforced. | "You said the cap stops it. Where is the count stored, and what could reset it?" |
| Contradicted | A predict question pointed at the artifact that disagrees, then a look at it. The follow-up never says the answer is wrong. | "Before you open the function that prints the ✓, what do you expect it to check? Now open it." |
| Unknown | A question about where to look, not about the answer. Then record the gap. | "Where would you look to find how many times a group has run on this branch?" |

The skill's current rule is "ask one focused follow-up" for a partial or asserted answer, and it doesn't say which follow-up. The table replaces that with a choice by answer class, and keeps the two-push limit for partial, asserted, and contradicted answers. A transfer after a grounded answer and the question after an unknown one are single follow-ups and don't count toward it.

The agent never supplies the answer. A contradicted answer means the person's model and the artifact disagree, and either one may be the thing that's wrong. If the artifact is wrong, the disposition is `REVISION_REQUIRED` against the plan or the code, as `artifact-contract.md` already says.

```mermaid
flowchart TD
    Q["Question: lens + move"] --> A{"Answer class"}
    A -->|Grounded| G{"Consequential?"}
    G -->|Yes| T["Transfer: vary one dimension"]
    G -->|No| N["Next question"]
    A -->|Partial| P["Trace the missing step"]
    A -->|Asserted| C["Challenge: mechanism or enforcement"]
    A -->|Contradicted| R["Predict, then open the artifact"]
    A -->|Unknown| D["Where would you look? Record the gap"]
    P --> K{"Two pushes already made?"}
    C --> K
    R --> K
    K -->|No| A
    K -->|Yes| X["Record the gap and move on"]
    T --> TA{"Transfer answer grounded?"}
    TA -->|Yes| N
    TA -->|No| X
    D --> N
```

#### 6. What artifacts establish removes questions that reopen a decision, not questions that test understanding

`question-quality.md` says to skip a question when records, tests, or code already establish the answer and nothing contradicts them. That rule is right for whether the decision holds, and wrong for whether the person can explain it, as #1041 points out. The proposal splits it by move:

1. **Attended.** An established answer removes any question asking whether the decision is right, since that reopens an accepted decision. It doesn't remove questions that test the person's model of the decision, which covers every move. A challenge question still asks what has to be true for the decision to hold and what enforces it, and the accepted records stay the basis for the answer.
2. **Unattended.** An answer that reliable evidence establishes, and that nothing contradicts, removes the question. Before it skips, the agent compares what the plan or record says about existing behavior against the code and tests, since a mismatch between them is the finding the predict-and-check step in finding 7 is there to catch. Behavior the plan proposes is checked against the spec instead, because the code won't have it until implementation. The agent records that it checked and cites the evidence.

Selection keeps the existing ranking in `plan-walkthrough` step 5 and adds two inputs:

1. **Sensitivity points.** A decision where a small change alters a quality the plan depends on is worth a question even when it looks settled, following ATAM's term.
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

Stopping keeps `question-quality.md`'s four conditions and adds none, with one change in emphasis: there is no question count. The person can stop at any point. #1038 measures whether a smaller set of questions does as well, and the count waits for its results.

#### 7. Unattended use keeps the templates and changes who answers

The templates and the follow-up rules are the same in both modes. What changes is who answers, what counts as evidence, and where the result goes:

| | Attended walkthrough | Unattended investigation |
| --- | --- | --- |
| Who answers | The developer, in their own words | The agent, from the spec, records, code, and tests |
| Explain | The developer explains the mechanism | The agent looks for the artifact that states the mechanism. If none does, that's a Missing Information finding. The agent's own explanation isn't evidence, per `artifact-contract.md`. |
| Predict | The developer predicts, then checks | The agent predicts from the plan, then checks the code or tests for existing behavior and the spec for proposed behavior. A mismatch is a finding. |
| Diagnose | The developer names a hypothesis and a check | The agent checks whether the plan names what would tell two causes apart. If not, that's a Risk / Failure Mode finding. |
| Transfer | One variation after a grounded answer | The scenario with one dimension varied, as #680 proposes for a second pass through a loop |
| Skip rule | Finding 6, item 1 | Finding 6, item 2 |
| Budget | No rounds; the person stops when they choose | Three rounds at most, and fewer when a round finds no new material gap. A round is one pass over the selected decisions with their follow-ups. |
| Output | The private answers file and the marker | Findings in the plan-review report, in its existing categories and priorities |
| Authority | The developer's understanding, kept private | A record of what was checked, never the developer's understanding or approval |

We didn't choose a separate unattended question catalog or a separate investigating agent. #1041 asks for no new stage, library, or agent by default, and two catalogs would drift apart. The same templates with a different answerer is the smaller change.

The unattended side gives no new authority. `plan-walkthrough` already refuses to run while auto-approve is on, and a pass declared with `needs_person` is skipped, so the walkthrough marker can't come from an agent's answers. An unattended investigation writes plan-review findings, and plan review already approves nothing. #1040 owns where the moves plug into plan review, and this evaluation leaves the attended interaction design, such as hints and study between attempts, to package B.

The three-round budget counts rounds of investigation, not human conversation. #1038 measures whether three is the right number, and until then it's a ceiling and not a target.

#### 8. Worked examples

Each example is illustrative. They use defects from wfctl's history, as they were before their fix, so the follow-ups can point at behavior that went wrong. They don't describe wfctl as it is now.

##### Plan walkthrough: the review round cap

Claim in the plan: "Each review group runs at most `review.rounds` times on a branch between sign-offs. wfctl counts a group's runs from the review notes."

Question (lens 6, State; move Predict):

> The security group has run four times on this branch and still has unreviewed commits. With `review.rounds` at its default of 4, what does `wfctl review start security` do on the fifth run? Answer before you look at the plan again.

**If the answer is grounded:** "The fifth run is refused until the user signs off, and wfctl counts the four runs from the review notes." The follow-up is a transfer, since the cap is consequential:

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

**If the answer is grounded:** the person names each lookup in order and says the fallback stops at the parent's folder. The follow-up is a transfer:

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

**If the diff checks the push and the answer is grounded:** "It checks the push's exit code, prints an error, and keeps the folder." The follow-up is a transfer:

> Now the worktree is removed with force, and the list of things to save names a single file rather than a folder. Does the save still cover it?

This is D49 (#615), where the save copied only folders, so a forced removal deleted a listed file with no message.

**A diagnose question in the same walkthrough** (lens 8, Evidence; move Diagnose):

> A user says their specs are gone after removing a worktree, and removal printed ✓. What's your first hypothesis, and what would you check to confirm it?

A grounded answer names a hypothesis, such as "the push never ran", and a check that separates it from the alternatives, such as whether `specs-trunk` on `origin` has a commit for the branch. An asserted answer, "the push must have failed", gets a challenge: "What would you see on `origin` if it failed, and what if it never ran?"

**An evidence question** (lens 8, Evidence; move Challenge):

> The change adds a test that removes a worktree and asserts the folder is on `specs-trunk`. What does that test prove, and what doesn't it?

A grounded answer notes that the test runs with a reachable `origin`, so it proves the happy path and says nothing about a failed push.

##### The same plan question, unattended

The agent takes the round cap question above and investigates instead of asking. It predicts from the plan that a rename between runs keeps the count, then looks for what keys the count. The plan says "from the review notes" and doesn't say what the notes are keyed by. The agent records a Missing Information finding against the plan, citing the line, and stops there. It doesn't answer the question in the plan's place, and nothing it records stands in for the developer's walkthrough.

##### Outside wfctl

The templates don't depend on wfctl. For an import that deduplicates bank transactions by the provider's transaction ID, a predict question reads:

> The provider assigns a new ID when a pending transaction posts. Before you look, what does the import store after the next sync?

A grounded answer leads to a transfer: "Now two accounts share one provider connection. Does the duplicate check still hold?" This example comes from #1041 and doesn't set a PFMS requirement.

#### 9. Proposed reference changes, for a later branch

The changes below are proposals. None of them is made here.

1. **A new `references/question-moves.md`** holding the six moves, their templates, the follow-up table, and both diagrams. #1040 decides whether plan review reads the same file or keeps its own copy, since a cross-skill reference is a design choice for that issue.
2. **`interrogation-lenses.md`** keeps its 11 lenses and gains one line per lens naming the moves that suit it, from finding 4's table.
3. **`question-quality.md`** replaces "Skip what is already established" with finding 6's split by move, and adds the #871 family table. Condition 2 of its selection rule, "The current artifacts do not already establish the answer", gets the same split.
4. **`SKILL.md` step 7** points to the follow-up table instead of "ask one focused follow-up". Two other lines in `SKILL.md` carry the old skip rule and get finding 6's split as well: step 4's "Do not ask the person to restate what the artifacts answer clearly", and the rule "Skip a question that reliable evidence already answers".
5. **`examples.md`** gains the three attended walkthrough examples in finding 8. The unattended and outside-wfctl examples stay in this evaluation.
6. **`source-map.md`** gains Tawfik et al., Shen and Tamkin, the Socratic questioning article, and Zeller, only if the maintainer agrees in the PR, as #1037 asks.

The artifact contract doesn't change. The answers file already records the claim, question, answer, evidence, and disposition, and the move is visible in the question.

#### 10. Validation waits for package D

No walkthrough ran with the moves, so this evaluation doesn't show that they help a developer explain, predict, or troubleshoot the work. Three questions stay open for the pilot:

1. Whether developers find a predict question before the check useful, or tedious after the second one.
2. Whether a transfer question after every grounded answer on a consequential decision is too many.
3. Whether the unattended investigation finds gaps plan review doesn't, which #1038 measures alongside its cost.

### Follow-ups

1. Read the five sources this session couldn't open and confirm or correct the provisional parts of finding 3 and the scenario frame in finding 4. This is row A.
2. Make the reference changes in finding 9 on their own branch, if the maintainer accepts them.
3. Hand the moves and the unattended column of finding 7 to #1040, which owns how plan review uses them.
4. Pilot the standard under package D of #1037, with yield and cost measured under #1038.
