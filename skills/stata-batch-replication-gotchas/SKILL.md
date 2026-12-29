---
name: stata-batch-replication-gotchas
description: "Diagnose headless Stata execution failures and compare batch estimation with another implementation. Use for missing dependencies, Mata parsing, matrix limits or misleading process status."
---

# Verify a Stata batch run

Record the executable, edition, version, working directory, search path and input identity. Use a dedicated output directory for the run. Preserve the original do-files while diagnosing failures.

## Check the environment

- Resolve each command with `which`. For community packages such as `reghdfe` or `ivreghdfe`, inspect dependencies and test the exact estimator on a tiny fixture. A command can load successfully while a later branch lacks a dependency.
- If the parser reports an unexpected `end` in a program using Mata, move multiline Mata function definitions to a top-level `mata:` block. Call the function on a single line from the Stata program.
- Check the edition's matrix limits and available memory before converting a tall dataset to a matrix. Where equivalent, compute reductions in Mata and return only the smaller objects.

## Establish success

Capture the immediate return code of each required stage before another command changes it. Include the stage name, exit code and output location in a fresh log. Propagate failure to the caller.

```stata
capture noisily do "stage.do"
local rc = _rc
if `rc' != 0 {
    display as error "Stage failed with return code `rc'"
    exit `rc'
}
display "Stage completed"
```

Check process status, log errors, completion markers and expected outputs together. Reject stale files from a previous run.

## Investigate mismatches

Align the estimation sample by stable keys. Compare missing-value codes, exact category membership, numeric storage types, weights, base categories and covariance options. Export estimates and uncertainty at sufficient precision before formatting. When another engine is involved, run both on a common input first, then compare independently built inputs. Report any disagreement with a printed result separately.
