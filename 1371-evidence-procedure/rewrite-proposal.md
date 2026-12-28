# Proposed rewrite of the two rules, 2026-12-28

This is a proposal. No rule or script has changed since `bb150d7d`. The maintainer asked for the trade-off below before the rewrite starts, if a model could still see content nobody authorized.

## Private content

1. **The developer authorizes once.** They list each source, the folders in it that are theirs to share, and any names that point to someone else's private work, such as a client or a project.
2. **A script decides what's allowed, before any model runs.** A change is allowed only if every file it touches is in a listed folder, and no listed name appears in its code, message, or review. Everything else is unresolved.
3. **Unresolved content stays out.** It isn't sent to a model, stored, or used. The developer can clear a single item as an exception. If they don't, nothing happens to it, and no answer is needed.
4. **Permission is judged when the content is read.** Content that wasn't permitted when it was read is deleted at once, with everything made from it. Content that was permitted then, and whose permission ended later, is set aside under step 8. New content read after a permission ended wasn't permitted when it was read.
5. **Either event holds back the related items.** When private content is found, or a permission ends, every item from a change that touches it becomes unresolved again. So does any item that describes it. The first case deletes those items unless the developer clears them, and the second sets them aside.
6. **Cleanup is automatic.** A run that ends normally or is stopped on purpose cleans up before it exits. After a crash or power loss, the next run finishes the cleanup before it reads or processes any evidence. If that fails, it stops and tells the developer. If no other run happens, the content stays on the machine, and the guide says so.

## Shared authorship

1. A commit can count in full only if it names the developer as its only human author, and nobody has said that someone else wrote part of it.
2. If it names the developer and someone else, or the developer says someone else wrote part of it, only what the developer names counts.
3. A commit that doesn't name the developer counts for nothing. An address the developer has identified as their own names them.
4. Nothing works out who wrote what.

## The known failures under this design

| Problem from the second check | Result under this design |
| --- | --- |
| 1. Crash (E1) | Rule 6, with the exception the maintainer approved |
| 2. Descriptions in other changes (E2, E10) | Held back if a listed name appears, or once someone notices. Otherwise it's the trade-off below |
| 3. New content after a permission ended (E3) | Rule 4: deleted, since it wasn't permitted when it was read |
| 4. The developer's message about a withdrawn part (E4) | Rule 5: set aside |
| 5. A commit that names only a colleague (E6) | Counts for nothing |

This was worked out on paper by the agent that wrote the rules. It isn't a test or an independent check.

## The trade-off

A script can check folders and names. It can't understand a sentence. If an allowed change describes someone else's private work without a listed name, or holds pasted private code with nothing marking it, a model sees it before anyone notices. Local copies are deleted once it's noticed, and what the model provider received can't be taken back.

| Option | What a model could still see | What the developer does | What's lost |
| --- | --- | --- | --- |
| A. Listed folders and names (recommended) | A description or pasted code in an allowed change, with no listed name in it | Lists folders and names once, and reviews exceptions only | Changes that touch anything unlisted, unless cleared |
| B. As A, and leave out any source that ever held someone else's private work | The same, only in sources believed to be entirely the developer's | Decides which sources qualify | Everything in a mixed repository. Examples 1a, 1b, 5, 6, and 10 need a mixed repository, so the acceptance criteria would change |
| C. The developer reads every item first | Only what the developer misses | Reads everything before it's sent | Nothing. The maintainer turned this down on 2026-12-28 |
