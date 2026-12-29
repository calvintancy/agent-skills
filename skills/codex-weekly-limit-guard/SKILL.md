---
name: codex-weekly-limit-guard
description: "Check the local Codex weekly allowance when the user requests a quota reserve for a long-running task."
---

# Codex Weekly Limit Guard

## Outcome

Keep a long-running task above the user's reserved main weekly Codex allowance. The main allowance is distinct from any model-specific Spark allowance.

## Activate

Use when the user wants quota supervision. Agree on a reserve before starting. The script defaults to 10 percent.

From the directory containing this skill, query the local meter only with authorization.

```sh
python3 -B -W error scripts/check_weekly_limit.py
```

Pass `--threshold <percent>` only when the user sets a different floor.

The checker opens a short-lived read-only Codex TUI, submits `/status`, parses the first weekly limit before the Spark section, and closes the session. It never submits `/usage` or redeems a reset.

## Decision contract

| Exit | Meaning | Action |
|---:|---|---|
| 0 | Main weekly remainder is above the threshold | Continue. |
| 10 | Remainder is at or below the threshold | Stop new work and all token-consuming agents. |
| 2 | Authoritative status is unavailable | Fail closed for new token-consuming work. |

Check before each new agent spawn, after each agent completion or major verification phase, and at least every 15 minutes while agents are active. The meter is discrete and may update after work is billed, so do not promise sub-percentage precision.

At exit 10, preserve completed receipts, close active model agents, and write a durable resume handoff with the percentage, reset time, active process handles, completed work, and exact resume command. Do not mark the user's goal complete or blocked merely because the quota floor was reached. Local non-model verification may finish only when it does not require another assistant turn to make it safe.

## Common mistakes

- Do not use API spend dashboards as the Codex subscription meter.
- Do not parse the Spark weekly allowance as the main allowance.
- Do not start a new model session merely to estimate future usage.
- Do not redeem a usage reset without explicit authorization.
