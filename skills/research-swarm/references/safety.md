# Resource limits for swarm workflows

Use one heavy local job at a time across these skills. This includes builds, servers, browsers, simulators, game engines, profilers and their workers. Allow at most two lightweight preparation workers per task, with no nested workers or per-case agents. Fall back to a single coordinator if the computer is busy. Give every delegate these limits and the same total budget.

## Before launch

- Inspect the runner for child pools, automatic retries, watch mode, unbounded logs and external calls. Set its own worker count to one, with finite case counts and timeouts. Use a single disposable instance and shut it down in the runner's cleanup. Avoid detached services. Point recordings at a private scratch directory. Keep short traces of failures and small samples of successes.
- On macOS, use the bundled guard. Run from the project directory, with `guard` set to the absolute path of this skill's `scripts/guard.py`. The first command checks availability. Stop here if it fails. The second form rechecks, holds the shared lock and supervises one foreground command. Substitute the project's actual runner, arguments and existing output directory.

```sh
python3 "$guard" check &&
python3 "$guard" --seconds 60 --watch "$output_dir" run -- "$runner" "$@"
```

- For an interactive tool that cannot be wrapped, use the host's equivalent live controls and exclusive execution if available. If supervision is unavailable, skip heavy runs. Continue static review and small bounded checks that are safe on the host. Do not assume a preflight check alone supervises a session.

## Cloud environments and other operating systems

The macOS guard uses `sysctl` and cannot supervise Linux. Use the host’s native controls when they provide equivalent live memory, CPU, storage, concurrency and time limits. Keep the same single-job budget across workflows. Without equivalent supervision, limit execution to small bounded checks and identify what still needs a suitable host.

## Scale in steps

Start with one short case. Inspect load, memory, responsiveness and cleanup before expanding. For cheap simulations try 10, then at most 100 per batch. Keep one rendered session, a short scenario or a few UI journeys per batch. Checkpoint after each case and recheck between batches. Increase only one dimension at a time. Large targets are totals across batches. The app and game planning tools accept at most 10,000 rows per file, 64 KiB per row and 16 MiB per input file. Keep large traces separate.

Stop early on noticeable UI lag, rising memory across resets, thermal warnings, paging, storage growth or repeated hangs. Do not keep retrying a failing batch or add workers to catch up. Save the last completed case and unrun range. After a pressure stop, wait for normal readings and address the cause before trying a smaller workload. If pressure persists, report incomplete coverage. Do not kill unrelated processes, clear caches globally, change system settings or increase limits to hit a target.

## What the guard enforces

- One advisory lock per local user across these skills. Each command gets a new process group, a 120-second default deadline and a 300-second maximum. Common native thread pools are set to one for the command. Record these conditions for performance comparisons.
- Refuse to start or stop on abnormal macOS memory pressure, swap use reaching the smaller of 4 GiB and 25% of RAM, swap growth of 256 MiB, less than 8 GiB free, or 1 GiB of growth on the working, temporary or watched volumes.
- Sample about once per second. Stop above 24 processes or at aggregate resident memory of one sixth of RAM or 3 GiB, whichever is lower. Refuse a one-minute load average of at least 90% of the logical CPU count at launch. During a run stop after three consecutive busy readings of that load or job CPU above one third of cores rounded down, with a minimum of one core.
- On a guard stop, send TERM to the launched process group, then KILL remaining members after two seconds. The guard reports the reason on stderr and exits 75. Ordinary runner exit codes pass through. Treat interrupted or missing results as incomplete.

Sampling cannot prevent instantaneous spikes or guarantee cleanup of detached children. Use conservative input sizes, explicit runner limits and ownership-aware cleanup even under supervision. The guard cannot control unrelated work or directly measure GPU memory and heat.
