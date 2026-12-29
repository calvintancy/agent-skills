---
name: publish-multipage-site-as-claude-artifacts
description: "Use when asked to publish linked HTML pages as Claude artifacts and the host supports creating and updating them."
---

# Prepare linked Claude artifacts

Verify publication scope, audience, host capabilities and page limits. Work on copies in a separate staging directory. Review all pages, embedded assets, links and metadata for information that should stay private before any upload.

1. Inventory entry pages, assets, fragments and outgoing URLs. Resolve local paths against each page's base. Reject references outside the intended tree. Build a source-to-destination table.
2. If stable destinations can be reserved privately, obtain one per page. Otherwise use an authorized draft workflow. If the host cannot update stable destinations, consider a single self-contained document with fragment navigation.
3. Use an HTML parser to rewrite links in the staged copies. Preserve relevant query strings and fragments. Handle relative paths, directory indexes and asset references. Leave approved external links intact. Flag unresolved targets.
4. Update each page in place and confirm its destination is stable. Test navigation using the actual host, including deep links, return links and browser restrictions.
5. Verify visibility under the intended reader's permissions. Share the entry point only within the authorized audience. If publication is unavailable, deliver the staged files and identify what remains unverified.
