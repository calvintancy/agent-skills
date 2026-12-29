import Darwin

// Scope the query to this process or one authorized test helper.
let args = CommandLine.arguments
guard args.count <= 2,
      let pid = pid_t(args.dropFirst().first ?? String(getpid())), pid > 0 else {
    print("Usage: helpers [test-pid]")
    exit(2)
}
var query: [Int32] = [CTL_KERN, KERN_PROC, KERN_PROC_PID, pid]
var result = kinfo_proc()
var bytes = MemoryLayout<kinfo_proc>.stride
let status = sysctl(&query, 4, &result, &bytes, nil, 0)
let errorCode = status == 0 ? 0 : errno
print("sysctl status=\(status) errno=\(errorCode) complete=\(status == 0 && bytes == MemoryLayout<kinfo_proc>.stride)")
