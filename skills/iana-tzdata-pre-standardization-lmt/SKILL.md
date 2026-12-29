---
name: iana-tzdata-pre-standardization-lmt
description: "Use when an IANA time zone yields a surprising offset with minutes or seconds for a historical timestamp."
---

# Interpret historical local times

A named time zone represents a history of clock rules. Before standard time it can resolve to local mean time (LMT). A precise offset in the database does not prove that a particular historical record used that clock.

1. Establish whether the source records civil time, a stated fixed offset, an astronomical convention or an already normalized instant. Preserve the original string and its precision.
2. Inspect the named zone's abbreviation, offset and transition history for the specific date. Record the time zone database release if known. Check both sides of a transition for ambiguous or nonexistent times.
3. If the source explicitly specifies a fixed offset, construct that offset directly. Avoid applying a modern offset retrospectively. Keep unknown conventions as uncertainty.
4. Convert to UTC and round-trip to the source convention. Check calendar rollovers and avoid rounding offset seconds before conversion.

If two defensible interpretations remain, compare the resulting instants and report the impact on the requested output. A successful round trip verifies the conversion, leaving historical accuracy to the source evidence.
