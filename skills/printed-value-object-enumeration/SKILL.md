---
name: printed-value-object-enumeration
description: "Reconcile a reported value with source data, saved objects or code when several documented definitions or versions might explain a mismatch."
---

# Reconcile a reported value

Record the printed value as a string with the exhibit, label, units, precision and stated definition. Check the source rendering against any transcription or extraction. Preserve the original comparison rule throughout.

## Enumerate supported candidates

Define a finite set of candidates from the documentation and implementation before comparing numbers. Each candidate needs a source and a reason to consider it.

- Recalculate the stated formula from the most precise available components.
- Independently transcribe the computation implemented by the supplied code. Check operation order, sample filters, weights and denominators.
- Inspect row labels, indexing conventions, time alignment and transformations between raw and displayed units.
- If the sources document competing definitions or releases, calculate each separately. Record when the necessary inputs are unavailable.

Avoid searching arbitrary offsets, scales or parameters until a number matches. For example, a ratio of totals and a mean of individual ratios can differ even with identical inputs. Compare both only when the sources support both readings.

## Test and report

Use a comparison table with candidate, source locator, formula, input identity, computed value, signed difference, tolerance and verdict. Test each interpretation on adjacent values or a second exhibit without changing its definition.

Distinguish a unique compatible candidate, several indistinguishable candidates, unresolved disagreement and missing evidence. A rounded match establishes compatibility. To establish provenance, trace the actual generating step or locate independent evidence of the definition used.
