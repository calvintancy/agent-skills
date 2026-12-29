import Darwin

// Compare a self-query with a query for one authorized test process.
let args = CommandLine.arguments
guard args.count <= 2,
      let pid = pid_t(args.dropFirst().first ?? String(getpid())), pid > 0 else {
    print("Usage: process-access [test-pid]")
    exit(2)
}

var info = proc_taskinfo()
let length = Int32(MemoryLayout<proc_taskinfo>.size)
let bytes = proc_pidinfo(pid, PROC_PIDTASKINFO, 0, &info, length)
let taskError = bytes <= 0 ? errno : 0
print("proc_pidinfo bytes=\(bytes) complete=\(bytes == length) errno=\(taskError)")

var usage = rusage_info_v2()
let status = withUnsafeMutablePointer(to: &usage) {
    $0.withMemoryRebound(to: rusage_info_t?.self, capacity: 1) {
        proc_pid_rusage(pid, RUSAGE_INFO_V2, $0)
    }
}
let usageError = status == 0 ? 0 : errno
print("proc_pid_rusage status=\(status) errno=\(usageError)")
