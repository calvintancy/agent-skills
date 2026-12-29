---
name: panel-pipeline-parity
description: "Audit pandas and Polars panel joins, lags, grouping and partitioned execution for semantic parity during migration or scaling."
---

# Panel pipeline parity

Build a small synthetic fixture with hand-computed answers containing an unmatched key, duplicate, null, shuffled ties, a group crossing a partition and a missing period. Include a deliberately wrong implementation. Check both engines against the expected answers before comparing them with each other.

- State the observation key, join cardinality, expected left-row coverage, null policy, categorical levels and time zone. Check counts and unmatched input row IDs before aggregation. Distinguish null from NaN. Test overflow and preserve integer IDs without float conversion.
- Order by unit, time and a deterministic tie breaker. A row shift means the previous observation. For a calendar lag, join on the shifted period and test a gap. Reject ambiguous duplicate times unless aggregation is defined.
- Preserve filters, weights, denominators, empty groups, missing group keys and minimum valid counts. Compare sorted keyed outputs, schema, missing masks, sums and effective samples. Use exact checks for identifiers and documented numerical tolerances for reductions.
- Compare single and multiple partitions with shuffled inputs. Keep complete groups together or carry boundary state. Combine sufficient statistics before computing ratios. Check late materialization and peak memory at joins, sorts and conversion. Cap nested thread pools before starting workers. Reject partial outputs, mixed versions and duplicate shard IDs.

Repeat the comparison on representative inputs within the authorized scope. Report data coverage, row differences, numerical drift and changes in resource use separately. For estimator recovery and output checks, see `econ-verify`.
