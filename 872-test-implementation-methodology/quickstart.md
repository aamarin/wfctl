# Quickstart: checking the guidance by hand

1. `uv run wfctl install-skills`, then open `.agents/skills/test-planning/references/implementing-the-plan.md` and `.agents/skills/clean-code/references/tests.md` from the installed tree.
2. On this branch, the tests were written against `contracts/implementation-section.md` while the reference was a stub: each test was run, seen to fail on an assertion, and committed before the change. From here, follow the installed `implementing-the-plan.md` for the gap analysis and the rest of the section.
3. Write this branch's `Implementation` section in its `test-plan.md` as you go.
4. Check one recorded failing commit on a clean tree: `git switch --detach <sha>`, run the named test and see it fail with the recorded line, then `git switch -`.
5. Run the coverage command from `AGENTS.md` on the changed tests. This branch changes no Python under `wfctl/`, so the analysis records "found no uncovered decision in the changed lines" and says why.
6. Open the two updated examples under `test-planning/examples/` and check each has the reused, changed, regression, and cross-boundary cases and one gap of each disposition between them.
