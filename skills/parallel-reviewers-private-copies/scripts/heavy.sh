#!/bin/bash
# heavy.sh <command ...>: run a command when one of SLOTS slots is free (macOS lockf), so that many agents on one Mac never
# run more heavy jobs than it can hold.
# Settings: HEAVY_DIR (folder of the lock files, shared by all agents), HEAVY_SLOTS (default 3), HEAVY_THREADS (default 2).
D=${HEAVY_DIR:?set HEAVY_DIR to one folder that all agents share}
mkdir -p "$D"
T=${HEAVY_THREADS:-2}
export OMP_NUM_THREADS=$T OPENBLAS_NUM_THREADS=$T VECLIB_MAXIMUM_THREADS=$T POLARS_MAX_THREADS=$T
while :; do
  for i in $(seq 1 "${HEAVY_SLOTS:-3}"); do
    /usr/bin/lockf -k -s -t 0 "$D/$i.lock" "$@"
    rc=$?
    [ $rc -ne 75 ] && exit $rc   # 75: the slot is taken. A command that itself returns 75 would run again.
  done
  sleep 3
done
