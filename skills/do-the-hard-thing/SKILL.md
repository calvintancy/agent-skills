---
name: do-the-hard-thing
description: Fix recurring bugs and performance bottlenecks at the source. Use when a workaround hides a failure, code slows at scale, a hot path needs optimization, or frames miss budget. Compute hardware limits and keep only measured gains. Keep cold bug fixes simple.
---

# Do the hard, right thing

Reproduce the failure at the original workload. Trace it to the first broken assumption or source of unnecessary work. Make a prediction that distinguishes that cause from the strongest alternative, then test it. Follow the evidence across module boundaries even when the fix is harder there.

**Cold bug?** Fix the cause with the smallest clear change, verify the reproducer and nearby behavior, and stop. Skip performance work unless the path matters at scale or the user asks for it.

**Hot path or scale problem?** Treat the first working result as a candidate. Push toward the physical limit for the required work.

## Keep the problem intact

Preserve output, freshness, quality, input size, concurrency and failure semantics. Reject fixes that hide latency by extending a timeout, capping work, dropping results or prewarming a cache. Keep real safety limits and deadlines in force. Make the underlying operation fast on a miss before adding caching. If caching is part of the requested design, measure misses, invalidation and memory as well as hits.

## Measure the gap

1. Record a reproducible baseline on representative hardware in a release build where possible. Measure what the user experiences at typical and stressful sizes. Profile the critical path and count work per input. Doubling input can expose repeated scans that a small benchmark hides.
2. Estimate the minimum work the result actually requires. Exclude avoidable copies, retries and redundant passes from that minimum. Choose the relevant bounds and show units.

| Constraint | Calculation |
| --- | --- |
| Memory or I/O | Minimum bytes read and written ÷ sustained bytes/s for the same access pattern and working set. |
| Compute | Required operations ÷ sustainable operations/s for the actual instruction mix. For a serial dependency, use dependent cycles ÷ effective cycles/s. |
| Cores | Compare total single-core work ÷ usable parallelism with the longest dependency chain. The larger time limits scaling. Check contention and shared bandwidth. |
| Frames | Deadline = 1,000 ms ÷ target Hz. Subtract other serial work to get the available budget. Measure missed frames and tail times. Estimate the hardware floor separately. |

Use the largest lower bound for overlapping work. Add only unavoidable sequential stages. Prefer measured hardware rates. Label assumptions and theoretical peaks. For example, a mandatory 480 MB transfer at 60 GB/s takes about 8 ms. At 10 ms that stage reaches 80% of the estimated rate. At 6 ms, revisit the size, memory tier, rate or timing boundary.

## Close the gap

- Remove work first. Attack complexity, redundant round trips, copies and serialization before tuning instructions or adding workers. Predict how each change should move the measured bottleneck.
- Test one change at a time against the best correct version. Alternate repeated trials on identical inputs, consume the output and check equivalence. Include setup and deferred costs. Separate cold and steady runs. Keep only gains that exceed run-to-run variation. Revert your losing experiments and check memory, tail latency and throughput for regressions.
- Reprofile after each win. Test the next plausible improvement even after meeting the initial target. Continue until close to the defensible bound or evidence identifies a concrete constraint. Quantify remaining headroom. If the gap is large, revisit the algorithm, the bound and the profile before stopping.
- Recheck the final version end to end against the original. Report the cause, workload, before and after, variation, estimated limit, remaining gap and correctness checks. If measurement is blocked, provide a runnable benchmark and state what remains unverified. Keep independent correctness fixes separate from speculative tuning.
