---
name: open-data-file-download
description: "Use when a public data portal prepares exports asynchronously or returns a temporary download link."
---

# Download files from an open data portal

1. Resolve the dataset through the public catalog. Distinguish the dataset identifier, resource identifier and revision. Check redistribution terms and choose the machine-readable resource in the needed format.
2. Inspect the documented export workflow. Some endpoints create a job and return a status URL. Others immediately return a resource or a redirect. Follow the appropriate branch and keep the job identifier local.
3. Poll the existing job with a deadline, bounded backoff and any server retry guidance. Stop on a terminal failure. If a signed URL expires, request a fresh link through the portal. Keep signed URLs and authentication data out of logs and manifests.
4. Stream the download into a temporary file. Check status, expected host, media type and magic bytes. A successful HTTP response can contain a login page or a JSON error. Check archive member paths and size limits before extraction.
5. Validate the schema, encoding, delimiter, identifier widths, missing-value codes and row counts. Preserve the raw file. Convert to a working format separately and compare counts and sample values.
6. Save the public catalog URL, revision, retrieval timestamp, checksum and transformation steps. Atomically replace the working copy only after all checks pass.
