---
name: brand-rename-sweep-blind-spots
description: "Use when renaming a product across code, configuration, generated assets and public-facing text."
---

# Audit a product rename

Start with a list of approved changes. Separate display names from persistent identifiers. Changing a storage key, bundle identifier, URL, cookie, callback path or event name can require a compatibility plan.

1. Search tracked paths and content for spelling, case, punctuation, whitespace, slug, package-name and environment-variable variants. Check HTML entities, escaped strings, URL encoding, Unicode normalization and localized versions.
2. Inspect document titles, social previews, accessible labels, application manifests, icons, screenshots, templates, sample configs and generated metadata. Review build and deployment settings without printing secret values.
3. Classify each hit. Keep attribution, historical records and required compatibility aliases intact. Plan migrations and redirects separately where authorized.
4. Change source templates first. Regenerate derived artifacts in a clean build and inspect the rendered result, including cached entry points and installed-app labels.
5. Search again across the deliverable and its filenames. Record intentional exceptions and their reason. Exercise both a clean setup and an upgrade with existing state.
