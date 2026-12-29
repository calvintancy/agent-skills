---
name: exhausting-paper-replication-routes
description: "Assess whether a paper replication is complete, diagnose failed execution paths and distinguish verification of saved results from independent or original-source reproduction."
---

# Assess paper replication coverage

Define the specific paper version, claims, exhibits, quantities, tolerances and requested evidence. A focused diagnostic can finish once its question is answered. A claim about the entire study requires an inventory of all relevant targets.

## Evaluate applicable approaches

Use the [completion checklist](references/completion-audit.md) to track the evidence.

1. Verify the identity and provenance of the paper, appendix, code, data, software environment and supplied outputs. Preserve source files unchanged.
2. Trace each target through input preparation, estimation or computation, and presentation. Determine which stages are reproducible from the available inputs and which depend on prior results.
3. Assess unchanged source execution, a compatible environment, mechanical compatibility edits, comparison with supplied results and independent implementation. Select the approaches relevant to the requested claim and permitted resources.
4. Diagnose failures at the earliest failed stage. Check missing dependencies, paths, process status, logged errors, memory, solver progress and partial outputs. If presentation fails, check whether numerical comparisons can proceed independently.
5. For long jobs, preserve stage progress, warnings, exit status and output ownership. Test restart behavior where relevant. Verify actual convergence and validity independently of process completion.
6. Compare each target with the declared rule. Preserve failures and record why unavailable checks remain blocked, what was attempted and what would permit a retry.

## Optional Stata-to-Python coverage check

For a port with a section manifest, run the bundled validator from this skill directory.

```sh
python scripts/audit_stata_python_coverage.py --repo-root /path/to/workspace \
  --root source --manifest coverage.json
```

Use schema version `1.0` with an `entries` list. Each entry identifies a `stata_path`, `sha256`, `line_count` and contiguous `sections` covering the full file. See the [validator](scripts/audit_stata_python_coverage.py) for section status values, execution commands, source hashes, status files and evidence requirements. Confirm the discovered file count against the intended inventory. The check establishes structural coverage only.

## Report

Label evidence per target as saved-output comparison, independent implementation, modified-source execution or unchanged-source execution. Report partial stages and numerical disagreement explicitly. Separate package integrity, successful execution and agreement with the study. State the strongest conclusion supported by the actual checks and the most important unresolved limitation.
