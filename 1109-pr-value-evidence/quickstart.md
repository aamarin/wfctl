# Quickstart: checking the feature by hand

1. Install the branch's skills: `uv run wfctl install-skills`.
2. Templates: open both templates and confirm the section order and markers
   match `contracts/template-sections.md`. Run `uv run wfctl check config`.
3. Visibility: write a body that names an agent-accepted record only inside
   `<details>`, run `uv run wfctl check-body body.md`, and see the finding.
   Move the slug below `</details>` and see it pass.
4. Doctor: in a scratch repo, write the 0.31.0 template with
   `git show v0.31.0:wfctl/agents/configs/github/.github/pull_request_template.md`,
   run `uv run wfctl doctor`, and see the `ℹ` line with an unchanged exit code.
   Edit one byte and see no line.
5. Skill: write a body for a one-line fix and for #1085 with the installed
   skill, and confirm the fix's body has 4 sections and #1085's unmet 8 of 15
   is named in Summary and detailed under Limitations and decisions. The three
   example bodies stay in the spec folder under `examples/` for the
   maintainer's review, and aren't committed as skill examples.
