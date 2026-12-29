---
name: replication-package-ships-its-own-outputs
description: "Inspect a replication archive for stored intermediates and results. Use them to verify transcriptions, test a port and distinguish saved-output agreement from fresh computation."
---

# Check a replication package for saved results

List the contents and record the archive identity before running code. Inspect nested directories, binary data, serialized objects, logs, tables and figures. Treat untrusted archives and executable formats cautiously. Prefer safe inspection and isolated extraction.

## Determine the role of each file

Trace reads and writes from the entry point. Classify each relevant file as a source input, external dependency, generated intermediate, saved final result, presentation artifact or unknown. Identify files that are both read and written, precomputed branches and options that skip expensive calculations. A file's extension alone cannot establish its role.

Preserve the original files unchanged. In a separate working directory, test whether the pipeline can create each expected output from its stated inputs. If a stored intermediate is required, name the earliest stage that can be rerun independently.

## Compare three sources

1. Match the stored result to its reported counterpart. Verify labels, order, units, signs, precision, sample counts and any presentation transformation.
2. Compare a fresh computation to the full-precision stored value where available. Check dimensions, key sets, missingness and numerical tolerance. For ports, compare intermediate quantities to localize the first divergence.
3. Compare the fresh result directly to the publication as well. Investigate inconsistent versions, undocumented processing and rounding without changing the stated target.

Report each comparison independently. Specify whether the original code ran unchanged, needed compatibility edits, was independently implemented or remained unavailable. A stored match can verify a transcription even when the generating process remains unverified.
