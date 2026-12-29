---
name: github-analysis-report-delivery
description: "Use when packaging a report for a GitHub release or fixing reader links between documentation, archives and rendered HTML."
---

# Deliver reports through GitHub

Identify the intended audience and entry point. Distinguish a repository file view, a raw file download, a release attachment and a rendered site. Verify which surface the reader needs and which publication actions are authorized.

1. Compare the default branch, release revision, build outputs and actual archive contents. A generated file may be absent from the tracked tree. Check capitalization, URL encoding and paths relative to the displayed document.
2. Build in a clean staging directory. Include required styles, scripts, figures, data and a short usage note only when approved for that audience. Check embedded data, metadata and links for private information.
3. Unpack into a new directory and open the report using its supported serving method. Test navigation, assets and relevant controls. Label numerical reproduction separately from display checks.
4. Use a versioned asset link for a fixed report and a stable latest link when the reader should follow updates. Use an authorized hosting surface if the report must run directly in the browser.
5. After an authorized release, compare downloaded checksums with the tested files. Follow the published README links with the intended reader's access. Investigate access errors without changing repository permissions unless explicitly requested.
