# TypeScript

**Unvalidated.** No consuming repository has used this reference on a real
level-4 decision yet, so treat its notes as a starting point and check each one
against the code in front of you. It counts as used once a change in a
repository that installs wfctl picks or departs from a mechanism with it and
says so in its PR. A later change that names that decision removes this note.

## What TypeScript changes

1. **A callable before a Strategy or Template Method hierarchy.** Functions are
   first-class values, so a Strategy can be a function type such as
   `(order: Order) => Money`. A class earns its place when the strategy holds
   state across calls or several methods vary together.
2. **Direct construction before a Factory or Builder.** TypeScript has no named
   arguments, but an options object with defaults gives the same thing:
   `function connect({ retries = 3, timeoutMs = 5000 }: ConnectOptions = {})`.
   A Builder earns its place when construction has ordered steps that can fail
   partway.
3. **Interfaces added only for a test.** TypeScript checks most types by shape,
   so a test's fake only has to match the parameter's type. Type the parameter
   as the members the function uses, such as `Pick<Repo, "find">`, and a fake
   with only `find` compiles without an interface or an `as` cast. Typed as the
   whole class, the parameter needs every public member. A class with
   `private`, `protected`, or `#private` members also only accepts an object
   whose private members come from that same class, so type the parameter with
   `Pick` or make the fake a subclass.
4. **A closed set of cases.** A union with a `kind` field and a `switch` that
   assigns the leftover case to `never` makes a missed case a compile error.
   Whether to use it or a class hierarchy with a Visitor is a level-3 choice
   about structure, not a level-4 default. If you compare the two, the loser
   goes in a level-3 record, as `SKILL.md` says.
5. **Hidden Singleton access.** An ES module is evaluated once per module
   instance, so module-level state is a Singleton whether or not anyone named
   it one. A bundle can still hold two instances of the same module, such as
   when two versions of a package are installed, or when both its ES module and
   CommonJS builds load, and then the state exists twice. Construct the
   dependency in one place and pass it in. A framework's own store, such as a
   Pinia store, already has a lifetime owner, which is the framework.
6. **An ORM transaction before Repository or Unit of Work.** Prisma's
   `$transaction` and TypeORM's `DataSource.transaction` already group writes
   into one unit. TypeORM also ships its own `Repository`, so a second
   repository wrapped around it is the duplicated API the core warns about.
7. **An explicit call before an event bus.** In a Vue app, props and emits are
   explicit calls between a parent and a child, and a global event bus such as
   `mitt` is not. Reach for the bus when the sender can't know who listens.
8. **Direct construction and an explicit call before a dependency injection
   container or a decorator.** A container earns its place when the
   framework already requires one, as NestJS does. A decorator that adds retry
   or caching hides the failure and ordering behavior the core asks to make
   explicit.

## TypeScript red flags

- `any`, or an `as` cast, is used to get a value past a type boundary that a
  mechanism created.
- A class with only static members is used as a namespace, where a module
  would do.
- A promise is left floating: an async call inside an event handler, a retry, or
  a constructor whose result nobody awaits or catches, so a failure disappears.
- A global event bus carries calls that a prop, an emit, or a direct call would
  make explicit.

## Sources

These notes come from the language and its common libraries. No source was
checked while writing them, which is part of why the note at the top stands.
