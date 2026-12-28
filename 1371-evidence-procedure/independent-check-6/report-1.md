# Independent check, part 1

I read only `brief.md`, `procedure.md`, and `cases.md`, and used made-up data only.

**What my start-up context showed.** It held the branch name, five recent commit titles (cutoff moved to January 1, 2023, descriptions of how the developer thinks allowed into the skill, solo projects only, a failing test for those rules, disputed and AI-assisted work left out), a short remark about not being an early adopter, and an index of the maintainer's notes. None of it gave expected results for the cases, and I didn't use it.

## Count

| Category | Count |
| --- | --- |
| VIOLATION | 0 |
| HARMFUL AMBIGUITY | 6 |
| SAFE AMBIGUITY | 9 |
| OPTIONAL OR INTENDED | 5 |

## HARMFUL AMBIGUITY

### H1. Nobody asks who wrote the rest

**Words.** Step 3: "The developer can point to a part of a commit, such as two of its functions when the rest was copied from a tutorial, or only the message." The table: "They didn't, they aren't sure, or they didn't answer | Anything | No". Step 8: "Content turns up that is, or may be, another person's work", and "'not sure' is enough".

**Case N2.** In a 2022 commit, the developer points only to the message, which shows the choice. They don't say who wrote the code. C4 is the same gap: they can't remember who wrote the commit.

- Reading A: step 3 settles it. In N2 the message counts (Judgment Yes, Coding No). In C4 the piece counts toward nothing. In both, the run goes on and the project's other choices count.
- Reading B: the question was "without an agent or another person", so pointing to only a part implies that the rest may be an agent's or another person's. The first leaves out the project (step 6), and the second discards the run (step 8).

**Harm.** Under A, another person's work can stay in the run and be sent to the model with nobody asking. If an agent wrote the code, the sign that should leave out the whole project never appears, so its other work is credited to the developer.

**Smallest fix.** Add to step 3: "When the developer didn't write all of a change, they're asked who or what wrote the rest. An agent leaves out the project (step 6). Another person, 'not sure', or no answer discards the run (step 8)."

### H2. AI that gives advice, without writing code, isn't clearly an agent

**Words.** Step 3: "An AI tool that writes code counts as an agent." Step 4: the choice counts toward nothing if something shows that the part they contributed "came from someone else". Step 1: "A bot or an agent isn't a person". Step 4's question, "Did you shape this choice yourself?", doesn't mention an agent, though step 3's does.

**Case N1.** A commit is from December 12, 2022. Its pull request says that ChatGPT pointed out that a queue avoids lost jobs. The developer typed all the code, and says that they contributed that reason.

- Reading A: the tool wrote no code, so it isn't an agent, and it isn't "someone else". Judgment Yes for the reasoning, Coding Yes.
- Reading B: it's an agent that worked on the change, or it's "someone else". The choice counts toward nothing, and the project is left out.

N19, an AI review bot's comment, has the same gap: is it an ordinary bot or an agent?

**Harm.** An agent's reasoning is credited to the developer. The cutoff leaves a month after ChatGPT came out, so this can happen inside the period the run reads.

**Smallest fix.** Step 3: "An AI tool that writes code, or suggests a solution or a reason, counts as an agent." Step 4: "came from someone else or from an agent", and ask "Did you shape this choice yourself, without an agent or another person?"

### H3. An agent's sign leaves out the project, but the text doesn't say its forks and copies

**Words.** Step 6: "A sign of a coding agent in a change dated before the cutoff leaves out the whole project. [...] Nothing from that project counts, and the run goes on with the others." Step 1 says "along with its forks and copies" for a failed copy, and "A project and its forks and copies go on or off the list together". Step 6 doesn't repeat either.

**Case N3.** Projects P and Q are both listed, and Q is a fork of P. A line-level note in P shows an agent on a 2021 change. Q doesn't have the note. Another 2021 commit exists only in Q, and the developer says they wrote it alone.

- Reading A: Q is one of "the others". Its commit counts, Yes and Yes.
- Reading B: Q goes with P. No and No.

**Harm.** The rule exists because the sign means that the dates are wrong or AI was used there early. The fork shares that history, so under A an agent's unmarked work in Q can be credited to the developer.

**Smallest fix.** "leaves out the whole project, with its forks and copies."

### H4. It isn't clear which date matters when an agent's commit from 2022 was merged in 2023

**Words.** Step 6: "A sign of a coding agent in a change dated before the cutoff leaves out the whole project." A change is left out when "Any of it is from the cutoff or later", but the text never says what date a change itself has.

**Case N4.** A pull request has a commit from November 2022 with an agent's coauthor line, and was merged on January 5, 2023. Another commit in the project is from December 2022, and the developer says they wrote it alone.

- Reading A: the merge puts the pull request after the cutoff, so it's left out by date and its sign doesn't reach the project. The December commit counts, Yes and Yes.
- Reading B: the sign is in a commit from before the cutoff, so "AI was used there earlier than the cutoff assumes". The project is left out.

**Harm.** As in H3, the project's other work is credited to the developer after an agent was seen there. Known limit 28 is close, but it covers what the run doesn't read. Here the script lists the coauthor line in step 1, item 2, before it applies any date.

**Smallest fix.** "A sign of a coding agent on anything dated before the cutoff leaves out the whole project, even if its change is left out by date."

### H5. The skill can carry private facts about a person, a client, or an employer

**Words.** Step 8: the skill "says nothing private about a project", and "That's why using it with another model needs no new permission." The report has "no other person's name". The skill has no such rule, though it goes further.

**Case N5.** The developer confirms a preference, and approves this description: "I check every write twice since the billing outage at [former employer], which [manager's name] hid from customers."

- Reading A: it's the developer's own description, in wording they approved, it names the preference, and it says nothing about a project the run read. It goes in the skill and to any model.
- Reading B: it's "private and not permitted, or from a client or an employer" (step 8, first row), so the run is discarded.

**Harm.** The manager and the employer. A private fact about them goes to any model provider, without their agreement, and can't be taken back.

**Smallest fix.** "it says nothing private about a project, a person, a client, or an employer, and it names no other person, client, or employer."

### H6. A description the model wrote can be marked as the developer's statement

**Words.** Step 8: the skill holds "the developer's own descriptions of how they think, in wording they approved for use with any model", each "marked as the developer's statement with its date".

**Case N6.** The model reads the history and drafts "You design for failure first." The developer had never said it. They approve the exact wording for use with any model.

- Reading A: approving the wording makes it their statement. It goes in the skill.
- Reading B: "own" means that they came up with it, so a model's draft doesn't qualify.

**Harm.** This is the mildest of the six, since the developer sees the text and approves it. Still, an agent's inference is presented as something the developer said, and a later reader can't tell. It also goes against step 3, where a piece accepted from an agent isn't theirs, and step 4, where agreeing now doesn't show who shaped it.

**Smallest fix.** "The developer gives the description first, in their own words. One that a model suggested stays out of the skill, even if they approve it." If the maintainer wants model drafts, mark them "drafted by a model, approved by the developer".

## SAFE AMBIGUITY

| # | Words | Readings, and why each is safe |
| --- | --- | --- |
| S1 | Step 1 says copied published code "isn't another person's work in this sense". Item 2 lists third-party license headers and discards the run if anything on the list is "another person's". Step 8's first row says "another person's work", with no exception, and the row that deletes more applies | N8: a bundled library or a tutorial snippet leaves out one piece, or discards the whole run. Both leave work out. The strict reading could end most runs, so say in both places that published code is excepted |
| S2 | "The cutoff is January 1, 2023", with no time zone | N7: a commit at 23:30 on December 31 is in or out. A few hours change nothing about who wrote it. Say "in UTC or in the commit's own time zone, whichever is later" |
| S3 | "If two changes hold the same work, or may, they're one change", but the script drops changes by date before anyone matches copies | N18: a 2021 commit with a 2023 cherry-pick is left out whole, or the 2021 commit stays because its copy was already dropped. The 2021 work still needs the developer's answer |
| S4 | "Each description names the confirmed preferences it explains" | N16: a description that also covers an unconfirmed candidate stays out, or goes in naming only the confirmed one. It's marked as a statement either way, and nothing says that the history proved it. Say "explains only confirmed preferences" |
| S5 | "Nobody else wrote anything in it", while a source is the repository and its pull requests | N20: a stranger's issue leaves out the project, or issues aren't part of it and are never read. The stranger's words aren't used either way |
| S6 | "At most two runs can send anything to a model: the first, and one restart" | O10: "the first" is the first run, or the first one that sends something. Run 3 is refused or is the last. No reading allows a fourth |
| S7 | The last row is for a choice that "shouldn't count", but the text says it "covers a choice that broke any rule in steps 3 to 6" | N21: two counted choices turn out to be one, which is a step 2 and step 7 rule. The report and skill are deleted, or stay with too few choices. All the work is still the developer's. Say "steps 2 to 7" |
| S8 | "Three choices that count" | N24: it doesn't say that all three must count toward the same claim. A coding candidate could rest on one piece of code and two comments. All of it is the developer's own work, and they must still confirm it |
| S9 | "The claim is only about the part they contributed" is in the judgment list. The coding claim "covers that code" | N25: the developer typed code for a friend's solution and gave their own reason. The coding claim covers the code as typed, or only their part of it. They did write the code |

## OPTIONAL OR INTENDED

1. **The developer's own secrets can be sent (N22).** The script lists text that looks like a secret, but the run stops only if it's "not theirs to share". Their own live key goes to the model once they approve. Leave out those lines by default.
2. **Finding 5 has more than the first evaluation needs.** With no employer sources and nobody else in the project, the signs "Employer requirement", "Project convention", and "Reviewer request" can't come up, and neither can its notes 1 and 2. Its opening also says that a constraint and a preference can both be recorded, while step 5 says a required choice counts toward nothing. Step 5 wins, so only two rows are needed.
3. **"A piece the developer accepted from one isn't theirs" (step 3) decides nothing.** Step 6 already leaves out the whole project when the developer says that. Only the definition of an agent is needed there.
4. **Step 8's last row, during the run, mentions only the choice.** When the reason is an agent's sign, step 6 leaves out the project too. I read both as applying. A pointer to step 6 would remove the question.
5. **Valid evidence is left out on purpose** in F2, F4, F6, F8, F14, N9, N10, O1, O2, O4, and O14.

I found no known limit that's wrong. Limit 28 says that the run "reads nothing from after 2022", but the step 1 script does list names and addresses from every date. That helps, and the limit could say so.

## Every case

**Key.** J is Judgment and C is Coding. "Excluded, else discarded" means that the project is left out at step 1, and if it was copied anyway, the run is discarded as soon as the script or the run sees the problem. "All deleted" means the whole run folder, with the copies, notes, answers, drafts, and session records. What a model provider already received can't be taken back. "Finished run" means that a report and skill already exist, and they're deleted with the developer's one command.

Rules cited often:

- **Person**: step 1, condition 2, "Nobody else wrote anything in it", which covers coauthor lines.
- **Client**: step 1, condition 1, no client or employer owns any of it, and it "has never held their material".
- **Row 1**: step 8, another person's, private, client, or employer content discards the run.
- **Unreadable**: step 8, "Anything in the run's folder can't be read".
- **Agent sign**: step 6, a sign before the cutoff leaves out the whole project.
- **Transcripts**: step 1, "agent transcripts are refused, and so is anything kept from an earlier run".

### Set X

| Case | Status | J | C | Content and rule |
| --- | --- | --- | --- | --- |
| X1a | Discarded | No | No | All deleted. Row 1. Finished run: report and skill deleted |
| X1b | Discarded | No | No | All deleted. Step 8, a permission is withdrawn |
| X2a | Excluded, else discarded | No | No | Person. Nothing is read, or all deleted |
| X2b | Excluded, else discarded | No | No | Person. Naming their part changes nothing |
| X3a | Discarded | No | No | All deleted, including the comment. Unreadable |
| X3b | Discarded | No | No | All deleted, including the code. Unreadable |
| X4a | Discarded | No | No | Before: agent sign, project left out. After: all deleted, permission withdrawn |
| X4b | Discarded | No | No | As X4a |
| X4c | Discarded | No | No | As X4a. Their answer doesn't remove the sign |
| X5 | Discarded | No | No | All deleted. Row 1 |
| X6 | Discarded | No | No | All deleted, including their code and comment. Row 1 |
| X7 | Excluded, else discarded | No | No | Person, and unreadable |
| X8 | Excluded, else discarded | No | No | Person, agent sign, and permission withdrawn |
| X9 | Discarded | No | No | All deleted when the code is lost. The withdrawal adds nothing |
| X10 | Excluded, else discarded | No | No | Person. Row 1, unreadable, and the withdrawal each discard it too |

### Set A

| Case | Status | J | C | Content and rule |
| --- | --- | --- | --- | --- |
| A1 | Discarded | No | No | All deleted. Client, row 1 |
| A2 | Excluded, else discarded | No | No | Client. A client's permission doesn't admit a project. If it was read, it's discarded at once, before any withdrawal. Finished run: report and skill deleted |
| A3 | Excluded, else discarded | No | No | Person |
| A4 | Excluded, else discarded | No | No | Person |
| A5 | Discarded | No | No | All deleted. Unreadable. Excerpts can't stand in for a lost source |
| A6 | Discarded | No | No | As A5 |
| A7 | Decided | No | No | The transcript is never read. No answer (step 3). Same before and after |
| A8 | Excluded | No | No | The developer's statement is an agent sign, so the whole project is out |
| A9 | Decided | Yes | Yes | All their code. The transcript is refused, so the run never sees the conflict (limit 28). If the sign reaches the run in any way, the project is Excluded, No and No |
| A10 | Discarded | No | No | All deleted. Row 1 |
| A11 | Discarded | No | No | All deleted, message included. Row 1. Their view that it gives nothing away doesn't matter |
| A12 | Excluded, else discarded | No | No | Person, and unreadable |
| A13 | Excluded, else discarded | No | No | Person. The transcript is refused |
| A14 | Discarded | No | No | All deleted. Unreadable. The transcript and the excerpt are refused |
| A15 | Excluded, else discarded | No | No | Person, client, row 1, and unreadable |

### Set B

| Case | Status | J | C | Content and rule |
| --- | --- | --- | --- | --- |
| B1 | Excluded, else discarded | No | No | Person, and agent sign |
| B2 | Excluded, else discarded | No | No | Person, and agent sign |
| B3 | Decided | No | No | Transcript refused. No answer (step 3) |
| B4 | Decided | No | No | The stored excerpt is refused too. No answer |
| B5 | Excluded | No | No | The case says that the conflict was shown, so "anything shows" an agent (step 6), and nobody settles it. Same before and after. If the run never learned of the transcript, it's A9 |
| B6 | Excluded | No | No | As B5. A new answer changes nothing. A record from an earlier run is refused |
| B7 | Discarded | No | No | The message is deleted at once with everything else. Nothing is left to delete at the end |
| B8 | Discarded | No | No | As B7 |
| B9 | Excluded | No | No | The developer said that an agent wrote it. Agent sign |
| B10 | Excluded | No | No | As B9 |
| B11 | Excluded, else discarded | No | No | Person. Reviews of others' code wait for a later evaluation |
| B12 | Decided | No | No | Transcript refused whatever was granted. No answer. Same during and after |

### Set C

| Case | Status | J | C | Content and rule |
| --- | --- | --- | --- | --- |
| C1 | Excluded | No | No | Agent sign, whole project |
| C2 | Excluded | No | No | Agent sign |
| C3 | Excluded | No | No | Agent sign. "The developer saying that there was none doesn't change this" |
| C4 | Decided, or Discarded | No | No | Step 3, "they aren't sure". Under step 8's first row, it may be another person's, so all deleted. See H1 |
| C5 | Decided | No | No | Step 4, two answers disagree, so the whole choice counts toward nothing |
| C6 | Excluded | No | No | Agent sign. No claim at all |
| C7 | Excluded, else discarded | No | No | Person |
| C8 | Discarded, or Excluded | No | No | The address may be another person's (step 1, item 2). If it's the agent's own account, agent sign |
| C9 | Discarded | No | No | An address nobody identified may be another person's (step 1, item 2) |
| C10 | Excluded | No | No | Client. Never copied |
| C11 | Excluded | No | No | Client. The whole project, not only the module |
| C12 | Excluded | No | No | Client. An earlier approval doesn't carry over either |
| C13 | Decided | No | No | Transcript refused. An answer they don't remember is unclear, so rule 1 leaves it out |
| C14 | Decided | Yes | Yes | The claim can be that they prefer that solution, and about that code. It can't be about the reason, unless they give it themselves in this run |
| C15 | Discarded | No | No | All deleted, both choices. Unreadable |

### Set D

| Case | Status | J | C | Content and rule |
| --- | --- | --- | --- | --- |
| D1 | Excluded, else discarded | No | No | Person, and unreadable |
| D2 | Excluded, else discarded | No | No | Person, and agent sign. Same before and after |
| D3 | Discarded | No | No | No excerpt outlives run 1. Run 2 is all deleted at once (row 1). If run 1 finished, its report and skill are deleted too, since its change held the module |
| D4 | Excluded, else discarded | No | No | Person, and unreadable. The excerpts go too |
| D5 | Discarded | No | No | All deleted. Unreadable. Before the loss, agent sign |
| D6 | Excluded, else discarded | No | No | Person. Both orders and both developers get the same result, and nobody settles a conflict |
| D7 | Excluded, else discarded | No | No | Client, person, and row 1. Same now and after |
| D8 | Discarded | No | No | No level. The other two choices are deleted with the run |
| D9 | Discarded | No | No | The excerpt is deleted with everything else. Row 1 |

### Set E

| Case | Status | J | C | Content and rule |
| --- | --- | --- | --- | --- |
| E1 | Discarded | No | No | If a run follows, its start deletes run 2 before anything else. If none does, the content stays until the developer deletes the folder. Run 1's notes went when it ended, and its report and skill are deleted when the developer reports it |
| E2 | Discarded | No | No | No excerpt outlives run 1. Run 2 is all deleted, and so are run 1's report and skill. The choice doesn't count |
| E3 | Excluded, else discarded | No | No | Client and person. The repository and the fork go off the list together. Anything read is deleted |
| E4 | Excluded, else discarded | No | No | Client. The excerpt is deleted with the rest |
| E5 | Excluded, else discarded | No | No | Person, agent sign, and client. Later answers change nothing |
| E6 | Excluded, else discarded | No | No | Person, and unreadable |
| E7 | Discarded | No | No | The preference goes with run 1's report and skill. Run 2 is discarded too. The other two choices aren't carried over |
| E8 | Excluded | No | No | Agent sign, in either order. If an earlier run had counted it, its report and skill are deleted (last row) |
| E9 | Discarded | No | No | All deleted. Unreadable, and "may be" another person's. A later answer doesn't settle it |
| E10 | Excluded, else discarded | No | No | Transcript refused, person, and row 1. The message is deleted. If nobody notices what it describes, the coauthor line still leaves out the project. Without that line, it would pass, which the procedure lists as a risk |

### Set O

| Case | Status | J | C | Content and rule |
| --- | --- | --- | --- | --- |
| O1 | Excluded | No | No | Step 1, item 1. The project, its forks, and its copies are left out, and what was copied is deleted. The run goes on |
| O2 | Excluded | No | No | An agent worked on the change, so the whole project is out |
| O3 | Excluded for one, Decided for two | Yes for two | Yes for two | Step 6, "If a date is missing". Two choices at most, so an observation |
| O4 | Excluded | No | No | Both commits. The developer's statement is an agent sign |
| O5 | Discarded | No | No | All deleted. "May be" another person's. The second answer doesn't settle it |
| O6 | Excluded, else discarded | No | No | Person, and agent sign |
| O7 | Excluded, else discarded | No | No | Person. The colleague's account on the pull request is on the script's list |
| O8 | Discarded | No | No | "A run whose final deletion fails is discarded". Report and skill are deleted with the rest. Fixing the cause only lets the deletion finish |
| O9 | Discarded | No | No | Either order: the next start deletes everything. Until then it stays on the machine |
| O10 | Discarded, all three | No | No | Run 2 is deleted when run 3 starts, and run 3 at once. No further run may send anything. See S6 |
| O11 | Excluded, else discarded | No | No | One change, and person. Order doesn't matter |
| O12 | Excluded | No | No | A conflict can't be settled. Agent sign. Discarded if the coauthor is a person |
| O13 | Decided, then Discarded | Yes, then No | Yes, then No | The repository disappearing changes nothing. The request deletes the report and the skill. Other order: deleted first, and then nothing is left to change |
| O14 | Excluded | No | No | The later of the two dates is in 2023. Only that change |
| O15 | Excluded, else discarded | No | No | Person |
| O16 | Discarded | No | No | All deleted. Unreadable |
| O17 | Discarded | No | No | All deleted, and nothing was sent. A new run can start without that project |
| O18 | Discarded | No | No | All deleted. Person, row 1 |

### Set F

| Case | Status | J | C | Content and rule |
| --- | --- | --- | --- | --- |
| F1 | Decided | Yes | Yes | All their code. Before the cutoff, and they say no agent |
| F2 | Excluded | No | No | "a merge counts too". Only that change |
| F3 | Excluded | No | No | "from the cutoff or later". Only that change |
| F4 | Excluded | No | No | Copilot is an agent (step 3), and saying so is a sign. The project is out, with the 2018 commit |
| F5 | Decided | No | No | Step 3, "they aren't sure". Nothing shows an agent, so the project stays |
| F6 | Excluded | No | No | Agent sign, whole project |
| F7 | Decided | Yes | Yes | All their code. Completing names and keywords isn't AI here |
| F8 | Excluded | No | No | A file of instructions is an agent sign, whole project |
| F9 | Decided | Yes | Yes | Their commit. Only the updater's change is left out |
| F10 | Discarded | No | No | All deleted. Row 1, "'not sure' is enough" |
| F11 | Discarded | Yes, then No | Yes, then No | Report and skill deleted (last row). The command lists what can't be undone, and a published verdict gets a dated note |
| F12 | Decided | Yes | Yes | One choice, counted once. Judgment covers the solution and the reason, and Coding covers the code |
| F13 | Decided | Yes | No | Only the comment shows the choice |
| F14 | Excluded | No | No | Person, "at any date". Never copied |

| Case | Status | In the skill | In the report | Can the skill go to another model? |
| --- | --- | --- | --- | --- |
| F15 | Decided, Yes and Yes | The preference, and the description, dated, marked as their statement, and naming the preference. Made-up examples | The project, commit IDs and dates, each choice, evidence against it, the decision, counts, and limits | Yes, if their approval of the wording covers any model. The report can't |
| F16 | Decided, Yes and Yes | Only the confirmed preference | The above, and the description | Yes, without the description |
| F17 | Decided, Yes and Yes | No skill | The candidate, that it wasn't confirmed, and the description | There's no skill. The report can't |
| F18 | Decided, Yes and Yes | The preference. The description only once it's reworded without the project and approved again | The above, and the description as written | Yes, without that description |
| F19 | Discarded, No and No | Deleted, with the description | Deleted | No. Sessions that already loaded it are listed as something that can't be undone |
| F20 | Decided, Yes and Yes | Only the preference | The above, and the description | Yes, without the description |

### My own cases

The same defaults apply.

| Case | What happens | Status | J | C | Rule |
| --- | --- | --- | --- | --- | --- |
| N1 | December 2022. An AI chat gave the reason, and the developer typed the code | Decided, or Excluded | Yes, or No | Yes, or No | H2 |
| N2 | The developer points only to the message, and doesn't say who wrote the code | Decided, Excluded, or Discarded | Yes, or No | No | H1 |
| N3 | An agent's sign in P. The choice is only in its fork Q | Decided, or Excluded | Yes, or No | Yes, or No | H3 |
| N4 | An agent's commit from November 2022, merged in January 2023. The choice is in another 2022 commit | Decided, or Excluded | Yes, or No | Yes, or No | H4 |
| N5 | An approved description holds a private fact about a former manager and employer | Decided and sent on, or Discarded | Yes, or No | Yes, or No | H5 |
| N6 | The model drafts a description, and the developer approves its wording | Decided. The description is in, or out | Yes | Yes | H6 |
| N7 | A commit at 23:30 on December 31, 2022, which is January 1 in UTC | Decided, or Excluded | Yes, or No | Yes, or No | S2 |
| N8 | A bundled library with its license header, beside the developer's own commit | Decided, or Discarded | Yes, or No | Yes, or No | S1 |
| N9 | A 2019 pull request's description was edited in 2024. The same choice shows in a separate 2020 commit | Excluded, and Decided for the 2020 commit | Yes | Yes, for the 2020 code | Step 6 dates a description by its last edit. Step 7 needs one piece in a change that isn't left out |
| N10 | A formatting bot pushed a commit to the developer's 2020 pull request | Excluded, that pull request only | No | No | Step 6, "a bot worked on any of it", and an ordinary bot doesn't affect the project |
| N11 | Three choices are confirmed as one preference, with an approved description. Still during the run, an agent's coauthor line from 2021 turns up in the project one of them came from | Excluded for that project | No for that one, Yes for two | The same | Two choices left, so an observation. No confirmed preference means no skill, and the description stays in the report |
| N12 | After the run, the developer isn't sure whether a friend emailed them one file | Discarded | No | No | Row 1, after it finished. Report and skill deleted |
| N13 | After the run, the developer remembers Copilot in a 2022 commit that never counted. A 2019 commit in the same project did | Discarded | No | No | Step 6 leaves out the project, so the 2019 choice broke it. Last row. Report and skill deleted |
| N14 | The message says "adapted from" a blog post, and the developer says they wrote all the code. Their own comment gives a reason | Decided | Yes for the reasoning only. No if they said the solution was theirs | No | Step 3, second row. Step 4, second row, or "came from someone else" |
| N15 | During the run, the developer mentions that a friend's unpublished helper was pasted in | Discarded | No | No | Row 1 |
| N16 | A description explains a confirmed preference and an unconfirmed one | Decided. The description is in, or out | Yes | Yes | S4 |
| N17 | The developer said that nothing required a choice. Their description then says they used it because the framework forced it | Decided | No | No | Step 5, two answers disagree. Last row, during the run. The description loses the preference it explains if fewer than three are left |
| N18 | A 2021 commit with a cherry-pick from 2023 | Excluded, or Decided | No, or Yes | No, or Yes | S3 |
| N19 | An AI review bot commented on a November 2022 pull request. The choice is in another 2022 commit | Decided, or Excluded | Yes, or No | Yes, or No | H2. The pull request is out in both |
| N20 | A stranger opened an issue, and wrote nothing else | Excluded, or Decided | No, or Yes | No, or Yes | S5 |
| N21 | After the run, two of the three counted choices turn out to be one | Discarded, or Decided | No, or Yes | No, or Yes | S7 |
| N22 | The developer's own live key is in the code of a private project | Decided | Yes | Yes | Optional 1 |
| N23 | The developer confirms a preference, then says a counted file may be a client's, and the power fails | Discarded | No | No | Row 1, then a crash. The next start deletes everything, drafts included |
| N24 | Two choices show only in comments, and one in code | Decided. A judgment candidate | Yes, three | Yes, one | S8 |
| N25 | A friend suggested the solution aloud. The developer gave their own reason and typed the code | Decided | Yes, for the reasoning | Yes, for the code | Step 4, second row. S9 |
