---
name: rehearse-one-time-real-run
description: "Rehearse a restricted or one-time analysis before accessing held-out outcomes. Validate the frozen workflow, failure handling, restart behavior, independent checks and correction process."
---

# Rehearse a one-time analysis

Identify what makes the run restricted, what counts as access, who can authorize execution and which changes are allowed after results are visible. Rehearsal must preserve that boundary.

## Prepare a separate environment

- Build a synthetic fixture from the approved schema. Simulate realistic scales, missingness, ties, empty groups and extreme values. Include examples whose answers can be computed by hand.
- Ensure the rehearsal has no path to the held-out outcomes or production output locations. Disable publication and other external side effects. Label every rehearsal artifact clearly.
- Freeze the planned analysis, inputs, software versions, settings, comparison rules and randomization choices. Create a separate rehearsal manifest. Keep the authorized production manifest untouched.
- Prepare an independent check of the most consequential calculation from the written specification. Share random draws for exact implementation comparisons and use independent draws only for sensitivity tests.

## Exercise the full path

1. Use the same stages and resource settings planned for the real run, where feasible. Check expected files, sample counts, estimates and rendered text against the synthetic answers.
2. Mutate one disposable input, script or setting at a time. Confirm the integrity check detects each change and rejects mismatched cached results.
3. Simulate interruption in the rehearsal. Check that partial outputs are recognizable, a second writer cannot overwrite an active run and resumption follows the declared policy. Compare the recovered result with an uninterrupted execution.
4. Exercise failed fits, nonfinite values and unavailable statistics in the final report. Confirm that no failed computation appears as a zero or a successful test.

## Record the decision

List passed checks, unresolved risks and the precise identity of the rehearsed workflow. Execution on held-out data requires its own applicable authorization. Preserve the first results and separate planned analyses from exploratory work. If a correction is needed, document the error independently of its effect on results, assess all affected cases, rehearse the fix and follow the applicable rerun rules.
