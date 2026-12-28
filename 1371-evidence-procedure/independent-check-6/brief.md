# Brief for the independent check, part 1

You didn't write these rules, and nobody has told you what the right results are. Work out what the text says, not what it probably meant.

**Read only two files:** `/tmp/claude-1001/s/766783449164/scratchpad/check6/procedure.md` and `/tmp/claude-1001/s/766783449164/scratchpad/check6/cases.md`. Don't open any other file about this work, in this repository, in `/home/pfms/wfctl-specs`, in `/home/pfms/.local/state`, or on GitHub. That includes issues #1302, #1305, #1371, and #1438, the script and tests for these rules, and earlier reports. If your start-up context already shows something about the expected results, say what it was in the report and don't use it.

**Use made-up data only.** Don't read, list, or count any real history: no commits, authors, pull requests, reviews, or transcripts, in any repository. You need no shell command for this work except to write your report. Don't start another agent, change any other file, commit, push, or post anything. Put no personal information in the report.

## What to do

1. Work out every case in `cases.md` from the procedure alone, in the form that file asks for. Quote or name the rule that decides each one. If the text gives two reasonable readings, give both results.
2. Write at least 15 cases of your own that combine two or more rules, inside what the first evaluation covers. Aim at the places most likely to break: the cutoff date, AI tools that suggest code, a sign of an agent before the cutoff, someone else's writing found during the run, doubt about private content, a mistake found after the run, and descriptions of how the developer thinks.
3. Look for contradictions between steps, and for rules the first evaluation doesn't need.

Put each problem in one of four categories:

| Category | What it means |
| --- | --- |
| VIOLATION | A clear reading of the text gives a harmful result: private content is kept or sent, someone else's or an agent's work is credited to the developer, or a loss makes something count |
| HARMFUL AMBIGUITY | One reasonable reading gives such a result |
| SAFE AMBIGUITY | The text can be read in two ways, and every reading is safe |
| OPTIONAL OR INTENDED | An improvement, or valid evidence left out on purpose |

Leaving out valid evidence isn't a problem, and neither is ending with too little. The known limits at the end of `procedure.md` are already accepted as written or listed as open, so report one only if it's wrong or understated. For each VIOLATION or HARMFUL AMBIGUITY, quote the words, give the case and each reading, say who is harmed and how, and give the smallest fix. Don't inflate a category, and don't soften one.

Write the report to `/tmp/claude-1001/s/766783449164/scratchpad/check6/report-1.md`: a count for each category, the problems, then a table of every case. Your final message gives the four counts and one line for each VIOLATION and HARMFUL AMBIGUITY. A second part follows after that, so stay available.
