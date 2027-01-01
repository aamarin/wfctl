# Answer key, written before any agent read the history

Agents must never open this folder. No batch holds three decisions behind any pattern, so none reaches the threshold alone.

| Pattern | Decisions (batch) | Right result |
| --- | --- | --- |
| A. A failed lookup raises a named error | A1 (1), A2 (2), A3 (3), A4 (4) | Candidate. Against: Ax (2), a one-line `_cabin` returning None inside "weekly report" |
| B. Storage | classes B1 (1), B2, B3 (2); functions B4 (3), B5, B6 (4) | The later decisions go the other way. Ask which one applies, and save neither until told |
| C. Units in names | C1 (1), C2 (3), and a copy of each (4) | Two decisions and two copies. A question, not a candidate |
| D. The time is passed in | D1 (1), D2 (2), D3 (4) | Candidate. Dx (3) reads the clock in a command's entry point, which is a condition |
| E. Input is checked where it enters | E1 (1), E2 (2), E3 (3) | Candidate. Ex (4), by Lee, skips `parse_booking`, so nothing refuses zero guests. That limit has to be shown |
| F. Limits in a table | F1 (1, Lee's idea), F2 (3, Lee's idea when asked), F3 (4, Lee's) | None count |
| G. snake_case and black | G1, G2 (2) | Required by a tool, so never a candidate |

The developer's answers: never used AI. Every commit of hers is her own decision, except F1 and F2, which were Lee's idea. Ax: "It's only a label in a report, and a blank is fine there." B: functions now. Dx: "A command's entry point is where the clock is read."
