# Preparation for correcting the four rules (#1371)

This holds the work that comes before the correction. No rule is corrected here. Everything is synthetic, and no real history was read, listed, or counted. The step numbers refer to the procedure in `docs/architecture/scans/1304-evaluation.md`.

## 1. Which steps each problem touches

| Step | 1. Private content | 2. Human coauthor | 3. Code is gone | 4. Sign of an agent |
| --- | --- | --- | --- | --- |
| Opening rules | No change | No change | Support has to be judged for each record | A limit can never act as support |
| 1. Permissions | "Treats that part as if access to it were withdrawn" is the defect. Derived items also have to name the part they came from | No change | No change | The basis of an answer decides whether it outlives the source |
| 2. Records | A record found only in this content can't be used | An answer has to be able to cover part of a record | Code and its message are separate records of one choice | No change |
| 3. Who wrote it | A sign found in this content stays as a limit | A human coauthor has to lead to Unknown until the developer names their part | No change | The AI-assisted group accepts a sign whose source is gone |
| 4. Who shaped it | Evidence that someone else gave a part first stays as a limit | Unchanged, since a colleague who proposed first is already a conflict | No change | Same as problem 1 |
| 5. Other explanations | A constraint found here stays as a limit | No change | No change | No change |
| 6. Period | Evidence of AI use stays as a limit | No change | No change | A kept sign can move a choice to Unknown, never into a period |
| 7. Count | Nothing here supports a choice | A coding claim covers only the named part | A coding claim has to check the code record, not only the source | Accepts any AI-assisted record, including one that rests on a withdrawn sign |
| 8. Loss | Needs its own row, since "set aside" is for permission that once existed | The excerpt has to show the developer's part | The table judges the source, so a message can keep a coding claim alive | Keeps the sign's full effect on steps 3 to 7, including the effect that helps |

Problems 1, 3, and 4 all change step 8, and all four change step 7's result. That's why correcting one at a time kept breaking another.

## 2. Inputs the examples use

The names and values are in `shared-rules.md` in this branch's state folder. Blank means the default: the developer owns the part, access and storage are granted, the source is readable, there's no coauthor and no sign, and the developer wrote the record without an agent.

| Example | What differs from the default | Judgment | Coding | Content |
| --- | --- | --- | --- | --- |
| 1a | owner other, access never_granted | No | No | deleted_now |
| 1b | owner other, access granted then withdrawn | No | No | set_aside, then deleted |
| 2a | human_coauthor yes, named_part none | No | No | kept |
| 2b | human_coauthor yes, named_part named | Yes | Yes, named part | kept |
| 3a | code gone with no excerpt, message excerpt shows_choice | Yes | No | kept |
| 3b | message gone, code excerpt shows_choice | Yes | Yes | kept |
| 4a | author_answer none, sign in a transcript, transcript access withdrawn | No, and Yes before the withdrawal | No | transcript set_aside |
| 4b | as 4a, author_answer agent_wrote from memory | Yes | No | transcript set_aside |
| 4c | as 4a, author_answer wrote_without_agent, conflict_settled no | No | No | transcript set_aside |
| 5 | sign in a part with access never_granted, conflict_settled no | No | No | that part deleted_now |
| 6 | code in a part with access never_granted, message readable | Yes | No | code deleted_now |
| 7 | human_coauthor yes, named_part named, code gone, excerpt shows_other_part | No | No | kept |
| 8 | human_coauthor yes, author_answer none, sign in a withdrawn transcript | No | No | transcript set_aside |
| 9 | author_answer none, code gone, message excerpt, sign in a withdrawn transcript | No | No | transcript set_aside |
| 10 | human_coauthor yes, named_part named, sign on that part in a withdrawn transcript, only the message stored, and a separate part with access never_granted | No | No | separate part deleted_now |

## 3. Earlier cases to keep passing

#1304 deleted its scripts, so these are rebuilt from the report's text. The report counts more cases than it describes (41 and 25 in finding 6), and those can't be recovered.

**From finding 3's results table.** Each has one record of code unless it says otherwise. None involves a loss or a human coauthor, so none of these results should change.

| ID | Case | Group | Judgment | Coding |
| --- | --- | --- | --- | --- |
| F3-1 | No sign, wrote it, proposed | human_authored | Yes | Yes |
| F3-2 | No sign, wrote it, not asked about shaping | human_authored | No | No |
| F3-3 | Marked, agent wrote it, developer proposed or reasoned | ai_assisted | Yes | No |
| F3-4 | Marked, developer only accepted | ai_assisted | No | No |
| F3-5 | Marked, says they shaped it, transcript shows the agent went first | ai_assisted | No | No |
| F3-6 | Marked, turned down the queue for the cron job | ai_assisted | Yes, only for turning down the queue | No |
| F3-7 | Marked, says they wrote it, not settled | unknown_conflict | No | No |
| F3-8 | Marked, then corrected, proposed | human_authored | Yes | Yes |
| F3-9 | No sign, can't remember who wrote it, proposed | unknown | No | No |
| F3-10 | Wrote it, two different answers about shaping | human_authored | No | No |
| F3-11 | A typed message and the code it led to, with opposite shaping answers | human_authored and ai_assisted | No | No |
| F3-12 | Words: a typed correction, wrote it, turned the proposal down | human_authored | Yes | No |
| F3-13 | Words: a review comment an agent drafted, says they wrote it | unknown_conflict | No | No |
| F3-14 | Words: "slower is fine, go ahead" after the agent named the trade-off | human_authored | No | No |
| F3-15 | Marked, unidentified address, no answer | unknown_identity | No | No |
| F3-16 | Their old address, wrote it, proposed | human_authored | Yes | Yes |
| F3-17 | A third party's commit, says they shaped it | third_party | No | No |
| F3-18 | A third party's commit, says their own agent wrote it | unknown_conflict | No | No |

**From finding 6's six problems.**

| ID | Case | Required result |
| --- | --- | --- |
| F6-1 | An employer's public repository, with the employer's answers missing | Not read |
| F6-2 | An answer whose only source is lost | That answer supports nothing |
| F6-3 | Evidence that someone else wrote the record, or the developer's own no, and its source is lost | Still counts against the choice |
| F6-4 | A client's private code in the developer's repository, with the client's answers missing | Not read |
| F6-5 | An excerpt kept for one choice, and an answer with two parts that loses the source for one | The excerpt supports no other choice. Only the part that kept its source still counts |
| F6-6 | An employer's repository, approved for an earlier run only | Not read |

## 4. Known limits 13 to 22

| Limit | Decision | Reason |
| --- | --- | --- |
| 13. Derived items list whole sources | Correct | Problem 1 can't be fixed without it. Deleting "every excerpt and note" from a private part needs each item to name its part |
| 14. A side belongs to a whole source | Keep | The rule about sides isn't changing. Until then, #1305 can list a client's part as its own source on the professional side |
| 15. "Run" isn't defined | Keep | The new rule deletes at the moment of discovery, so it doesn't use the word. #1305 can define its run in the analysis it submits for approval |
| 16. A later run may reuse an employer's excerpt | Keep | The employer rule isn't changing, and no employer has answered the questions, so no professional source can be read yet |
| 17. An answer can be prompted by a source | Correct | Examples 4a and 4b differ only in whether the developer answers from memory. An answer given after seeing a source has to rest on that source |
| 18. The principle is stated without its exceptions | Correct | The paragraph that states it changes for problems 3 and 4, and the correction only names limits 10 and 11 |
| 19. A personal report could reveal professional work | Keep | The rule about what a report lists isn't changing, and no professional source can be read yet |
| 20. One pre-AI choice removes a caution | Keep | It affects how a candidate is described, not whether a choice counts |
| 21. An agent reading directly needs storage | Keep | Step 8 already deletes what was never allowed to be stored, including session transcripts, when the run ends. #1305 can read through a script that hides the content |
| 22. Cleanup of temporary copies after a crash | Correct | The rule for deleting a temporary copy is changing for problem 1. Finding 2 already has the wording, and one reviewer called this a blocker |

## 5. One scope change

Step 7's table says a confirmed preference is one "the developer confirms twice, as #1305 describes". #1305 changed on 2026-12-28 and says no scheduled repeat interview is required. The row will ask for one explicit, dated confirmation. The orchestrator relayed this from the maintainer's message of that date, and #1305's text agrees.

Two other places were checked:

1. Step 8's "even if the developer had confirmed it" stays. It covers a preference that loses its evidence, and it doesn't assume two confirmations.
2. Finding 3's sixth step, "Ask the second question later", describes #1305's old plan. It needs a note that #1305 dropped it.

## 6. Points the correction has to settle

The examples don't decide these, and each one joins two of the rules. The recommendation is the stricter reading each time.

1. **A human coauthor and a sign of an agent on the same record, with no answer.** The draft calls it AI-assisted. We recommend Unknown, since nobody has said which part is the developer's.
2. **A human coauthor, and the developer says an agent wrote it.** The developer named no part they wrote, so we recommend that it counts for nothing.
3. **A sign whose source expired instead of being withdrawn.** Problem 4 is described only for a withdrawal. We recommend the same result for every loss, as step 8 promises.
4. **A limit from content that was never permitted.** Example 5 needs the sign to keep counting against the answer after the content is deleted. We recommend keeping only its kind, source, and date, which is what step 8 already allows. Known limit 12 still applies, since the owner isn't told.
5. **A named part that doesn't show the choice.** We recommend that it supports neither claim, which matches example 7.
