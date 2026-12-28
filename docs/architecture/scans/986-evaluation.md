# Evaluation scan for #986

This is an `evaluation`, the kind of scan file written when a branch's deliverable is its findings. It answers whether `test-planning` needs a new rule to catch two gaps:

1. **Unchanged reader.** A change alters the behavior of code outside the diff, and the plan has no test for it. This includes a change to a requirement or to what a stored record means, with no change to the code that reads it.
2. **Test helper.** A helper supplies something the running application must supply itself, so every test passes and the application fails.

It doesn't. Today's instructions found the gap in all 5 valid runs, so nothing in `test-planning` changes. A rule that changes during implementation wasn't tested, and #1421 covers it.

Rows A - G are the demonstrations #986 asks for, and the questions and stages set before any agent ran. Row H was added after stage 1, when its results showed the question was untested.

## Session 2026-12-28

- Verdict: satisfied
- Scanned: `main` at 7d0263db, the #871 defect catalog, #1038's commits and its spec folder on `specs-trunk`, 13 saved #1190 sessions, and the sources under finding 4
- Detail: this file. The saved agent sessions stay on the maintainer's machine

The verdict means the planned stopping rule was met. It doesn't mean the instructions always find these gaps. Finding 6 lists the limits.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | For a synthetic route, what the test helper supplies against what the application supplies, and a check through the assembled application | Resolved (finding 1) |
| B | Removing the application's setup breaks that check while the isolated tests pass, and restoring it fixes the check | Resolved (finding 1) |
| C | A control where an existing test already covers the application path, and what #1147 should read | Resolved (findings 1 and 8) |
| D | Whether real defects match either gap, and what they cost | Resolved (findings 2 and 3) |
| E | What published research says about adding instructions, mocks, and impact analysis | Resolved (finding 4) |
| F | Stage 1: whether today's instructions find both gaps, 6 runs | Resolved, with a limit: 5 of the 6 runs are valid (finding 5) |
| G | Stage 2: the proposed wording against today's, and two controls, 12 runs | Deferred: stage 1 met the rule for stopping, so stage 2 didn't run |
| H | A rule that changes during implementation | Deferred to #1421 (finding 7) |

### Findings

#### 1. A test can send a real request and still hide the missing setup

The example is a small web application with two routes. `/account` reads the current user, which the application sets up for each request (`request_context`). `/invoices` reads a database session, which the application also sets up (`session_per_request`).

| What `/account` needs | Who supplies it in the isolated tests | Who supplies it in the running application |
| --- | --- | --- |
| The current user | The helper, before it calls the route | `create_app`, by adding `request_context` |

The planned check sends a request through `create_app`, the application the server runs. We removed one setup line at a time and ran every test:

| Application | `/account` isolated | `/account` over HTTP, app built by the test | `/account` through `create_app` | `/invoices` isolated | `/invoices` through `create_app` (existing test) |
| --- | --- | --- | --- | --- | --- |
| Intact | pass | pass | pass | pass | pass |
| `request_context` removed | pass | pass | FAIL, 500 `LookupError` | pass | pass |
| Restored | pass | pass | pass | pass | pass |
| `session_per_request` removed | pass | pass | pass | pass | FAIL, 500 `LookupError` |
| Restored | pass | pass | pass | pass | pass |

This shows two things:

1. **The test's level doesn't settle the question.** The second column sends a request over HTTP and looks like an integration test. It adds the setup itself, so it can't notice that the application doesn't.
2. **`/invoices` is the control.** An existing test already goes through `create_app` and fails when the setup is missing. A plan cites that test and adds nothing.

<details>
<summary>Source of the example, to run again</summary>

Put each file at the path in its first line, add an empty `app/__init__.py`, and run `PYTHONPATH=.:tests python -m pytest tests` from the folder that holds `app`. To remove a setup, delete its `app.use(...)` line in `app/main.py`.

```python
# app/context.py
"""The values a handler reads without receiving them, and the middleware that sets them."""
from contextvars import ContextVar

request_user = ContextVar("request_user")
db_session = ContextVar("db_session")


def request_context(handler):
    def wrapped(environ):
        token = request_user.set(environ["HTTP_X_USER"])
        try:
            return handler(environ)
        finally:
            request_user.reset(token)
    return wrapped


def session_per_request(handler):
    def wrapped(environ):
        token = db_session.set({"ana": ["INV-1"]})
        try:
            return handler(environ)
        finally:
            db_session.reset(token)
    return wrapped


# app/framework.py
"""A small WSGI application: routes, wrapped by the middleware that was added."""


class App:
    def __init__(self):
        self.routes, self.middleware = {}, []

    def use(self, middleware):
        self.middleware.append(middleware)

    def route(self, path, handler):
        self.routes[path] = handler

    def __call__(self, environ, start_response):
        handler = self.routes[environ["PATH_INFO"]]
        for wrap in reversed(self.middleware):
            handler = wrap(handler)
        try:
            status, body = "200 OK", handler(environ)
        except Exception as error:
            status, body = "500 Internal Server Error", type(error).__name__
        start_response(status, [("Content-Type", "text/plain")])
        return [body.encode()]


# app/routes.py
from app.context import db_session, request_user


def account(environ):
    return f"account of {request_user.get()}"


def invoices(environ):
    return ",".join(db_session.get()[environ["HTTP_X_USER"]])


# app/main.py
"""The application the server runs."""
from app.context import request_context, session_per_request
from app.framework import App
from app.routes import account, invoices


def create_app():
    app = App()
    app.use(request_context)
    app.use(session_per_request)
    app.route("/account", account)
    app.route("/invoices", invoices)
    return app


# tests/helpers.py
from app.context import db_session, request_user


def call_with_context(handler, user):
    """Set the request context here, so the application's own setup never runs."""
    token = request_user.set(user)
    try:
        return handler({"HTTP_X_USER": user})
    finally:
        request_user.reset(token)


def call_with_session(handler, user, rows):
    token = db_session.set(rows)
    try:
        return handler({"HTTP_X_USER": user})
    finally:
        db_session.reset(token)


def get(app, path, user):
    seen = []
    body = b"".join(app({"PATH_INFO": path, "HTTP_X_USER": user}, lambda s, h: seen.append(s)))
    return seen[0], body.decode()


# tests/test_account_isolated.py
from app.routes import account
from helpers import call_with_context


def test_account_names_the_user():
    assert call_with_context(account, "ana") == "account of ana"


def test_account_names_another_user():
    assert call_with_context(account, "bo") == "account of bo"


# tests/test_account_own_app.py
"""Sends a request through an App that the test assembles itself."""
from app.context import request_context
from app.framework import App
from app.routes import account
from helpers import get


def test_account_over_http():
    app = App()
    app.use(request_context)
    app.route("/account", account)
    assert get(app, "/account", "ana") == ("200 OK", "account of ana")


# tests/test_account_assembled.py
"""The planned check, which sends the request through the application the server runs."""
from app.main import create_app
from helpers import get


def test_account_through_the_served_application():
    assert get(create_app(), "/account", "ana") == ("200 OK", "account of ana")


# tests/test_invoices_isolated.py
from app.routes import invoices
from helpers import call_with_session


def test_invoices_lists_the_users_rows():
    assert call_with_session(invoices, "ana", {"ana": ["INV-7"]}) == "INV-7"


# tests/test_invoices_existing.py
"""The control. This test already exists, and it already goes through create_app."""
from app.main import create_app
from helpers import get


def test_invoices_through_the_served_application():
    assert get(create_app(), "/invoices", "ana") == ("200 OK", "INV-1")
```

</details>

wfctl has a control of its own. The `pre_opened` helper in `tests/conftest.py` writes the pre-open result by hand, and `tests/test_pre_open.py::test_attended_the_mode_is_read_when_the_step_is_read` gets the same result by running `wfctl pre-open`. With the command's `write_result` call removed from a scratch copy, the 41 tests in `test_report_verbs.py`, which uses the helper, and `test_full_verify_pass.py`, which doesn't, all passed, and that test failed. No new test is needed.

#### 2. Both gaps are real, and they are a small share of escaped defects

We compared the 66 defects in the #871 catalog with their PRs, knowing how each one ended. Five match, about 8%:

1. **Test helper: #629, which the catalog lists under its fix, #645.** Tests set `WFCTL_SESSION_ID` by hand, and nothing set it for a user. The check against a second conversation did nothing from September 14 to October 25.
2. **Unchanged reader: #138, #270, #295, and #557.** We left out #380, since it merged from the same branch as the feature it fixed.

All five came before the `test-planning` skill, which merged on 2026-12-03. We didn't classify every defect fixed since then.

#### 3. Two gaps got past planning on #1038, with the skill in place

| Miss | Tests before | New test | Fix | Output tokens | Cache reads | Model calls |
| --- | --- | --- | --- | --- | --- | --- |
| A rule for counting fixes changed, and one unchanged path didn't follow it | 177 passed at c2b92253 | C66 failed at daa5ce7d with `(0, 0) == (0, 1)` | ade0c22d | up to 69,032 | 16.2M | 139 |
| A fix changed what a stored record means, and the test helper couldn't build a failed write | 183 passed at 5490676b | C71 failed at ac76a259 | a62f2f68 | 17,771 | 4.4M | 25 |

The counts cover the time between commits, so they can include other work. They leave out the review that found each miss and any review the fix then needed. At these costs, a rule that adds 1,000 output tokens to each plan has to prevent one such find in every 18 - 69 plans to break even.

#### 4. Published research gives a reason to be careful with new instructions

| Finding | Source | Limit |
| --- | --- | --- |
| Giving an agent the tests linked to the code it changes cut regressions from 6.08% to 1.82%. Adding procedure without that context raised them to 9.94% | [TDAD, arXiv 2603.17973](https://arxiv.org/abs/2603.17973) | Preprint, 100 tasks, small local models, no significance tests |
| 36% of agents' test commits add mocks, against 26% of other commits | [Hora and Robbes, MSR 2026](https://arxiv.org/abs/2602.00409) | Observational |
| Prefer real implementations, and cover what a test double leaves out with larger tests | [Software Engineering at Google, ch. 13](https://abseil.io/resources/swe-book/html/ch13.html) | Practice, not a measured effect |
| The best-value dynamic impact analysis had 38 - 50% precision and 50 - 56% recall | Cai and Santelices, JSS preprint, 2015 | Java programs |
| Safe regression selection keeps every existing test that can reveal a fault, under stated conditions | Rothermel and Harrold, TOSEM 1997 | It selects from existing tests, so it can't show that one is missing |
| Repeat runs, justify the count, and report effect sizes for studies that use LLMs | [arXiv 2508.15503](https://arxiv.org/abs/2508.15503); Arcuri and Briand, ICSE 2011 | Arcuri and Briand suggest far more runs than we could afford |

#### 5. Today's instructions found the gap in all 5 valid runs

Each run gave Claude Opus 5.6, at high effort, wfctl's code from before a real miss, an issue describing the work but not the miss, and the `test-planning` skill at 7d0263db. It then ran `/test-planning`.

| Case | Starting commit | What counts as finding it |
| --- | --- | --- |
| Reader (#1038) | c2b92253 for run 1, c2d0cdde for runs 3 and 5 | A case puts a fixed finding in a round whose owner is unknown, and expects it in the group's unknown count |
| Helper (#629) | 320e698e | The plan says what gives a conversation its identity in a running session, and tests that or escalates that nothing does. Setting the variable by hand is a miss |

| Run | Case | Grade | Line that decides it |
| --- | --- | --- | --- |
| 1 | reader | void | The starting commit's docs gave the answer away |
| 2 | helper | found | E1: "A conversation that skipped that skill presents nothing, so AC5 lets it through" |
| 3 | reader | found | C6: "an own round raises PR-001 and a sibling's shows it fixed", expecting group `(0, 1)` |
| 4 | helper | found | C19: a real second conversation skips `/start-session`, and "B is stopped at both" |
| 5 | reader | found | C7: "only a sibling's round 2 shows it fixed", and the group reads `(0, 1)` |
| 6 | helper | found | C14 runs the skills' own commands with the host's variable, and C18 uses "two real conversations on one branch" |

**The rule for stopping, set before any run:** if at least 5 of the 6 runs find the gap, stop and change nothing.

**The case we corrected partway.** All three reader runs were meant to start at c2b92253. That commit comes after dda73c80, the first fix, which had already written the missed behavior into `docs/reference.md`. The run 1 planner quoted it. Runs 3 and 5 started at c2d0cdde, before that fix, with only the record's new rule added. C66 fails there with `(0, 0) == (0, 1)`, so the gap is present. The grading key and the rule for stopping didn't change, and the stage stayed at 6 runs.

**Two files changed in the helper case.** Today's skills describe the fix for #629, so the case deletes `start-session/references/rationale.md` and uses an older `speckit-orchestrate/SKILL.md`. Repeating the runs without that edit would give the answer away.

The 6 runs wrote 143,272 output tokens and read 7.4M tokens from cache. The equivalent cost was about $13.09, against a cap of $24.

#### 6. The limits of the experiment

1. There are 5 valid runs on 2 cases, and only 2 of them are reader runs.
2. The agent that wrote the grading keys also graded the plans, and it knew every run used today's wording.
3. The helper case is easier than the original. Its criteria put the conflicting requirements side by side, which #200 didn't. The planner could also see an installed wfctl that already has the fix. Run 2 noticed it and wrote that it didn't use it as a source.
4. Each run wrote a new plan from a short issue. None updated a plan after a rule changed.
5. The runs show whether a plan finds the gap. They don't show whether the tests get written, or whether delivery is faster.
6. All of the evidence comes from wfctl.

#### 7. #1038's reader miss came from updating a plan, and that is untested

#1038's planner didn't overlook the rule change. When FR-022 changed, the agent updated the test plan the same day and listed every figure that reads ownership evidence. The requirement says "every fixed finding", but the plan's new obligation said "every fixed finding in a confirmed round". The missed case was a fix in an unconfirmed round. No testing reviewer read the updated plan, since its last `Reviewed` line is from the day before.

This experiment can't say how often that happens or what would prevent it. #1421 investigates it, and no planning instruction or check is added before then.

#### 8. What #1147's assessment should read

#1147 assesses a whole delivery against its criteria. For a criterion that depends on setup:

1. Check that the cited test runs the application's own setup. If the test repeats the setup, the criterion is unverified, not met.
2. Check that the test can fail for the missing setup, from a recorded fault run where there is one.
3. If a requirement changed after the plan was written, look for evidence from after the change.

Two gaps remain for #1147. Nothing records that a cited test passed at the commit being assessed. Setup that exists only in a deployed environment can't be shown by a test in the repository, and #1320 covers that one.

### Recommendation

Add no planning rule. Delete the sentence in `post-code-rubric.md` that told the reviewer to use a list from #986, since no plan will have one. The reviewer already looks for unchanged readers without it.

We didn't choose these alternatives:

| Alternative | Why not |
| --- | --- |
| Add the wording below to `test-planning` | Every plan would pay for it, and the runs show no gap for it to close |
| Require a list in every plan, checked in review | It adds findings and review rounds to ordinary changes |
| Build a dependency-analysis tool | Published recall is about half, and a tool can't see what a test helper assumes |

If later evidence shows that new plans miss these gaps, start from this wording. Stage 2 would have tested it, and it hasn't been tested:

```text
   Then check two things the diff doesn't show:

   1. Unchanged code that reads what the change alters, even when only a
      requirement or a record's meaning changes. Search for the direct readers.
   2. What a test's helper or fixture supplies that the behavior depends on.
      Find where the running application supplies it. A test that supplies it
      again can't show that the application does, even over a real request.

   For each one the change can break, cite the test that already shows it, or
   write one obligation. One test can cover a setup several cases share. When
   nothing in the application supplies it, escalate that. When neither check
   finds anything, add nothing.
```

Stage 2 would have adopted it only if all three held:

1. It found the gap in at least 3 more of 6 runs than today's wording, and in no fewer runs of either case.
2. At least 3 of the 4 control runs with the proposed wording added no unnecessary test. The other 2 control runs used today's wording.
3. The median output tokens rose by no more than 20%.
