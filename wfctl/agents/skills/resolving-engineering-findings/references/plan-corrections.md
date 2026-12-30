# Before you fix a finding on a plan

Read this when `/test-planning` or the revise mode of `/plan-review` has you fix
findings on `test-plan.md` or `plan.md`. It covers only those two files.

A fix can settle its finding and still cause a new one. For example, it can guess
which section an agent will reach, or cite a row that isn't in the file. Check each
fix before you edit the plan, even when there's only one:

1. **Follow it through.** Start where the case it settles starts, and read the
   current text or code at each step until you reach the result. The result
   includes the check that shows it, such as a case in the test plan. If no check
   shows it, say so in your reply.
2. **Open every source it cites.** Confirm that the file, section, or line is
   there, and that it says what the fix says it does.
3. **Read the fixes together.** One can contradict another, or change text that
   another one relies on.
4. **Change a fix that doesn't hold,** and check the new one the same way. That
   includes a fix a reviewer suggested.

Do the same for a fix you add or change later, before you edit for it.

This page doesn't change which findings get fixed, the counts, the order of the
fixes, the approvals, or when to stop.
