# Drafted changes to #1438's criteria

Status: approved by the maintainer and applied to the issue on 2026-12-28. This file keeps the old wording. The maintainer changed criteria 2 to 6 again later that day, and the issue and `spec.md` have the current text.

On 2026-12-28, the maintainer narrowed the first version: "Defer support for professional history, mixed sources, and evidence reuse across runs." Two of the seven criteria get smaller as a result. The other five stay as they are.

## Criterion 2: a withdrawn permission deletes the run

**Before:**

> Apply #1371's approved rules. Enforce separate access, model analysis, storage and publication permissions. Test denied access, unexpected private content, coauthors, missing code and withdrawn permissions, including effects on derived guidance. No real evidence or private output enters a repository, managed skill directory, synced folder or public report.

**After:**

> Apply #1371's approved rules. Enforce separate access, model analysis, storage and publication permissions. Test denied access, unexpected private content, coauthors, missing code and withdrawn permissions. Unexpected private content or a withdrawn permission deletes the whole run, including its report and guidance. No real evidence or private output enters a repository, managed skill directory, synced folder or public report.

## Criterion 6: rejections last for one run

**Before**, in its last sentence:

> Regeneration preserves rejections and handles withdrawn evidence.

**After:**

> A rejected rule stays rejected for the rest of the run. Each run starts from nothing, and remembering rejections across runs is deferred.

## Additions under "Priority and boundaries"

These aren't criteria. The issue now also says:

1. What the first version reads, and which four capabilities are deferred. #1302's long-term goal still includes them.
2. A new run starts from nothing, but a finished `SKILL.md` stays usable in later coding sessions while its run's permissions hold. Another model needs no new permission if the file holds only approved guidance that's authorized for that use. That doesn't extend to the report, the evidence, or private project information.
3. Real history waits until a run on made-up history shows that the agent's sessions stay in the run's folder and are deleted when it ends.

The maintainer asked for the second and third when they approved the wording.

#1302 has its own criterion on keeping rejections. #1371's scope file defers that one too, and #1302 itself hasn't changed.