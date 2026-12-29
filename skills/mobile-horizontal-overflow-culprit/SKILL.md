---
name: mobile-horizontal-overflow-culprit
description: "Use when a page scrolls sideways on a narrow screen or the document is wider than the viewport."
---

# Locate unintended horizontal scrolling

Reproduce at the affected width and zoom. Compare `document.documentElement.scrollWidth` with `clientWidth` after fonts, images and dynamic content have settled. Check for a correct viewport declaration.

Run the [local Playwright probe](scripts/overflow-probe.py) with a test URL and viewport width, for example `python3 scripts/overflow-probe.py http://localhost:8000 360` from this folder. It requires Playwright and its Chromium browser. Keep diagnostic output local.

- Inspect the bounding boxes of elements extending past the viewport and follow their parent chain. A wide table inside a correctly sized horizontal scroller is expected. Find the first ancestor whose own box escapes its container.
- Temporarily disable one suspect rule and remeasure the document. Check unbroken text, fixed widths, transforms, negative margins, full-viewport units, images and intrinsic flex or grid minimums. Check pseudo-elements and the left edge separately.
- Match the fix to the cause. Examples include `min-width: 0` on a flex child, `minmax(0, 1fr)` on a track, wrapping long text or constraining an image. Preserve deliberate scrolling.

Repeat at adjacent widths, with long translations and at larger text sizes. Confirm that the fix leaves controls accessible and scrolling regions usable.
