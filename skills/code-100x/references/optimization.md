# Performance and size

Use the sections for the requested modes. Keep the workload, supported behavior and scope fixed across comparisons.

## Speed

Choose the operation the user experiences and its success metric. For a general app request, identify representative user journeys and measure before choosing the main bottleneck. Capture input sizes, expected outputs, build flags, host or device, and any dependencies that vary. Use release-equivalent builds where possible.

Profile before changing code. Look for unnecessary work, repeated scans, excessive round trips, contention, serialization, copying and redundant rendering. Estimate the ceiling from the proportion of total time each candidate consumes. Prefer removing work or improving complexity when constant-factor changes cannot meet the target.

Compare old and new on identical inputs, including large and adverse ones. Use repeated trials, separating cold starts, warmed caches and cache misses. Check output equivalence and freshness. Include setup, invalidation and deferred work in the appropriate user journey. Check material tradeoffs in memory, battery, CPU, throughput or latency.

Report latency speedup as baseline time divided by final time. Reverse the ratio for throughput. Report sample count, median and tail latency when sample size supports it. Label simulator, replay and isolated function results precisely. A faster lookup alone supports a claim about that lookup. If measurement is blocked, supply a reproducible benchmark and mark the gain unverified.

## Shrink

Define the counting rule before editing. Default to nonblank, noncomment hand-written production lines under the selected scope. Use the same counter, paths and exclusions both times, including new files. Track tests, generated code, vendor code and data separately. Report the net reduction as `100 × (before − after) / before` for a nonzero baseline. Show whole-project impact when claiming a whole-project reduction.

Look for duplicate implementations, obsolete compatibility paths, unused abstractions, redundant state and features already supplied by the supported platform. Check dynamic consumers such as reflection, plugins, serialization keys, migrations, configuration, build variants and external callers. An empty text search alone is weak evidence of dead code.

Keep changes readable. Avoid minification, moving code outside the count, hiding complexity in generated output, swapping in an oversized dependency, removing features or weakening validation to reach a quota. Retain uncertain paths when removal would risk compatibility. Verify each meaningful removal with applicable builds, tests, representative inputs and differential checks. Recheck performance if a simplification changed the algorithm.
