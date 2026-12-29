---
name: apple-silicon-cpu-time-mach-ticks
description: "Diagnose implausible CPU time or CPU percentages on macOS, especially when sampling Mach time counters on Apple silicon."
---

# Measure CPU usage with consistent units

Start by identifying the counter, its unit and the denominator of the reported percentage. For `proc_pid_rusage` check `ri_user_time` and `ri_system_time`. For `proc_pidinfo` with `PROC_PIDTASKINFO` check `pti_total_user` and `pti_total_system`. Confirm the unit for the actual API and OS build with a controlled workload.

1. Sample successful reads for the same PID and process start time. Reject counter resets, failed reads and nonpositive elapsed intervals.
2. Subtract the two user counters and the two system counters separately. For Mach absolute-time deltas, read the machine's timebase at runtime and scale each delta. Avoid integer truncation and large intermediate integer products.

```swift
import Darwin

func nanoseconds(fromMachTicks ticks: UInt64) -> Double? {
    var scale = mach_timebase_info_data_t()
    guard mach_timebase_info(&scale) == KERN_SUCCESS,
          scale.denom != 0 else { return nil }
    return Double(ticks) * Double(scale.numer) / Double(scale.denom)
}
```

3. `DispatchTime.now().uptimeNanoseconds` already measures nanoseconds. Apply the scale only to values in ticks, including raw `mach_absolute_time()` differences.
4. Calculate `100 * (userDeltaNS + systemDeltaNS) / elapsedNS` for a percentage of one logical CPU. A multithreaded process can exceed 100%. Divide by the active logical CPU count if reporting a fraction of total capacity.

Compare an idle interval with a bounded single-thread compute loop. A sustained busy thread should approach one logical CPU. Compare to a system tool over a similar interval, allowing for averaging differences. For process groups, report gaps when short-lived children start or exit between samples. Consider cumulative child accounting where supported.
