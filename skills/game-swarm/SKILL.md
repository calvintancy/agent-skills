---
name: game-swarm
description: "Compare playable game variants, stress mechanics with seeded bots, test balance and verify frame budgets. Use for game playtesting and hardening. Skip general app tuning and ordinary debugging."
---

# Game Swarm

Adapted from [Lauren Tan (@poteto)’s game development post](https://x.com/poteto/status/2131783153215766591). Work on the game the user has identified. If there is no game or project and the user has supplied no concept, ask which game to target. Keep the player's intended experience and the user's engine, assets and platform constraints.

For authorized Codex workers, use `gpt-6.3-astra` at `xhigh` for routine playtests and `max` for hard state bugs, balance decisions and final reviews. Keep Claude assignments intact. Respect the active profile and report unavailable routes without silently switching.

## Invocation

`game-swarm` runs all applicable modes on the target. Select individual modes or combine them in plain language. `audit` keeps the project untouched and uses isolated scratch space for authorized checks. For implementation runs, make and verify the improvements. Honor narrower directions and budgets.

| Mode | Goal |
| --- | --- |
| `variants` | Compare up to five materially different playable approaches to the chosen mechanic or scene. |
| `bots` | Run up to 10,000 reproducible bot trials against the game logic in small batches. |
| `balance` | Simulate up to 1,000 complete matches and look for dominant, repetitive tactics. |
| `prove` | Find hidden rules, prove or refute them and add lasting property tests. |
| `fps` | Ramp safely toward 200 simultaneous effects or entities and pursue sustained 120 FPS. |
| `feel` | Play the build, identify friction and verify a focused game-feel improvement. |

See [playtesting](references/playtesting.md) for the selected modes. The optional [seed tool](scripts/seeds.py) creates deterministic run IDs and checks actual runner reports. It does not play the game.

## Protect the computer

Before delegating or launching tests, read [resource limits](references/safety.md). On macOS run each heavy local command through [guard.py](scripts/guard.py). All swarm skills share one heavy job slot. Start with one small case and one runner. Keep worker pools, rendering, recording and data growth bounded. Workers may prepare independent cases, but the coordinator owns execution. Stop on pressure, missing telemetry or a guard refusal. Save progress, report the limit and continue low-cost work. Never bypass a stop by relaunching unguarded.

## Operating rules

- Before any launch, isolate saves, accounts and external effects. Use only authorized local or isolated test environments in every mode. Keep real players, public servers, purchases, production data and leaderboards out of these runs. A game test grants no permission to bypass access controls.
- Launch the baseline, record the revision, input method, hardware, settings, current failures and success criteria. Keep an unchanged baseline and compare candidates on the same scenarios. Honor the project's design, including intentional asymmetry.
- Use independent workers for competing designs or disjoint seed ranges when useful and permitted. Respect profile and resource limits. Queue local builds and playtests sequentially. Stop on unsafe resource growth, runaway cost, data risk or a user budget limit. Save progress and a resume command. The large numbers describe workloads, never a requirement to launch thousands of processes.
- Share the user's trial cap across modes, variants, paired trials, replays and retests. Reserve room for verification. Adapt irrelevant mechanics, for example by measuring solve rates, moves and dead ends for a puzzle. If an adapter, renderer, machine, or test budget is missing, report precisely what ran, finish independent checks, and leave a reproducible way to continue. In audits stop at evidence and recommendations.
- Replay each failure, minimize it, fix the root cause within scope, then rerun the failing seed, the full affected batch and fresh holdout seeds. Preserve failing evidence separately from the retest. Keep the best verified change. Clean up only scratch artifacts created for this run after retaining evidence. Preserve other work.
- Launch the winning build and play representative scenarios with real input or an actual input driver. Report the build and device, selection rationale, executed versus planned runs, unique failures, replay commands, measured frame times, gameplay tradeoffs and remaining uncertainty. Distinguish simulation, rendered play and human judgments.

On Linux and other hosts, use equivalent live resource supervision for heavy jobs. The bundled guard requires macOS. If supervision is unavailable, keep to static review and lightweight bounded checks and report the untested work.

## Credit

This skill is part of the swarm collection inspired by [Lauren Tan (@poteto)](https://github.com/poteto) and her work on [pstack](https://github.com/cursor/plugins/tree/main/pstack).
