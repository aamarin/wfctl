# Contract: the PR templates and the skill

## Templates

| Section | Shipped template | This repo's template |
| --- | --- | --- |
| Summary | always | always |
| Before / After (under Summary) | omit marker | omit marker |
| Capabilities delivered | omit marker | omit marker |
| Limitations and decisions | omit marker | omit marker |
| Validation | always | always |
| Engineering details | omit marker | always, holds `Needs a spec?` and `Moves a boundary?` outside `<details>` |
| Type of Change | omit marker | not present |
| Related work | always | always |

Checklist, Documentation, Deployment Notes, Additional Context, and Test
Details are gone from both. Deployment actions go in Related work.

## `opening-a-change`

1. Leaves a marked section out when its condition holds, and answers every
   unmarked one, writing N/A where there's nothing to say. A template with no
   markers gets every section answered.
2. Reports only evidence the change's own methods produced, by the
   conditional-reporting table from #1109.
3. Sends unmet criteria, risks, auto-approve decisions, pre-open subjects that
   need a person, and open questions to the section for limitations and
   decisions, then Additional Context, then the last section.
4. Sends test-plan escalations and exemption claims to the section for
   validation, then Test Details.
5. Keeps every disclosure `check-body` requires outside comments and
   `<details>`, and collapses only supporting detail.
6. With no template, states the seven-section default shape.
7. Quotes no template heading line.
