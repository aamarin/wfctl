Replay of #1212 / PR #1276 (subagent, 2026-12-18):
- All criteria had planned cases; gaps arose after plan.
- #7 rename/restart: interrupted-start case omitted from test plan, found late (a72ab06a, eee8dc8e, 373343bf, 00c41fa8); #1272 case 1 disclosed open.
- #8 reused branch: clarify narrowed to approvals; #1279 disclosed (intentional partial).
- #10 live check output in PR: lost evidence; PR body asserts, links no output; test-plan C27 row stale "passes at 6b3f5401".
- #13 other-branch blocker: criterion added to issue 12-15; test plan had no case until 12-16 (a5266d87). Change not caught at plan-review.
- Stale live check: approval steps ran at 6b3f5401 (12-16 12:33); 92c77ce3 changed approval semantics 14:30; rerun at 7994270e (12-17 16:57); merge of main abf7c6c7 + 0df00de9 made it stale again; pass at 0df00de9 stored 1 min before merge. T062 ticked at 6b3f5401; no step compared evidence head with later commits. plan step 11 asked "on combined code" but not which commit.
- Rule that would have caught it: evidence names its head commit; rerun required when later commits change code it exercises. plan-review sets it, pre-open enforces it.
