---
name: poteto-prompt
description: Use when asked for Poteto Prompt or to combine multiple skills for one task. Choose and run the relevant app, design, game, mutation, research and review swarms, Code 100x (codex100) and Do the Hard Thing.
---

# Poteto Prompt

Choose the skills yourself and do the work. A bare invocation continues the current task. If there is no clear task, ask for the outcome and target. Keep `poteto-mode` and `poteto-help` separate.

## Understand the request

- **Default** — Pick the smallest combination that covers the goal. A specific skill or mode named by the user takes priority. Respect exclusions and the requested level of effort.
- **All** — Consider all eight skills, run every applicable part and briefly account for omissions. Keep the same target and respect any narrower instructions.
- **Audit** — Investigate and run permitted checks in isolation. Leave the original untouched. A review or feasibility question also defaults to read-only.
- **Plan** or **prompt only** — Return the proposed sequence or a paste-ready prompt and stop before execution. For `help`, show the choices and one example.

Modifiers can combine. For example, `all audit` widens coverage while keeping the task read-only. Plain language works too.

## Choose by outcome

| What the user needs | Skill and focus |
| --- | --- |
| Assess a product or workflow from several perspectives, rank risks or find simpler alternatives | [review-swarm](../review-swarm/SKILL.md) |
| Compare distinct interactive design directions before choosing one | [design-swarm](../design-swarm/SKILL.md) |
| Exercise an app journey, interruptions, recovery, persistence or responsiveness | [app-swarm](../app-swarm/SKILL.md) |
| Playtest mechanics, balance, game feel or frame pacing | [game-swarm](../game-swarm/SKILL.md) |
| Reproduce an empirical result, reconcile estimates or challenge assumptions | [research-swarm](../research-swarm/SKILL.md) |
| Find defects a passing test suite misses and strengthen its checks | [mutation-swarm](../mutation-swarm/SKILL.md) |
| Pursue 100× speed, halve code, convert past bugs to properties or prove invariants | [code-100x](../code-100x/SKILL.md) — `speed`, `shrink`, `bugs`, `prove` respectively. Accept `codex100`, `codex100x` and `code100x` as aliases. |
| Trace a recurring failure to its cause or push a bottleneck toward a hardware limit | [do-the-hard-thing](../do-the-hard-thing/SKILL.md) — keep cold fixes simple. |

Pass the selected modes explicitly. Keep extra goals in the guides out of scope. For instance, an FPS request alone gives no reason to halve the code. A standalone `codex100 all` covers its four modes. Combine `speed` with Do the Hard Thing using one benchmark. Ordinary slowness alone calls for root-cause measurement without a 100× target.

## Run one coordinated task

1. Briefly name the selected skills and what each will establish. Open each selected `SKILL.md` relative to this file, or resolve the exact name through the host's installed skills. Read the referenced guides the task needs. If one is missing, say which part is blocked and continue independent work. Never claim an unread skill ran.
2. Define the success check and capture one starting state. Order work by dependency. For example, reproduce a duplicate order with App Swarm, fix the cause with Do the Hard Thing, then use Mutation Swarm if the user wants to challenge the tests. Replay the original failure against the final version.
3. Carry the user's scope through every step. Keep experiments isolated, respect the selected skills' resource guards and share their heavy job slot. Use authorized independent workers where useful. Give each a bounded task and the relevant skill, without recursively invoking this router. Keep one owner for integration. Follow the active model configuration and report unavailable routes.
4. Return one result with the changes or ranked findings, supporting evidence and remaining uncertainty. Distinguish measured improvements from targets. Skip unrelated workflows.
