# Playtesting guide

## Variants

Choose one decision worth comparing. Keep a common baseline, test scene, seed list, control mapping and scoring rubric. Create up to five independent prototypes in isolated copies or feature flags, varying substantive gameplay approaches. Compare control response, readability, goal completion, failure modes, frame cost and complexity. Reject candidates that lose essential behavior. If a candidate cannot be played, label it unverified. The original may win.

## Bots and balance

Drive the real update loop with deterministic inputs. Apply the [resource limits](safety.md) to the whole run, including independent workers. Start with one short run in one process and reuse it for small batches after checking that resetting a match releases resources. Record engine version, build, map, tick rate, RNG streams, policies, starting state and inputs. Log event order or checkpoints for nondeterministic physics, clocks, network emulation or scheduling. A seed alone can be insufficient. Put timeouts on individual runs and treat a timeout, hang or missing result as incomplete or failed.

Exercise boundaries, fast motion, simultaneous actions, inventory limits, repeated pickup and drop, interrupted extraction, disconnects, reloads, checkpoints and death. Assert legal transitions, unique ownership, conservation after explicit sources and sinks, valid positions and reachable completion. Compare with an independent model when possible. Save a compact trace before the process exits. Preserve enough input to reproduce a crash even if the runner never returned a row.

For matches, mix straightforward play with camping, rushing, hoarding, stalling, route optimization and coordinated tactics. Pair seeds with swapped sides and spawns. Compare win rates, duration, time without meaningful choices, reward, variance and outcomes by matchup. Separate strong play from a strategy that removes counterplay. Check bot competence, map bias and player intent. Change one rule at a time. Retest baseline policies and unseen opponents. A simulation cannot establish that humans find a tactic boring.

### Optional seed manifest

From the skill directory, use a new scratch path for each run.

```sh
run="$(mktemp -d)"
python3 scripts/seeds.py plan "$run/plan.jsonl" --count 100 --start 1
python3 scripts/seeds.py check "$run/plan.jsonl" "$run/results.jsonl"
```

The plan emits one JSON object per line with an integer `seed`. Split it into disjoint batches or assign nonoverlapping ranges with `--start`. Connect the game's runner separately. Have it emit a single row per planned seed with `seed`, `status` equal to `pass`, `fail`, `crash` or `timeout`, and a nonempty `replay` path or command on every failure. Check one build and mode per report. Keep the plan, logs, traces and both original and final reports. The checker verifies accounting. Confirm the referenced replay actually reproduces each failure.

## Prove

Write explicit preconditions, state transitions, safety rules and progress assumptions. A proof by induction needs the initial state and every transition, including interruption and recovery. Tie the model to the actual game. Give a minimal input trace and resulting state for a violation. Distinguish checked proofs, finite bounds, sampled tests and open claims. Translate each confirmed defect into a generated property with its smallest failing example and replay seed. Verify the property catches the historical defect in isolation and passes on the candidate.

## FPS and simplification

Profile a normal scene first. Raise the number of simultaneous effects or entities gradually, for example 1, 10, 25, 50, 100 and 200. Hold each step briefly, check responsiveness, memory growth and frame stalls, and stop escalating at the first signs of strain. Report the highest safe level reached. Compare scenes with the same camera, resolution, effects, hardware, build flags and frame cap. Record warm-up, trial lengths, CPU and GPU time, frame-time median, p95, p99, dropped frames and peak memory. 120 FPS allows about 8.33 ms per frame. Report sustained results and hitches separately. Headless update rates cannot establish rendered FPS. Check visual effects, audio, collision, determinism and input latency after each change. If the device caps output, say so.

Pursue a 50% reduction of hand-written production code where safe. Measure the same files and counting rules before and after including new code. Prefer removing unused systems or duplicated work. Preserve safeguards, tests, readability and required gameplay. Report the actual reduction even if smaller.

## Feel

Choose a measurable symptom. For missed jumps, vary input buffering and late-jump tolerance near the edge, then replay input just before, at and after the cutoff. For combat, inspect aim assistance, hit feedback, camera motion, target silhouettes and sound priority. For driving, inspect momentum, weight transfer and drift recovery. For navigation, inspect sightlines, landmark visibility and time between meaningful choices. For progression, inspect resource flow, difficulty ramps, unfair burst damage and how the game teaches new rules. Compare paired recordings and verify that changes preserve intentional challenge.
