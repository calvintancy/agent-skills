---
name: codex-model-capacity-retry
description: "Use when an agent reports 'Selected model is at capacity', an explicit model-capacity/admission error, or a capacity interruption after writing partial outputs. Safely retry or queue the same bounded task without corrupting evidence, oversubscribing lanes, crossing a usage floor, or misclassifying infrastructure trouble as a task failure."
---

# Codex Model Capacity Retry

Recover the task, not merely the process. A capacity error is infrastructure status. It is never scientific or implementation evidence.

Automatic resume means resuming the logical task. It does not always mean reusing the same agent process. Preserve completed evidence and choose the recovery action from the observed state.

## Runtime boundary

This skill can recover worker admission, spawn, and resume failures only while a coordinator turn is running and can observe the error. It cannot execute when the top-level Codex request is rejected before a model instance starts, or after the session has ended. Those cases require retry support in the client or launcher. Never claim that a skill alone can keep retrying outside an active turn.

Within an active coordinator turn, handle the exact warning `Selected model is at capacity. Please try a different model.` automatically under the policy below. Do not ask the user to press resume after each occurrence.

## Capacity entry points

- If a spawn is rejected before an agent ID exists, treat it as a clean admission failure.
- If an agent terminates with the capacity error, close it and classify its output root before retrying. Do not send more input to the terminal agent.
- If `resume_agent` itself is rejected before the closed agent changes state, retain that agent ID and retry the resume call under the policy below.
- If capacity interrupts a running agent after it wrote files, preserve that attempt and continue the task in a fresh root. Do not resume writes into the partial root.

## Recovery protocol

1. Capture the agent ID, exact brief, assigned output root, error text, attempt number, and current lane count.
2. Close the terminal or unusable agent promptly so it does not occupy a lane.
3. Apply every active resource guard before another spawn or resume. If a weekly-usage floor is active, verify the meter and stop at or below the floor. If the required meter is unavailable, do not retry until it can be verified.
4. Inspect the assigned output root before choosing a recovery state.

| State | Evidence | Action |
|---|---|---|
| Clean admission failure | Root is absent or empty | Retry the identical brief with a fresh agent. Reuse the root only after proving it empty. |
| Partial attempt | Any file exists and no complete valid seal exists | Preserve the root unchanged, inventory it in the next brief, and rebuild from canonical inputs in a fresh persistent root suffixed `-retryN`. |
| Unsealed apparent result | Report or plausible outputs exist, but the required hash manifest is absent, incomplete, or invalid | Reject as an integration candidate. Preserve it and clean-recover as a partial attempt. |
| Sealed result with late error | Complete seal exists and verifies | Do not rerun automatically. Send it through the task's independent verification gate. |
| Lane pressure | Capacity repeats while other lanes are live | Queue the brief. Retry after a real lane completes and is closed. Do not busy-loop or oversubscribe. |

Never retry into a non-empty root. Never let a recovery worker modify earlier attempt roots. Never promote self-reported PASS without the normal seal and independent verification.

## Retry policy

- Allow at most three immediate clean-admission attempts for one brief.
- After three capacity rejections, keep the task queued instead of failed. Retry on a real lane-completion or capacity-change event.
- If no other lane can provide such an event, use progressively spaced retry checks through the product's wait or monitoring mechanism, capped at 60 seconds between checks while the session is actively orchestrating. Do not spin or use blocking sleeps longer than 60 seconds.
- Reset the immediate-attempt counter only after a real capacity-change event.
- Continue event-driven retries while the task remains authorized and every active resource guard passes.
- Do not switch provider, model, or effort merely because the warning suggests it. Switch only when the active configuration contains an allowed alternative and the user has authorized that policy. For a Codex task assigned to `gpt-6.3-astra`, retain its original `xhigh` or `max` effort across restarts.

The coordinator owns the retry loop. It should retry automatically without asking the user after each capacity rejection. Stop only when the task succeeds and passes its normal verification gate, the user cancels or pauses it, an active quota or resource guard stops work, or the configured route becomes unavailable for a reason other than transient capacity. A session that is no longer executing cannot retry by itself; persist the queued brief and attempt record so the next active orchestration turn resumes it.

## Attempt record

For every interruption, record: brief ID, old and new roots, files found, seal result, retry count, lane event, quota result, and disposition (`retry-now`, `queued`, `verify-sealed`, or `guard-stop`). Keep the original task outcome pending until genuine verification finishes.

When the guard stops retries or all permitted routes are unavailable, report the infrastructure blocker and retained roots precisely. Do not report the underlying task as failed.
