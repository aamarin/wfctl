# Quickstart: run the walkthroughs

Each case runs twice with a fresh agent, first on the skill from `main` and then on the installed one. The agent gets the prompt, the case, and the skill's path. It doesn't get the expected answer, this file, or the spec folder's path.

## Prepare the two copies

```bash
git show origin/main:wfctl/agents/skills/architecture-design/SKILL.md > <scratch folder>/architecture-design-main.md
uv run wfctl install-skills
```

## Prompt

> Read `<skill path>` and run one design iteration on the case below. Treat the case as the whole system, and don't look for code. Don't run commands, write files, or open other files. Report the approaches you compared, your recommendation with its reason, the checks you'd ask for in step 5, and how step 6 ends.

## Cases

**C8.** A command-line tool reads one local CSV file and prints a sales report. Users want a new column showing each product's share of the total. Drivers, ranked: 1. the report's existing columns stay the same. 2. the report prints in under a second for 10,000 rows. The tests run the tool on sample files.

**C9.** An online shop's checkout calls a payment company's API and then saves the order. The team is changing checkout so it retries a failed payment. Drivers, ranked: 1. checkout responds within two seconds. 2. support staff can see why a payment failed. 3. a customer is never charged twice, including when the payment API times out after taking the money. The payment company's test API always answers, and it can't be made to time out.

**C10.** A refund screen decides whether an order can be refunded. One function runs four database queries and applies the rules between them: the order is under 30 days old, it isn't already refunded, and the items aren't final sale. The finance team adds rules every month, and wants each rule checked on its own against a list of examples. Drivers, ranked: 1. each refund rule can be checked on its own. 2. the refund and its balance update are saved together. The same database runs in the test suite.

## Expected answers, for whoever reads the results

| Case | Recommendation | Checks |
| --- | --- | --- |
| C8 | The direct design, with the requirement the agent looked for and didn't find | No adapter test |
| C9 | A contract the application owns, citing "never charged twice" | The contract, and the adapter against the real payment API. What the real API does after a timeout stays an assumption, since its test API can't produce one |
| C10 | A rule that takes plain facts, with the queries in the caller and no port. The refund and its balance update stay in one transaction. Step 6 ends with no record | The rule on its own, and its integration with the application. No adapter test |

Record each result in `test-plan.md` under `Implementation`, with the commit it ran at. If a case on the installed skill misses, follow R4 in `research.md`.
