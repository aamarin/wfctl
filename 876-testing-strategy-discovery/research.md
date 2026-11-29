# Research: Testing strategy discovery

The spec left no `NEEDS CLARIFICATION` marker, so this file records the facts the
plan depends on, each checked against the repository on 2026-11-28.

## R-001: What a new shipped skill has to pass

- **Decision**: Ship `testing-strategy` as a plain skill folder and a one-line
  command wrapper, and add no entry to any list.
- **Rationale**: Every check that covers shipped skills finds them by glob:
  1. `tests/test_skill_frontmatter.py` allows only `allowed-tools`,
     `argument-hint`, `compatibility`, `description`, `license`, `metadata`, and
     `name` as `SKILL.md` keys, and parses the frontmatter of every Markdown file
     under `wfctl/agents/`, reference files included. A `description` holding
     `: ` or an apostrophe has to be quoted.
  2. `tests/test_skill_cross_references.py` fails when a `references/<file>`
     path named in backticks in `SKILL.md` doesn't exist beside it.
  3. `MANIFEST.in` grafts `wfctl/agents`, so new files ship with no
     `pyproject.toml` change.
  4. `tests/test_skill_attribution.py` checks only skills that end in a
     "Derived from" line. This skill is wfctl's own, so it needs no
     `NOTICES.md` entry.
- **Alternatives considered**: None. These are constraints, not choices.

## R-002: Whether to mirror the skill into `.claude/skills/`

- **Decision**: Don't add `testing-strategy` to `_MIRRORED_SKILLS` in
  `wfctl/cli.py`.
- **Rationale**: The maintainer starts the skill with `/testing-strategy`, and
  the wrapper reaches Claude Code without the mirror. Mirroring is for a skill
  another skill or gate names by `Skill(...)`, and nothing does that yet. Adding
  it would also change `wfctl/cli.py`, which FR-004 rules out, and would put
  the skill on the hand-kept list in `tests/test_install_skills.py`.
- **Alternatives considered**: Mirror it now so #877's planning skill can call
  it by name. We didn't choose this because #877 reads the policy records, not
  this skill, and it can add the entry if it turns out to need one.

## R-003: What `wfctl arch accept` requires of a policy record

- **Decision**: The policy record template carries a `diagram: data-flow`
  frontmatter line, a drawing under `## Boundary`, and a `## Log` section.
- **Rationale**: `accept_blockers` in `wfctl/arch/_records.py` refuses a record
  with no `## Log`, no declared kind, or no drawing under `## Boundary`. The
  record parser reads frontmatter as a plain key-value map and warns on no
  unknown key, so the policy-specific sections (`## Rules`, `## Adds`,
  `## Relaxes`, `## Exemptions`, `## Open decisions`) need no code.
- **Alternatives considered**: An SVG drawing for every policy record, as
  `records-hold-testing-policy` has. We didn't require it because
  `record-drawing-can-be-svg` makes SVG an option, and a fenced block is easier
  for a skill to write in any repository. wfctl's own `testing-policy` uses
  whichever the run produces.

## R-004: Where the notes page sits and why it binds nothing

- **Decision**: `<arch-root>/domain/testing-strategy.md`, with no `Contexts`
  line and no `State: accepted` line.
- **Rationale**: `load_records` globs one level, so a page under `domain/` is
  never a record. The domain-page parser reads only an accepted page with a
  `Contexts` line, so this page can't change the context list either.
- **Alternatives considered**: Keeping the notes in the policy record. We didn't
  choose this because `records-hold-testing-policy` rejects it: every revision of
  the notes would supersede the rules too.

## R-005: How the skill finds the arch root and the contexts

- **Decision**: `SKILL.md` runs `wfctl arch-root` for the folder,
  `wfctl arch context --all` for the accepted records, and reads the domain page
  under `<arch-root>/domain/` for the `Contexts` line. It also reads every
  `<arch-root>/testing-policy*.md` file and its `status` line.
- **Rationale**: `docs/architecture` is only wfctl's default, and a repository
  can declare `arch_root` anywhere. Ten shipped skills already call these
  commands from `SKILL.md`, which is the shape `876-skill-has-no-adapter`
  chose. `wfctl arch context` counts proposed records but never lists them
  (`in_force` in `wfctl/arch/_records.py`). As a result, a skill that read only
  `arch context` would miss its own proposed draft and write a second one beside
  it, which FR-014 rules out. Reading the files is also how the skill finds an
  accepted record that an accepted revision supersedes (R-008).
- **Alternatives considered**: Hard-coding `docs/architecture`. We didn't choose
  this because it breaks in any repository that declares another root.

## R-006: How the skill's text is checked

- **Decision**: Add `tests/test_testing_strategy_skill.py` with structural
  checks over the shipped skill and over the policy records and notes page this
  branch commits for wfctl. Exercise the skill by running it, as AGENTS.md asks
  for any change under `wfctl/agents/`.
- **Rationale**: The suite checks that skills ship and cross-reference
  correctly, not that they read well. `a-rule-is-expressed-as-a-check` asks for
  a check wherever a violation shows in an artifact the work produces, and two
  sets of artifacts show one here.

  The shipped skill folder shows four facts:
  1. The skill folder has no adapter file and no `agents/openai.yaml`.
  2. `SKILL.md` names `wfctl arch context`, `wfctl arch-root`, and `wfctl arch
     accept`.
  3. The question bank's `## Area reasons` section holds exactly three numbered
     items.
  4. No shipped file in the folder contains `uv run`, `docs/architecture`,
     `wfctl/agents/`, or `.github/scripts/`. Each one holds only in the wfctl
     repository, and the skill names the arch root as `<arch-root>`, from `wfctl
     arch-root`.

  The policy records and the template show the rules FR-008, FR-009, FR-011,
  and FR-016 set. The template has no frontmatter of its own. It holds three
  sections, `## Repo-wide policy`, `## Area policy`, and `## Notes page lines`,
  each holding one fenced block. Each outer fence is four backticks, since a
  skeleton's drawing under `## Boundary` is a three-backtick block, and a
  three-backtick outer fence would end at the drawing's opening line. The test
  reads each block on its own, so the repo-wide skeleton and the area skeleton
  are checked as two records. It also reads every `testing-policy*.md` record
  under wfctl's arch root.

  Checks 5 to 7 read the records whose status is `proposed` or `accepted`, and
  check 8 reads the `superseded` ones. A misnamed record that was accepted
  before anyone noticed is superseded by a correctly named one and keeps its
  slug, since an accepted record isn't renamed. If checks 5 to 7 read it, they
  would fail on it permanently, and nobody could fix it. The checks are:

  5. Frontmatter keys are only `status`, `diagram`, `governs`, and
     `supersedes`. That's what keeps a field naming the repo-wide policy out
     (FR-009).
  6. A record with no `governs` has `## Rules` and `## Exemptions`. A record
     with `governs` has `## Adds` and `## Relaxes`, and neither of the other
     two. A record with the prefix that fails this check is a misnamed record,
     so this check also holds the reserved prefix in wfctl's repository.
  7. Each item under `## Open decisions` is `None.` or carries `Decides:` and
     `Default:` (FR-011).
  8. Each `superseded` policy record is named in `supersedes` by a record that
     isn't `proposed`. The test looks for that record among every record under
     the arch root, not only the `testing-policy*` ones, since a misnamed
     record that was accepted is superseded by a record whose name doesn't
     start with the prefix. This catches the skill marking a policy superseded while
     its revision is still proposed, which `wfctl doctor`'s record validation
     doesn't, since its orphan check (VR-002 in `_arch.validate`) counts a
     successor of any status. A successor that is itself
     `superseded` passes, because a policy's second revision supersedes the
     first, and the first still names the original.

  wfctl's notes page shows three more:

  9. It has no `Contexts`, `Outside parties`, or `State: accepted` line.
  10. Each line under `## Areas` matches one of the formats in the template's
      `## Notes page lines` block, with each `<placeholder>` read as any text.
  11. Each area it names is on the domain page's `Contexts` line.

  The two copies of the grants show one more, modeled on
  `test_brainstorm_allows_the_commands_its_records_need` in
  `tests/test_skill_cross_references.py`:

  12. `SKILL.md` and the command wrapper list the same `allowed-tools`, those
      are the grants R-012 names, and neither grants `wfctl arch accept` or a
      pattern wide enough to cover it, such as `Bash(wfctl arch*)`.

  The reserved prefix shows in one more shipped file:

  13. `wfctl/agents/skills/architecture-decisions/SKILL.md`, in its section
      headed `## Identity is the slug, and the slug is the filename`, names the
      `testing-policy` prefix. In a consumer repository that line is the only
      warning an author gets before writing a misnamed record (R-013), and the
      skill changes often enough that an edit could drop it.

  The test is written after plan step 1 renames the decision record, so the
  glob never finds `testing-policy-is-a-record.md`. Checks 2, 3, 12, and 13
  fail when the test is written, and pass once plan step 4 adds the skill files
  and the `architecture-decisions` line. Checks 1 and 4 pass on an empty folder,
  since they guard against something being added. The template half of checks
  5 to 7 and check 10's formats fail until plan step 3 writes the template.

  The records half of checks 5 to 11 never skips. It fails until plan step 6
  commits `testing-policy.md` and the notes page, since the test asserts that
  the glob finds `testing-policy.md` and that the notes page exists. A skip
  keyed on "no file yet" would also pass quietly if wfctl's records were ever
  deleted, which is the case the checks exist for.

  In a repository that installs the skill, checks 5 to 11 don't run, since they
  live in wfctl's own suite. A check there would need a wfctl command or a
  `doctor` finding, and FR-004 rules that out for this branch. That's why the
  rules stay prose in `SKILL.md` for consumer repositories. #890 adds the
  rules of checks 5 to 8, the reserved prefix among them, to
  `wfctl doctor`'s record validation for every repository (plan §Follow-up
  issues).

  Everything else, such as whether the agent asks only what changes the policy,
  is checked by the runs in `quickstart.md`.
- **Alternatives considered**: No new test, since FR-004 keeps Python out of
  `wfctl/`. We didn't choose this because FR-004 covers `wfctl/`, not `tests/`,
  and the facts above would otherwise have nothing to keep them true after
  this branch merges.

## R-007: Sources the skill cites

- **Decision**: `SKILL.md` cites the #623 testing methodology and paraphrases
  it. It copies no text from a book or an upstream skill, and the draft package
  isn't committed.
- **Rationale**: FR-005. No upstream file is adapted, so no license notice is
  needed.
- **Alternatives considered**: Vendoring an upstream testing skill. We didn't
  choose this because none matches the record-based approval this feature uses,
  and a vendored skill can't be edited without becoming a derived one.

## R-008: Who marks an old policy superseded

- **Decision**: The skill does, for a repo-wide policy or an area policy, on its
  first run after the maintainer accepts a revision. It changes the old record's `status` to `superseded`, appends one
  `Log` line naming the revision, and edits nothing else. The revision's
  closing lines tell the maintainer to run the skill again after the accept.
- **Rationale**: `wfctl arch accept` changes only the record it accepts, and
  `supersede()` in `wfctl/arch/_records.py` has no caller outside that module.
  So nothing in wfctl moves the old record, and `in_force` keeps every record
  whose status is `accepted`. If nobody moves it, `wfctl arch context` prints
  two repo-wide policies on every branch, and #877 to #879 read contradictory
  rules. `architecture-decisions` has the author make this two-line change by
  hand, and the skill is the author here. The skill waits for the accept
  because marking the old record while the revision is proposed would leave no
  repo-wide policy in force.

  Between the accept and the next run, both records are accepted, and nothing
  makes that run happen. That's why the renamed decision record states the
  reader rule: of two accepted policies with the same scope, the one whose
  `supersedes` names the other is in force. #877 to #879 build their readers
  from that record, so they follow the revision for as long as the old record
  stays accepted.
- **Alternatives considered**:
  1. The maintainer edits the old record by hand. We didn't choose this
     because it adds a manual YAML edit to every revision, and a missed edit
     has no symptom until two policies disagree.
  2. The skill marks the old record while drafting. We didn't choose this
     because no repo-wide policy would be in force until the maintainer
     accepts.
  3. `wfctl arch accept` supersedes the predecessor itself. We didn't choose
     this because it changes Python under `wfctl/`, which FR-004 rules out. It
     would also help every record, not only policies, so it's #891 rather
     than part of this skill (plan §Follow-up issues).

## R-009: How the skill tells an unattended run apart

- **Decision**: The skill reads the top-level `auto_approve` key from `wfctl
  status --json`. If it's `true`, the skill asks nothing, offers no area
  interview, and writes each question under `## Open decisions` and each area
  that shows a reason as `interview not yet offered; <reason> found,
  unattended run`.
- **Rationale**: `threat-baseline` and `speckit-brainstorm` read the same key
  for the same question, so a repository's approval mode means one thing
  across the skills. The never-guess rule (FR-011) doesn't depend on the key,
  as clarify's doesn't: an answer the repository can't settle is an open
  decision whether or not someone is there. The key changes only whether the
  skill asks before writing it.

  If the key is missing, or `wfctl status --json` fails, the skill treats it as
  `false`, as `speckit-brainstorm` does. A wrong `false` asks questions nobody
  answers yet, and the maintainer answers them later. A wrong `true` skips an
  interview the maintainer was there for, and their answers are lost.
- **Alternatives considered**: Treat a question with no reply as unattended.
  We didn't choose this because an agent host has no timeout the skill can
  read, so the run would wait on the prompt forever.

## R-010: What an area is without a domain page, and before the repo-wide policy is accepted

- **Decision**: If no domain page names contexts, the skill offers no area
  interview on its own and says so. If the maintainer names an area, the skill
  uses the name and warns that it prints on every branch. If the repo-wide
  policy is only proposed, the skill drafts no area policy and prints the
  accept command for the repo-wide one.
- **Rationale**: pfms has no `domain/` folder under its arch root, and `names()`
  in `wfctl/arch/_contexts.py` returns `None` there, so wfctl checks no
  `governs` value. With no list, the skill has nothing to apply FR-016a's
  reasons to. The spec's third edge case already accepts that such a policy
  prints on every branch, as the safer mistake. The fourth edge case, asking
  which context a name means, applies only when the page names contexts.

  An area policy's `## Adds` and `## Relaxes` are measured against the
  repo-wide policy in force. While that policy is proposed, nothing is in
  force, so the skill can't tell an addition from a repeat or a relaxation
  from an addition, which is the mistake FR-010 guards against.
- **Alternatives considered**: Draft the area policy anyway and say it rests
  on a proposed policy. We didn't choose this because a re-run that changed the
  repo-wide draft would leave the area draft measured against rules that no
  longer exist.

## R-011: The decision record's name collides with the prefix

- **Decision**: Rename `testing-policy-is-a-record.md` to
  `records-hold-testing-policy.md`, with its drawing, before it's accepted.
- **Rationale**: Readers find policies by the `testing-policy` prefix, and this
  record starts with it. It also has a `governs` field naming two contexts, so
  by the contract's second rule a reader takes it for an area policy, and the
  checks in R-006 would fail on it. Three files name it today: the record, its
  drawing, and `docs/architecture/design/876-skill-has-no-adapter.md`.

  `architecture-decisions` says a record is never renamed, because a rename
  breaks every `supersedes` that names the old slug. No record names this one
  in `supersedes`, so the rule's reason doesn't apply here, and the commit
  message says so.
- **Alternatives considered**: Exclude the slug in every reader. We didn't
  choose this because each of #877 to #879 would have to know the exception.

## R-012: What the skill and its wrapper may run

- **Decision**: `SKILL.md` and `wfctl/agents/commands/testing-strategy.md`
  carry the same `allowed-tools`, as one space-separated line, the way
  `speckit-brainstorm` carries its grants:

  ```
  allowed-tools: Read Glob Grep Write Edit Bash(wfctl arch context*) Bash(wfctl arch-root) Bash(wfctl arch check*) Bash(wfctl status --json)
  ```

  Check 12 reads the value the way its precedent does, as the one line that
  starts with `allowed-tools:`, so a value wrapped over two lines would lose
  every grant after the first line.

- **Rationale**: The skill reads the repository, writes records and the notes
  page, and edits an accepted record's `status` and `Log` for a supersession,
  so it needs `Write` and `Edit`. `wfctl arch check*` also covers `wfctl arch
  check-accept`, which lets the skill confirm a record would be accepted before
  printing its accept command. Both only read. A missing grant would stop an
  unattended run on a prompt nobody answers. A grant as wide as `Bash(wfctl
  arch*)` would cover `wfctl arch accept`, which FR-013 forbids. Claude Code's
  ask rule and the worktree guard still stand in front of the accept, but the
  grant is the one place the skill's own text narrows what the agent runs.
  Check 12 in R-006 holds both copies to the list.
- **Alternatives considered**: No `allowed-tools`, leaving every call to the
  host's prompt. We didn't choose this because an unattended run would stall
  on the first prompt.

## R-013: How the `testing-policy` prefix stays reserved

- **Decision**: The prefix is reserved for policy records, and three places
  hold it: the renamed decision record states it, `architecture-decisions`
  gains one line in its naming section, and the skill reports a misnamed
  record on every run. In the wfctl repository, check 6 in R-006 also fails on
  a proposed or accepted one, and check 13 fails if the `architecture-decisions`
  line is dropped. #890 adds the check to `wfctl doctor`'s record validation
  for every repository.

  The `architecture-decisions` line also states the one exception to its rule
  that a record is never renamed: a proposed record whose slug starts with the
  prefix and isn't a policy is renamed. That rule exists because a rename
  breaks every `supersedes` naming the old slug, and a proposed record is
  rarely named in one. An accepted misnamed record is superseded by a record
  with a new name instead, and the skill's report and checks 5 to 7 leave it
  alone once it's superseded.
- **Rationale**: The decision record chose discovery by name over a
  frontmatter field, since `wfctl arch context` prints names and not
  frontmatter. As a result, the name is the only thing marking a record as
  policy, and any record that starts with the prefix is read as one. This
  branch already produced such a record (R-011). `architecture-decisions` is
  where every author picks a slug, and it ships to every repository, so the
  line reaches authors before they write the record rather than after.
- **Alternatives considered**: The `wfctl doctor` finding on this branch.
  We didn't choose this because it changes Python under `wfctl/`, which FR-004
  rules out, and it would fix the policy format in wfctl's code before #877
  has read it once. #890 holds it until then.
