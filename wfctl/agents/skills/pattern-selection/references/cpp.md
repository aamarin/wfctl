# C++

**Unvalidated.** No consuming repository has used this reference on a real
level-4 decision yet, so treat its notes as a starting point and check each one
against the code in front of you. It counts as used once a change in a
repository that installs wfctl picks or departs from a mechanism with it and
says so in its PR. A later change that names that decision removes this note.

This reference assumes C++17 or later. Notes that need C++17 say so, and C++11
or C++14 code skips them and keeps the rest. C++03 code reads the core alone,
since it has no lambdas or `std::unique_ptr`.

## What C++ changes

1. **A callable before a Strategy or Template Method hierarchy.** A lambda held
   in a `std::function`, or passed as a template parameter, is a Strategy with
   value semantics and no base class. A virtual hierarchy earns its place when
   several related operations vary together and the set of variants is open.
2. **Direct construction before a Factory or Builder.** C++17 has no named
   arguments and no designated initializers, which arrive in C++20. An options
   struct with default member initializers, passed by value, is the baseline
   before a Builder. The caller names each setting it changes by assigning that
   member before the call, as in `Options o; o.retries = 5; connect(o);`.
   Brace-initializing it with values, as in `Options{5}`, needs C++14 and sets
   members by position, not by name. A Builder earns its place when
   construction has ordered steps that can fail partway.
3. **A closed set of types** (needs C++17). `std::variant` with `std::visit`
   keeps the types as values, and adding an operation is a new visitor
   function. Whether to use it or a Visitor class hierarchy is a level-3 choice
   about structure, not a level-4 default. If you compare the two, the loser
   goes in a level-3 record, as `SKILL.md` says.
4. **A value before a heap owner.** A local or member object is the default
   owner. `std::unique_ptr` is for an object that has to live on the heap, and
   `std::shared_ptr` is for a lifetime that is shared. This is the core's
   "explicit construction and lifetime owner" in C++ terms, and a `shared_ptr`
   nobody shares hides who owns the object.
5. **Hidden Singleton access.** A function-local static is initialized safely
   since C++11, and it is still global access hidden behind a function call.
   Construct the dependency in `main` or its owner and pass it by reference.
6. **An explicit call before signals and slots.** Qt signals and
   Boost.Signals2 hide the call graph the way a message bus does. Reach for them
   when the sender can't know who listens.
7. **Measured pressure before performance machinery.** CRTP, expression
   templates, custom allocators, and object pools are the C++ forms of the
   core's performance-oriented complexity, and each needs a profile or a
   benchmark that shows the cost it removes.

## C++ red flags

- `new` and `delete` are written by hand outside a type whose job is to own
  that resource.
- `std::shared_ptr` is used where nobody shares the lifetime.
- An abstract base class has one production implementation and one mock.
- Template machinery or CRTP is added for speed with no benchmark.

## Sources

These notes come from the language standard and common libraries. No source was
checked while writing them, which is part of why the note at the top stands.
Klaus Iglberger's *C++ Software Design* (O'Reilly, 2022), which the design
levels are named after, covers value-based Strategy, `std::variant` as a
Visitor, and Singleton at length, and is the first place to check these notes
against.
