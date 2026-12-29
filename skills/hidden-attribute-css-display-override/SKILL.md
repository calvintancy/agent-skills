---
name: hidden-attribute-css-display-override
description: "Use when setting the HTML hidden attribute leaves a component visible because its CSS still sets display."
---

# Fix visible elements marked hidden

Inspect the element immediately after the toggle. Check `element.hidden`, `hasAttribute("hidden")` and `getComputedStyle(element).display`. In developer tools, find the winning display declaration. A component's author styles can override the browser's default rule for hidden elements.

Keep the normal layout on the visible state and target the component narrowly.

```css
.panel:not([hidden]) { display: grid; }
.panel[hidden]:not([hidden="until-found" i]) { display: none; }
```

Preserve the browser's reveal behavior for `hidden="until-found"`. Use `element.hidden = false` or remove the attribute when showing the component. The string `hidden="false"` still leaves the attribute present.

Exercise both toggle directions with a keyboard and a pointer. Confirm hidden controls leave the tab order, focus returns to an appropriate control and showing the panel restores the intended layout across breakpoints. If the attribute changes back, trace state updates or rerenders.
