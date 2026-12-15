# Proposed change to the personal reply skill

This is a proposal for `~/.claude/skills/conversation-response-shape/SKILL.md`. Nothing under `~/.claude`
has changed.

The skill asks for a few sentences and one question. In the evaluation, its hook made agents replace a
longer question with a shorter one, and the shorter one often lost the effect, the alternatives, or the
risk. This change lets a decision request keep those parts.

```diff
@@ ## The core rule
 A reply is short, high level, straightforward, and to the point, with no
 filler. It states the point, gives the reason in a sentence, and asks at most
 one question. A few sentences is the normal length.
 
+A reply that asks the user to decide something is the exception on length. It
+says what happens now and who it affects, the realistic alternatives, what you
+recommend and why, and any risk or cost that changes the choice. Then it asks.
+Leave out how the code works. If the project has
+`.agents/skills/start-session/references/asking-the-user.md`, follow it.
+
 This rule wins over every other skill in chat. When a design or review skill
@@ ## One next action
 End with at most one clear next step or question, not a menu of options. If
-nothing is needed from the user, don't ask anything.
+nothing is needed from the user, don't ask anything. Separate approvals are the
+exception: ask for each one as its own question.
```

The hook that checks reply length reads its own limits, so it would also have to allow a longer decision
request. That change isn't drafted here.
