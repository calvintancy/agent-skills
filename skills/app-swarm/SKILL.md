---
name: app-swarm
description: "Compare working app variants, stress-test user journeys and replay failures across interruptions, devices and input methods. Use for app workflow hardening. Skip general critiques, game testing and routine bug fixes."
---

# App Swarm

Pick a task someone needs to finish in the target app. Define success in terms they can verify, including what should persist after they leave and return. Preserve the user's platform, design, data rules and acceptance criteria. If the target is unclear, use the workspace and request to narrow it down before asking.

For authorized Codex workers, use `gpt-6.3-astra` at `xhigh` for routine journey replays and `max` for difficult recovery bugs and release decisions. Keep Claude assignments intact. Respect the active profile and report unavailable routes without silently switching.

## Invocation

`app-swarm` runs the applicable modes on the main workflow. Name modes in plain language to narrow the run. In an implementation task, keep and verify the best supported improvement. For `audit`, review-only or test-only requests, leave the project untouched, run permitted checks in isolation and report findings. If only a design is available, describe testable hypotheses and mark execution unverified.

| Mode | Goal |
| --- | --- |
| `variants` | Compare up to five working alternatives against the original, including a simpler approach. |
| `journeys` or `bots` | Drive real app logic through reproducible sequences of user actions and check the result. |
| `recovery` | Interrupt, repeat and reorder operations. Check for lost work, duplicate effects and misleading success. |
| `prove` | Turn an important rule into a precise property. Find a counterexample or justify it and retain a regression test. |
| `perf` | Measure time to a usable result, responsiveness and resource use under typical and demanding conditions. |
| `feel` | Use the running interface to find and verify improvements to feedback, accessibility and error recovery. |

Read the relevant sections of the [testing guide](references/testing.md). The optional [trial tool](scripts/trials.py) plans seeded cases and checks results across builds. The app's runner must execute the cases.

## Protect the computer

Before delegating or launching tests, read [resource limits](references/safety.md). On macOS run each heavy local command through [guard.py](scripts/guard.py). All swarm skills share one heavy job slot. Start with one small case and one runner. Keep worker pools, rendering, recording and data growth bounded. Workers may prepare independent cases, but the coordinator owns execution. Stop on pressure, missing telemetry or a guard refusal. Save progress, report the limit and continue low-cost work. Never bypass a stop by relaunching unguarded.

## Run the comparison

- **Isolate first.** Before launching, check where the app reads and writes. Use disposable profiles, stores and authorized test services. Contain outbound effects such as email, payments, notifications and sync. Keep private data and credentials out of traces and external tools. If a path cannot be isolated, skip that path and continue safe checks. A test request grants no permission to load-test live services, deploy or change real accounts.
- **Record the baseline.** Capture the actual build including local edits, environment, initial state and observed failures. Choose what counts as a win and which regressions disqualify a change. Use the same tasks, fixtures and device conditions across candidates. The original can win.
- **Split independent work.** When useful and permitted, assign workers separate variants, device cases or disjoint parts of one plan. Give each the same criteria, a private data store and a distinct output path. Follow the active profile's provider, role and resource limits. Reconcile the evidence before integrating one candidate.
- **Share the budget.** Count each end-to-end journey as one attempt, including repeats across workers, modes and builds. Track individual submissions separately and honor the user's unit. Reserve room for verification. Start with a small run, expand where it adds coverage, and stop at the user's cap or signs of unsafe cost, load or data exposure. Retain a safe resume point.
- **Verify the outcome.** Group failures by cause, replay and minimize each distinct failure. In fix runs, address the cause, replay the failing case, repeat affected checks and try fresh cases. Launch the final build and complete the task through its real interface. Preserve the baseline evidence and unrelated work.
- **Report the decision.** Give the user impact, measured tradeoffs, planned and executed counts by outcome, concise reproduction steps, and remaining gaps. Separate simulations, actual UI runs and human observations. Identify any unavailable adapter, platform or device and what would verify the missing claim.

On Linux and other hosts, use equivalent live resource supervision for heavy jobs. The bundled guard requires macOS. If supervision is unavailable, keep to static review and lightweight bounded checks and report the untested work.

## Credit

This skill is part of the swarm collection inspired by [Lauren Tan (@poteto)](https://github.com/poteto) and her work on [pstack](https://github.com/cursor/plugins/tree/main/pstack).
