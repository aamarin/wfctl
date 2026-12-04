# Clarify scan: 947-threat-markers

## Session 2026-12-03

- Verdict: satisfied
- Scanned: spec.md
- Asked: 4 · Answered: 4 · Outstanding: 0 · Deferred: 0
- Detail: /Users/andremarin/Development/wfctl-specs/947-threat-markers/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Resolved |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior**: the spec had `wfctl doctor` warn about a mismatch while a record is proposed, and said nothing about `wfctl arch accept`.
  Q: Should `wfctl arch accept` also refuse a record whose markers and list items don't match? → A: Yes. `doctor` warns while the record is proposed, and `arch accept` refuses and names the mismatched codes (FR-017).
  Basis: the user chose it. A failing step already works this way, and an accepted record's text is frozen, so a mismatch that gets past accept is never reported again.
  Decided against **doctor warning only**: the check stops reading a record once it's accepted, so nothing would report a mismatch that got through.
- **Constraints & Tradeoffs**: the spec didn't say whether the check compares anything besides codes.
  Q: Should the check also compare a marker's color and shape with its item's list, or check which letter each list uses? → A: It checks that `L` codes appear only in `Must let through` and STRIDE codes only in the other two lists (FR-018), and doesn't compare color or shape (FR-019).
  Basis: the user chose it. The list item is the source of truth and the color is a reading aid, which colorblind readers can't rely on anyway.
  Decided against **codes only**: a misplaced `L` code marks a threat as allowed, and it's detectable from the list alone.
  Decided against **codes, letters, and marker color and shape**: the shape and the code are separate SVG elements, so pairing them means guessing from their positions, and a wrong guess warns on a correct drawing.
- **Edge Cases & Failure Handling**: the spec ignored two list items with the same code.
  Q: Should a repeated item code be reported? → A: Yes, with a `doctor` warning and an `arch accept` refusal (FR-020).
  Basis: the user chose it. A marker with a repeated code could point to either item, so the reader can't tell which threat the flow faces.
  Decided against **ignoring repeats**: the counter rule already says codes are unique, and the repeat is cheap to detect.
- **Edge Cases & Failure Handling**: the spec didn't say how a record with several SVG drawings is read.
  Q: Where are markers read from when a record has one SVG per diagram kind? → A: From all of them together. A code has a marker if any drawing carries it.
  Basis: the user chose it. The existing drawing-label check reads labels the same way, and a threat often shows on only one view.
  Decided against **each drawing on its own**: it would warn on every view that doesn't show a threat, which is most of them.
