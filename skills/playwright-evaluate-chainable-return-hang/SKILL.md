---
name: playwright-evaluate-chainable-return-hang
description: "Use when a browser-side action runs but page.evaluate never resolves or returns an unexpected object."
---

# Diagnose a hanging Playwright evaluation

Check that the callback actually ran, the page stayed open and the expected frame was selected. Replace the expression with a constant, then restore one action at a time. An expression-bodied arrow returns the action's result. Playwright awaits promises and thenables. A library object with a callable `then` can therefore delay completion. A chainable return by itself does not prove the cause.

For a synchronous side effect, use a block body with no implicit return and inspect readiness separately.

```js
await page.evaluate(() => {
  window.widget.refresh()
})
await page.waitForFunction(() => window.widget.ready === true, null, { timeout: 5000 })
const count = await page.evaluate(() => window.widget.items.length)
```

Substitute the component's actual readiness condition. For genuine asynchronous work, await the operation explicitly, handle rejection and return only the small serializable result needed by the test. If the object must stay in the browser, consider a handle and dispose of it when finished.

Bound the whole test using the runner's deadline. Record the last completed action, page errors and pending requests. A timeout wrapper alone may leave browser work running. Clean up the isolated page or context after a failed run.
