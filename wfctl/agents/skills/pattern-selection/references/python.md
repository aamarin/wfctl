# Python

This reference has been used on real changes, because wfctl is written in
Python and its own changes use this reference. The constraints in `SKILL.md`
were first written for Python, and this file keeps what is Python's own about
them.

## What Python changes

1. **A callable before a Strategy or Template Method hierarchy.** A function, a
   lambda, or a `functools.partial` can stand in for a Strategy or a Command. A
   class earns its place when the strategy carries state across
   calls or several methods that vary together.
2. **Direct construction before a Factory or Builder.** Named parameters with
   defaults, and a `dataclass` where the object is mostly data, remove the
   telescopic constructor problem a Builder solves in other languages. A
   Builder still earns its place when construction has ordered steps that can
   fail partway.
3. **An ORM session transaction before Repository or Unit of Work.** A
   SQLAlchemy `Session` already tracks changes and commits them as one unit, so
   a Unit of Work wrapper over it repeats what the session does. A Repository
   earns its place when the domain has an invariant the session can't hold,
   and the note names that invariant.
4. **Hidden Singleton access.** A module is imported once per process, so a
   module-level object is a Singleton whether or not anyone named it one. A
   module run with `python -m` and also imported by name is loaded twice, and
   then the object exists twice. Give it an explicit construction point and
   pass it in, rather than importing it from where it lives.

## Python red flags

- `pickle` is used for untrusted or durable external data. Unpickling runs code,
  and a pickled object breaks when the class it came from changes.
- "Pythonic" is used as a substitute for a trade-off. It's the Python form of
  the idiom red flag in `SKILL.md`.

## Sources

The first two constraints follow from Python itself. Functions are first-class
values, so a Strategy can be a callable and a Command can be a function, and
named parameters remove the telescopic constructor problem a Builder solves in
other languages (Ayeva and Kasampalis, *Mastering Python Design Patterns*, pp.
27, 119, and 152). The Singleton and microservices constraints depart from the
same book, which offers global state and several clients as reasons to reach
for them.

Most of the constraints are the costs Percival and Gregory list in
*Architecture Patterns with Python*, at the end of the chapter that builds each
pattern: the Repository and domain model in chapter 2, Unit of Work in chapter
6, Aggregates in chapter 7, the message bus in chapters 8 - 10, event
integration in chapter 11, CQRS in chapter 12, and dependency injection in
chapter 13. The book adopts every one of those patterns, and it does so only
after the simpler code in front of it has failed. That order is the one this
skill asks for.
