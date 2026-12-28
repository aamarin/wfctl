# Result of the third independent check, 2026-12-28

The smaller rules aren't ready for approval. The checker's judgment and coding results match `expected.md` on all 61 cases, going by the reading it picked. Its own new cases and one of the 61 found nine material problems and eight minor ones. The maintainer's instruction is to stop and report, so no rule has changed since `138b18cb`.

## How it ran

- A fresh AI agent read two files: `procedure.md` (the text at `138b18cb`) and `cases.md` (61 cases with no expected results). It isn't a human review.
- Its start-up context mentioned the approval of the smaller rules, the change to examples 4b and 6, and that an earlier check found four gaps. It says that it saw no expected results and didn't use the rest.
- Everything was made up, and no real history was read.

## The nine material problems

The agent that wrote the rules checked each one against the text. All nine are in the wording.

| Problem | Case | Could it cause harm? | Where it came from |
| --- | --- | --- | --- |
| M1. When private content is found, a source that was already taken off the list isn't checked for it | N1 | Yes. A description of the content stays stored until its storage time runs out | This version |
| M2. The developer says what a source holds only once, before the first read | N2 | Yes. Content added later can reach a model | The earlier versions had it too |
| M3. After a withdrawal, content stays until the storage time runs out, even if the owner asked for earlier deletion | N3 | Yes. It's kept longer than the owner allowed | The earlier versions had it too |
| M4. Content that was permitted once, and later turns up in a second source, is either deleted or set aside | E3 | No. Both results are safe | This version |
| M5. If a kept fact is deleted, such as "this commit is shared", a colleague's code can count | N5 | Yes. It credits someone else's work | This version, which dropped an older protection |
| M6. Losing a later record can move a choice into the period before AI | N4 | Yes. A loss makes the evidence look stronger | This version |
| M7. An answer about a constraint can outlive the source it rested on | N7 | Yes. Lost evidence still counts | This version, which dropped an older sentence |
| M8. The question about other sources can wait for the next run | E10 | It delays a deletion. The content isn't used in between | This version |
| M9. A record that's gone from one source and still in another either counts or doesn't | N6 | No. Both results are safe | This version |

The minor problems are m1 to m8 in `report.md`.

The script passed all 116 tests with these problems in the text. It has no label for a deleted fact, a record's date, or the source behind an answer about a constraint, so M5, M6, and M7 were outside what it can check.

## What it shows

1. **The three main rules held.** No case broke leaving out a whole source, counting only the named part of a shared commit, or dropping a choice that loses a permission.
2. **Eight of the nine are about something that happens after the evidence is judged,** such as a loss, a deletion, or private content that turns up later. M2 is about a later run.
3. **This is the third correction in a row that left material problems:** four, then five, then nine. Each one came with a passing script.

## The recommendation

Don't correct the wording a fourth time. Ask whether the first report needs rules for what happens afterward at all. #1305 needs one run over one list of sources. If the first version read only sources that are entirely the developer's, in one run, and threw away the whole result when anything was lost or found, most of these rules wouldn't be needed. Nobody has worked that through or tested it, and it would change agreed requirements, so the maintainer decides.
