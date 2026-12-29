---
name: superseded-data-product-compatibility
description: "Determine whether a successor dataset, API or release satisfies the exact fields, keys and definitions used by an existing pipeline."
---

# Check a replacement data product

Extract a compatibility checklist from the actual readers, selection expressions, joins, transformations and validation code. Include files, table names, keys, value fields, units, dimension members, historical span, frequency, aggregation and missing-value conventions.

1. Examine the successor's schema, code lists, changelog and definitions before downloading bulk data. Distinguish a renamed field from a change in measurement, population or coverage.
2. Map every consumed element to **unchanged**, **renamed**, **changed**, **retired** or **unknown**. Cite mapping evidence and record transformations needed to reconcile units or encoding.
3. Probe a small overlapping sample. Compare key uniqueness, unmatched records, missing-value patterns, classifications and values. Verify historical membership for aggregates and check whether past values were revised.
4. Separate file-format compatibility from analytical equivalence. A pipeline can run with different values or a changed population. A familiar label can refer to a new definition.
5. For required historical inputs, check authorized archives or an existing versioned extract. Mark unrecovered dependencies and name the affected outputs. Label analyses based on changed inputs separately.

Deliver the mapping table, sample checks, remaining discrepancies and which outputs can be rerun as specified. Add a fixture that fails on a missing required key and a changed unit.
