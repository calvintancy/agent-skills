---
name: python-server-memory-profiling
description: "Use when investigating high baseline memory, startup peaks, growth across requests or out-of-memory failures."
---

# Profile memory use in Python services

Use a controlled environment with representative, permitted input sizes. Record interpreter and package versions, worker count, memory limit and workload. Set a safe stop threshold. Avoid collecting sensitive heap contents in shared logs.

1. Measure process and child memory before imports, after startup, during data loading, after warmup, across repeated requests and after an idle interval. Sample rapidly enough to see temporary peaks. Report peak and steady state separately.
2. Compare resident memory with private or proportional memory where available. Shared pages can be counted in each worker. Check the container's own memory accounting when it applies.
3. Start `tracemalloc` before the suspected allocations. Compare snapshots around a repeatable operation and inspect retained references. Native buffers, memory maps and allocator retention can explain a gap between Python traces and resident memory.
4. Vary input size, concurrency and worker count separately. Look for materialized intermediates, copies during conversion, unbounded caches and per-worker duplication. Use a bounded alternative such as chunking and measure again.
5. Recheck output equivalence, latency, throughput and memory under the same load. A plateau after warmup differs from continued growth across identical runs. Report the evidence that distinguishes them.
