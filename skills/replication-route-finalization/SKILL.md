---
name: replication-route-finalization
description: "Verify a completed replication workflow before integrating it into a shared analysis. Check reruns, dependencies, target coverage, clean execution and evidence consistency."
---

# Finalize a replication workflow

Define the scope of the change, evidence to preserve and acceptance criteria. Identify expected inputs, outputs, dependencies and target comparisons. Record outstanding limitations before integration.

## Validate the candidate

1. Freeze a candidate snapshot. List source files, configuration, commands, versions, input identities, expected generated paths and comparison rules. Keep private or licensed inputs in their authorized location.
2. Regenerate in an isolated environment with no stale results. Repeat in a fresh location to measure reproducibility. Compare all paths and values according to the stated criteria. Record nondeterministic fields and any evidence that cannot be regenerated.
3. Test a clean export containing exactly the files intended for handoff. Verify the path inventory and check that relative imports, scripts, fixtures and documented prerequisites resolve without personal machine state.
4. Compare expected and observed changes to target coverage. Check both added results and prior results that should remain unchanged. Confirm missing, skipped and failed cases remain visible.

## Integrate and replay

Map shared inputs, generated files, caches, temporary paths and summary writers. Parallelize only work with disjoint writes and stable inputs. Serialize updates to shared manifests or indexes. Preserve unrelated changes and integrate only the reviewed candidate when integration is authorized.

Repeat the relevant checks on the integrated state. Compare the integrated files with the candidate and explain any differences. Rebuild shared summaries from current results, run affected downstream checks and verify references to omitted external inputs.

## Handoff

Provide the candidate and integrated identities, commands, exit codes, output inventories, comparisons, unresolved dependencies and conditions for reopening each failure. Report local rerun, clean export, integrated replay and agreement with scientific targets separately. If only a subset was tested, identify it explicitly.
