# Data model

The change adds no stored state that wfctl reads. It adds one Markdown section an agent writes and agents and people read. Its exact shape is in `contracts/implementation-section.md`.

| Entity | Written by | Read by | Lives in |
| --- | --- | --- | --- |
| Case evidence row | implementing agent, as it commits each test | post-code testing reviewer (#879), code review group, maintainer | `test-plan.md` § Implementation › Case evidence |
| Gap row | implementing agent, after the cases pass | same | `test-plan.md` § Implementation › Gaps |
| Coverage line | implementing agent | same | `test-plan.md` § Implementation |
| Escalation raised by a gap | implementing agent | maintainer | `test-plan.md` § Escalations |

Identity: a case evidence row is keyed by the plan's case id, which never changes (`test-planning` rule 1). A gap row is keyed by `G<n>`, numbered the same way and never reused.

States of one case evidence row:

```
pending ──test written, fails on assertion, committed──► failing commit recorded
   │                                                             │
   │                                    fix committed, test passes
   │                                                             ▼
   └──reused or preserved behavior──────────────────────► passes at <commit>
```
