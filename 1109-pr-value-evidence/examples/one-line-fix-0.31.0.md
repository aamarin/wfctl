# Pull Request

## Summary

**Context:** `wfctl check-body` reads a pull request body and reports a required section that is missing or empty, such as `## Summary`.

### Before / After

| Body | Before | After |
| --- | --- | --- |
| A fenced example `## Summary` above the real one | the example's text is read as the section | the real section is read |
| `## Summary` only inside a fence | section found, check passes | section reported missing |

**What:** `check-body` no longer treats a heading inside a fenced code block as a section.
**Why:** It did, so a body could pass with its Summary only quoted as an example, or have the quoted text read in place of the real one.
**Impact:** Authors who quote a template in their body get an accurate result, and a body missing its real Summary is reported.

---

## Type of Change

- [x] Bug fix (non-breaking change that fixes an issue)
- [ ] New feature (non-breaking change that adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to change)
- [ ] Documentation update
- [ ] Code refactor/cleanup
- [ ] Performance improvement
- [ ] Testing improvements

## Issue Links

### Closes
- Closes #9999

### Related
- None

## What Changed?

### Changes Made
- The section parser in `wfctl/_sections.py` updates its fence state before it checks a line for a heading, so the line that opens a fence is no longer read as outside it.
- One regression test for a heading inside a fence.

### Implementation Details

The fence state was updated after the heading check on the fence's own line, so that line was read as outside the fence. The state now flips first.

### Trade-offs Considered

None. The fix is one line, and no alternative was weighed.

## How Has This Been Tested?

- [x] Unit tests added/updated
- [ ] Manual testing performed
- [ ] Edge cases considered and tested
- [ ] Tested across the environments/browsers this affects (if applicable)

### Test Details

- `tests/test_check_body.py::test_a_summary_heading_inside_a_fence_is_not_the_section` covers both rows of the table above.
- With the fix reverted, the new test fails on the fenced-only body, which `check-body` accepted as having a Summary.
- Not covered: `~~~` fences and fences nested in a list item.

## Checklist

- [x] My code follows the project's style guidelines
- [x] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [x] My changes generate no new warnings or errors
- [x] I have added tests that prove my fix is effective or that my feature works
- [x] New and existing tests pass locally with my changes
- [ ] Any dependent changes have been merged and published
- [x] Every fully completed issue is under `Closes` with a closing keyword, not only `Related`
- [x] Anything this change turned up in passing is named under Additional Context, with whether it was filed

## Documentation

- [ ] README updated (if needed)
- [ ] Code comments added/updated
- [ ] API documentation updated (if applicable)
- [x] No documentation changes needed

## Deployment Notes

None. Nothing to migrate and no ordering against another PR.

## Additional Context

Nothing turned up in passing. No open questions and no follow-ups.
