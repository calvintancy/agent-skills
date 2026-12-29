---
name: review-swarm
description: "Review a product, feature, system or workflow from multiple perspectives. Use for a critique of real use, failure modes and simpler alternatives. Skip routine diff review and single-bug debugging."
---

# Review Swarm

Start with the outcome someone needs. What counts as success, what would make them give up, and what must never go wrong? Use those answers to decide what to examine.

For authorized Codex workers, use `gpt-6.3-astra` at `xhigh` for gathering evidence and `max` for high-impact findings and final recommendations. Keep Claude assignments intact. Respect the active profile and report unavailable routes without silently switching.

## Scope

`review-swarm` applies the relevant principles below. Name any subset to focus the review. Default to a read-only assessment. `audit` makes that explicit. Only implement changes when requested, including with `fix`. Preserve existing work, constraints and data. Use isolated experiments for actions that could affect real users, accounts or shared state. A review grants no permission to publish or change external systems.

Identify the target and available evidence. A concept supports a design critique. A working system supports observed trials. A recording supports observations about that recording. State the important limits and make progress with the evidence at hand.

## Principles

| Focus | How to apply it |
| --- | --- |
| `compare` | Keep the current approach as a candidate. Develop materially different alternatives, including a simpler one. Decide the success criteria first and apply them equally. Say which tradeoff would change the recommendation. |
| `journeys` | Follow a real task from intent to a useful result. Vary the person's knowledge, abilities, constraints and starting state. Try returning later, correcting a mistake and getting out. Check the final state, including what persists. |
| `stress` | Ask how a rushed, confused or highly optimizing user could expose a weakness. Try repetition, interruption, unusual ordering, degraded inputs and competing actions. Look for shortcuts that defeat the intended outcome. |
| `prove` | Turn a hidden assumption into a precise rule. Find the shortest counterexample or justify why the rule holds under stated assumptions. Distinguish proofs, bounded checks, sampled observations and open claims. Capture confirmed failures as repeatable properties. |
| `measure` | Measure the cost people actually experience, such as waiting, errors, effort or rework. Compare typical and demanding conditions on equal inputs. Separate a local speedup from a change in the whole task. |
| `simplify` | Remove a step, option, dependency or special case in a thought experiment or isolated trial. Check what breaks, who depends on it and whether the complexity simply moves elsewhere. Preserve accessibility, safety and recovery. |
| `feel` | Walk through the experience at the user's pace. Notice hesitation, unclear feedback, surprises and lost trust. Separate direct observations from predictions about what a person might feel. Identify a concrete way to test the prediction. |

## Evidence and decision

- For a broad review, establish a baseline and investigate the highest-consequence uncertainty first. Where useful and authorized, give independent reviewers the same evidence and criteria without suggesting an answer. Resolve disagreements by testing competing explanations. One reviewer can apply several perspectives. Never count imagined people as participants.
- Scale trials to risk, resources and the user's budget. Start small, vary conditions deliberately and expand where new failures appear. For automated trials, retain inputs, seeds, action order and outcomes. Count completed cases separately from plans, retries and timeouts. Stop when further trials are unlikely to change the decision or the budget is spent.
- Try to disprove your strongest finding. Reduce it to a reproducible example and compare with a case that should succeed. If a test is impossible, state what evidence would settle the question. Avoid invented scores, fixed quotas and approval predictions.
- Lead with the decision and why it matters. Rank distinct issues by impact and confidence. For each important finding give the trigger, consequence, evidence, smallest useful change and how to verify it. Say what works and should stay. If nothing warrants a change, say so and identify the limits of the review.
- In fix mode, address confirmed causes within scope. Keep a regression check where practical. Replay the failure, repeat the baseline and try fresh cases. Report measured gains, regressions and unresolved risks.

## Credit

This skill is part of the swarm collection inspired by [Lauren Tan (@poteto)](https://github.com/poteto) and her work on [pstack](https://github.com/cursor/plugins/tree/main/pstack).
