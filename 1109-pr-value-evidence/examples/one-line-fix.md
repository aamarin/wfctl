# Pull Request

## Summary

`wfctl check-body` reads a pull request body and reports a required section that is missing or empty. It counted a `## Summary` heading inside a fenced code block as the real section, so a body could pass with its Summary only quoted as an example, or have the quoted text read in place of the real one. It now skips headings inside fences, and a body whose only `## Summary` sits in a fence is reported as missing it.

### Before / After

| Body | Before | After |
| --- | --- | --- |
| A fenced example `## Summary` above the real one | the example's text is read as the section | the real section is read |
| `## Summary` only inside a fence | section found, check passes | section reported missing |

## Validation

- `tests/test_check_body.py::test_a_summary_heading_inside_a_fence_is_not_the_section` covers both rows of the table above.
- By hand: with the fix reverted, the new test fails on the fenced-only body, which `check-body` accepted as having a Summary.
- Not verified: bodies that use `~~~` fences or fences nested in a list item. The fix and the test cover backtick fences only.

## Engineering details

The fence state was updated after the heading check on the fence's own line instead of before it, so the line that opened a fence was read as outside it. The state now flips first.

### Needs a spec?

No. It fixes an off-by-one in `check-body` and changes no behavior a user was told to rely on.

### Moves a boundary?

No. The fix is inside one function of the module that already owns section parsing, and no record under `docs/architecture/` is touched. No pass was declared inapplicable with `wfctl step none`.

Contexts: none. The change is inside one module and needed no per-context answer.

## Related work

- Closes #9999
