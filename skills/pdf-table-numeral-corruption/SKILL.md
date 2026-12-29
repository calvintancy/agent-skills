---
name: pdf-table-numeral-corruption
description: "Use when an extracted number could have a missing decimal, a substituted sign, an incorrect exponent or the wrong column."
---

# Verify numbers extracted from PDF tables

Render representative regions and compare the visible glyphs with text extracted independently by two methods. A shared embedded font map can fool both text extractors. Compare rendered pixels or use local OCR on a cropped cell when necessary.

- Check signs, decimal and grouping separators, superscripts, parentheses and footnote symbols. Look for layout shifts across multirow headers.
- Use scale, ordered bounds, repeated totals and independently derivable identities to find candidates. Account for displayed precision when checking an identity. A plausible value can still be wrong.
- Group suspect cells by page, font and column. If a sign maps to a digit, inspect every affected range, including positive values that begin with the same digit. Avoid global replacements.
- Preserve the raw token next to the proposed value, page, row, column, evidence and confidence. Leave unreadable cells unresolved.
- Confirm repairs against the rendering and retest the derived result. A formula that supplied the correction cannot also serve as independent confirmation.
