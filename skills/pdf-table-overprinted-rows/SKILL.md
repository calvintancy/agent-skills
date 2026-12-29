---
name: pdf-table-overprinted-rows
description: "Use when PDF table extraction merges nearby lines, interleaves cell text or drops records that still exist in the text layer."
---

# Separate overlapping PDF table rows

Compare a page rendering, a grid extraction and the raw character positions. In pdfplumber, inspect `page.chars` for multiple nearby baselines at the same horizontal positions. Retain a copy of this evidence before deduplication. Two rows can share many letters.

1. Estimate column boundaries from headers or `page.find_tables()`. Check each page separately for layout changes.
2. Measure the vertical spread of glyphs within a normal line and the gap between the overlapping baselines. Choose a clustering tolerance above the first and below the second. When these ranges overlap, mark the line for manual review.
3. Group by baseline, then column. Sort characters by horizontal position within each cell. Infer word spaces using the local font and gap distribution.
4. Where a reliable key column exists, use it to detect new rows. Verify wrapped continuations against adjacent columns. Never assign an ambiguous line solely to complete a sequence.
5. Diff the recovered rows against the grid result. Check distinct keys and totals against an independent reference if available. Flag text-layer-only rows and any uncertain assignments. If the text is genuinely absent, report the loss.
