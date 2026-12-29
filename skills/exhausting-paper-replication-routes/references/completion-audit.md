# Replication completion checklist

Use one row per target and per applicable approach. Link to evidence in the authorized workspace. Avoid including sensitive input values or personal paths in shared summaries.

## Record the scope

| Target and locator | Version | Definition and units | Required comparison | Tolerance and rationale | Evidence requested |
|---|---|---|---|---|---|
| | | | | | |

## Trace the work

| Approach | Applicable and authorized? | Last stage completed | Observed result | Blocker or discrepancy | Next feasible check |
|---|---|---|---|---|---|
| Original source execution | | | | | |
| Compatible environment | | | | | |
| Mechanical compatibility edits | | | | | |
| Comparison to supplied outputs | | | | | |
| Independent implementation | | | | | |
| Input preparation | | | | | |
| Presentation and formatting | | | | | |

For a stopped run, record the command, exit status, first actionable error, last completed stage, relevant resource use and status of partial files. For long runs, verify that one process owns each output and that progress records distinguish active computation from successful completion.

## Verify each target

- [ ] Source identity, input provenance, dependencies and applied edits are recorded.
- [ ] Supplied, newly generated and independently calculated values are distinguished.
- [ ] Keys, sample sizes, units, missingness, transformations and rounding were checked.
- [ ] Applicable convergence, residual, feasibility and sensitivity checks were evaluated.
- [ ] Every requested target has a measured result or explicit unresolved status.
- [ ] Excluded or unavailable data are described without exposing restricted content.
- [ ] Evidence references resolve in the intended environment, including from a clean copy when portability is claimed.
- [ ] Summary statements agree with the most recent target comparisons.

## State the limits

Report target counts by outcome and evidence type. Keep package checks separate from target comparisons. Identify the strongest unsupported claim, any dependencies shared by supposedly independent checks and the smallest additional evidence needed to resolve each material uncertainty.
