# Testing an app workflow

## Variants

Choose one consequential decision. For a lengthy form, compare an edited single page, a guided sequence and an editable summary. For a slow search, compare different ways to narrow results. Use isolated copies or reversible flags. Keep business rules, data, required confirmations and evaluation tasks fixed.

Decide the comparison order before testing. For example, reject data loss or a newly inaccessible action first, then compare successful completions, correction effort, elapsed time and maintenance cost. Give each candidate the same opportunities to fail. Count discarded attempts and blocked paths. A mockup can support a design observation. Only a running variant can win an execution comparison.

## Journeys and bots

Use a real entry point, such as a browser, simulator, native UI driver, command line or the app's own state transition functions. For fast local logic, scale toward 10,000 seeded journeys across small [guarded batches](safety.md) when useful. Exercise representative and failing paths through the rendered interface where available. Track coverage of actions, transitions and outcomes separately from the number of seeds.

- Start with an empty account, a returning user or a large existing collection. Vary legitimate roles and input methods where supported.
- Mix purposeful completion with mistakes, correction, cancellation, back navigation, repeated actions and resuming later. Include boundaries such as empty input, maximum sizes, Unicode and time changes where relevant.
- Establish expected results from the product rules or an independent observation. Check visible feedback, then reopen or read back from a fresh session. A success banner alone cannot establish persistence.
- Reset between independent cases. Record initial fixtures, build, seed, action order, clock, relevant responses and checkpoints. For races, capture the actual completion order. Save inputs before dispatch so a crash leaves a replay trail. Bound each run and count missing results separately.

## Recovery

Pick the operation where an interruption costs the user most. Exercise both sides of the point where the change becomes durable. Use controlled local faults and paired normal runs. For inexpensive stateful runners, up to 1,000 recovery trials can expose rare ordering bugs. Scale down for device runs. These numbers describe total work for the mode across builds, subject to the user's shared cap. They never specify concurrency.

| Situation | What to check |
| --- | --- |
| Save fails before commit | The app reports the failure, retains recoverable input as promised and permits a safe retry. |
| Save commits but the reply is lost | Retry the same intent. Check the durable record count and side effects. Then try two genuinely distinct intents to catch overzealous deduplication. |
| An earlier response arrives last | The final view and saved state match the app's ordering or conflict rule. |
| User leaves, goes offline or restarts | Reopen with the same identity. Verify pending work, cancellations, sync and any deliberate discard. |

Choose cases the app supports. When minimizing a failure, remove actions and reduce the fixture while retaining the same violated rule. Pair the shortest failing trace with a nearby passing one.

## Prove

State preconditions, allowed actions and the invariant or progress claim. For example, one confirmed request creates at most one order, even when its reply is lost. Include recovery paths, distinguish logical requests from attempts, and state assumptions about durable storage and retries. Tie the rule to the implementation. Distinguish a proof covering every transition, bounded exploration, sampled tests and open questions. In implementation runs, show that the regression test catches the original defect and passes on the chosen build.

## Performance

Use a representative workload and a credible heavy case, such as opening a large project or filtering a long list. Match build flags, device, data size and network conditions. Separate cold and warm starts. Alternate baseline and candidate order, recording sample counts, timeouts and errors. Increase data size gradually in a single session and stop at the first sign of resource pressure. Time the interval from input to correct usable output. Split out service, storage and rendering costs when useful.

Report raw samples for small runs or median and tail latency for adequate samples, plus relevant frame stalls, peak memory or repeated-use growth. Use project budgets and check the full task again after optimization. Do not extrapolate service timings to UI responsiveness. Prefer removing redundant work when the result stays correct.

## Feel and accessibility

Walk the task at a realistic pace with the supported controls. On web or desktop, try keyboard-only operation, focus order and return, zoom and narrow layouts. On mobile, try touch targets, the open keyboard, larger text and resume. Inspect accessible names, roles, announcements and error associations. Report actual assistive technology use separately from tree inspection.

Look for a concrete friction point, such as losing focus after validation or not knowing whether a save completed. Compare steps, wrong turns, time waiting and the ability to recover. Verify the change under slow and failed responses. Keep useful safeguards. Label predicted human reactions as hypotheses.

## Optional trial accounting

Run from the skill directory. Use a fresh private directory and choose counts within the total budget. This example plans 12 cases split across two flows. Running the same plan on two builds costs 24 attempts before replays.

```sh
run="$(mktemp -d)"
python3 scripts/trials.py plan "$run/plan.jsonl" --flow create --flow edit --count 12
```

Give the app's driver each JSON line containing `seed` and `flow`. Split the plan into disjoint subsets for workers. Collect one result per case per build, retaining both fields. Add a distinct `build` label, `status` and, for every non-pass, a nonempty `replay` command or trace path. Supported statuses are `pass`, `fail`, `crash`, `timeout` and `blocked`. Record a pass only after checking the outcome. Keep retries and holdouts in separate reports. Use `--start` to allocate fresh seeds.

```json
{"seed":1,"flow":"create","build":"before","status":"fail","replay":"traces/create-1.json"}
```

Check the runner's reports once they exist. Use the second command for a paired comparison.

```sh
python3 scripts/trials.py check "$run/plan.jsonl" "$run/before.jsonl" --build before
python3 scripts/trials.py check "$run/plan.jsonl" "$run/after.jsonl" --build after \
  --baseline "$run/before.jsonl" --baseline-build before
```

Exit 0 means all current cases passed and any supplied baseline is complete. Exit 1 flags non-passing current results or missing rows on either side. Exit 2 signals invalid input. Review paired changes, including newly blocked cases, before selecting a build. Verify replay evidence separately. The tool cannot establish that the runner exercised the app or that its assertions were correct.
