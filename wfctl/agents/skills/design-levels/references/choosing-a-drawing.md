# Choosing a drawing

This file says which drawing to pick, and whether to draw at all, for a PR body
or an issue. How to render an SVG is in [`drawing-style.md`](drawing-style.md),
beside it. `opening-a-change` and `writing-an-issue` both link here, and each
keeps only the rules that apply to its own document. A fix to a general rule
goes in this file only.

**Draw when the reader has to hold something to follow the sentence**, such as a
set, a location, a count, or a branch. Length is not the signal: a short
paragraph can fail this just as badly as a long one.

The drawing carries the argument. The line beneath it is a caption that names
what to look at and repeats nothing the drawing already says.

**A proposed change is a set.** Naming a fix means naming what the code does
today and what it does once changed, across every input that reaches it. That's
the *rows against columns* row below, and the one most often missed. A diff
isn't that drawing: a branch the reader has to run in their head to recover the
states is the holding a drawing exists to prevent.

**Pick the form from what the material is**, before reaching for any of them:

| The material is | Draw |
|---|---|
| a set split in two | two columns, counts in the headers |
| one source, several destinations | a fan-out, annotations hanging right |
| a chain whose destinations fan out again | a nested tree, each level indented under the node it hangs from |
| a value and what it causes | the value, then `└─►` the consequence |
| a sequence with exits | a flow, exits hanging off the step that takes them |
| rows against columns | a table |

Two columns is the most frequent row. *Before / after* is one filling of it, and
*can observe / cannot observe*, *checked / assumed*, and *mirrored / not
mirrored* are others. Choose the split from the material rather than
defaulting to one.

**Tabular content goes in a table.** Columns aligned by hand inside a code block
read as jumbled the moment one cell outgrows its header. `check-body` enforces
this rule on a PR body, and the rest of this file is judgment no check can see.
Reserve ASCII for flows, trees and timelines, where arrows and nesting carry
what a table cannot.

**Enumerate real states, not every trigger.** A property that varies across
every row is a column, not a row. Two states that leave identical output are
one state reached two ways, so collapse them.
