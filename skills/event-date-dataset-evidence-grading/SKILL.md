---
name: event-date-dataset-evidence-grading
description: "Build or review a dataset of dated events when sources disagree, milestones have several meanings or dates are known only within intervals."
---

# Grade the evidence for event dates

Define the event before collecting dates. Specify the unit, milestone, effective time convention, calendar, required precision and eligibility for analysis. Keep planned dates, announcements, effective changes and first observations in separate fields.

## Collect evidence

Maintain a row for each source assertion. Include a stable event ID, source identity and version, locator, publication time, short supporting excerpt where permitted, stated milestone, raw date text, precision, timezone and extraction method. Preserve contradictory assertions.

Resolve entity identity before reconciling dates. Track aliases, repeated events and partial changes. A new publication may repeat an earlier source. Group dependent assertions by their origin so repetition cannot increase the grade.

## Assign a grade

| Grade | Evidence | Treatment |
|---|---|---|
| Direct | A contemporaneous record explicitly identifies the unit, milestone and time | Retain stated precision and check for corrections |
| Corroborated | Independent records support the same milestone and compatible times | Document the overlap and any assumptions |
| Bounded | Evidence establishes an interval or one-sided bound | Preserve the bounds and endpoint convention |
| Unresolved | Identity, milestone or timing conflicts remain | Flag for review and exclude from exact-date analyses |

Apply the rubric to each milestone individually. A precise date for a different milestone cannot establish the target date. For a change observed absent at time `a` and present at time `b`, the interval `(a, b]` is defensible only given reliable observations and an appropriate assumption about reversals.

## Verify and deliver

1. Retain both the chosen value and all candidate assertions. Explain each choice, rejection and revision. Keep unknown precision visible. Avoid replacing an unknown day with the first day of a period.
2. Check impossible bounds, contradictory orderings, duplicate event IDs, calendar transitions and unresolved source corrections. Re-extract a sample including disagreements.
3. Compare downstream inclusion and results using direct evidence only, broader eligibility and plausible bounds. If an interval crosses an analysis boundary, flag the assignment.

Deliver an evidence table, one adjudicated row per event and milestone, a change log and grade counts over the full candidate population.
