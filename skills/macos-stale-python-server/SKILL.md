---
name: macos-stale-python-server
description: "Investigate stale responses from a local Python development server on macOS after a restart. Check listening sockets, reloaders, port conflicts and caches."
---

# Identify the process serving a local request

Use the exact host and port from the client. Check both IPv4 and IPv6. A wildcard listener and an address-specific listener can complicate diagnosis.

```sh
lsof -nP -iTCP:"$port" -sTCP:LISTEN
ps -p "$pid" -o pid,ppid,lstart,comm
lsof -a -p "$pid" -d cwd
```

Set `pid` from the listener output before running the last two commands. Compare the launch time and working directory with the intended instance. Framework builds may label the executable `Python` with an uppercase P. A case-sensitive name search can miss it. A development reloader can also respawn a worker.

1. Check the latest startup output for bind errors. Give concurrent instances separate logs. If a system service holds the port, use a free loopback port and update the client.
2. When authorized, stop only the verified development instance through its normal shutdown mechanism. Confirm the old listener disappeared before restarting. Recheck the new PID and address.
3. Request a harmless endpoint directly and compare a controlled response marker with the current build. If the right process still serves stale content, inspect in-memory state, file paths, proxies and client caches separately.

Avoid printing environment variables, request bodies or credentials while diagnosing the process.
