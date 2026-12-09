# Evaluation scan for #1042

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It checks what defect evidence survives a merged branch's cleanup, proposes a checkpoint and recovery method for incremental defect analysis, and runs that method over a range of `main`. The coverage rows below were committed before the inventory and the sample analysis ran. They split the issue's "Research and design" and "Deliverables" sections, and its "Evidence retention from the first three experiments" section, into the questions they ask.

Nothing here changes a skill, a command, `wfctl.json`, a cleanup step, or a retention policy. Review reports, session state, and transcripts stay where they are. This file names where evidence is kept and what is missing, and doesn't copy it.

## Session 2026-12-09

- Verdict: inconclusive
- Scope: (filled in when the analysis runs)

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | What survived the cleanup of #1101, #1110, and #1106, and what didn't, with each missing item named | Outstanding |
| B | Each loss the issue names (#1101's reviewed plan, #1110's original test plan, #1106's earlier traces, commit `0f30e3ab`) is checked against what is still kept, including local transcripts and unreachable Git objects | Outstanding |
| C | Evidence that exists only on this machine, outside Git and the state repository, is named with how long it lasts | Outstanding |
| D | A checkpoint built on commit identities handles parallel merges, late review evidence, retries, history rewrites, and a partly processed range | Outstanding |
| E | The method runs over a real range of `main` and reproduces | Outstanding |
| F | A range processed in two parts gives the same result as one pass, with nothing counted twice | Outstanding |
| G | Collection cost and analysis cost are measured separately | Outstanding |
| H | The recommendation fits #932's cleanup and #871's and #1088's periodic analysis, and adds no mandatory stage, storage service, automatic skill update, or deletion policy | Outstanding |
| I | The three cases' inventory is shared with #1088 and #1038 rather than built three times | Outstanding |
| J | PFMS is used as a contrasting repository, or the reason it isn't is stated | Outstanding |
| K | No private evidence reaches this repository | Outstanding |
