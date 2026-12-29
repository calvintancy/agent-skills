---
name: pdf-specialist
description: "Use for difficult PDF extraction involving equations, tables, footnotes, mixed scans or multi-column reading order."
---

# Recover complex PDF content

## Triage

Inspect representative pages visually and extract a small text sample with coordinates. Classify pages as native text, scanned images or a mixture. Locate the first missing element before choosing a tool. Work locally with confidential files unless another route is explicitly permitted.

## Recover

- For native text, compare a layout-preserving text pass with word or glyph coordinates from a PDF library. Split columns and header bands before ordering lines.
- For scans, render only the affected pages, deskew and OCR with the correct language. Retain page numbers and bounding boxes. Avoid concatenating the OCR and native text of the same region.
- For tables, preserve spanning headers, units and footnotes. Inspect [overlapping rows](../pdf-table-overprinted-rows/SKILL.md) and [numerals](../pdf-table-numeral-corruption/SKILL.md) when extraction looks plausible but fails reconciliation.
- For equations, inspect fractions, grouping, signs, subscripts and superscripts against the rendered source. Keep a crop reference when a symbol is ambiguous. Associate notes with their markers before removing repeated page furniture.

## Verify

Compare ordinary pages and difficult pages to the source. Report coverage by page, any unreadable regions and the exact method used. Keep the source PDF intact and check the output for unwanted metadata before sharing.
