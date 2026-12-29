---
name: webgl-game-headless-playtest
description: "Use to automate a browser game's input and state checks, diagnose stalls and measure rendering under repeatable conditions."
---

# Playtest WebGL in a browser

## Establish a reproducible run

Serve the development build locally. Pin the browser, viewport, pixel ratio, input sequence, seed and asset set. Verify that a WebGL context exists and that a frame actually renders. Record whether rendering is hardware accelerated or software based. Capture console errors and context loss. Keep test hooks out of production.

## Exercise real interactions

Start with the visible controls. Use browser keyboard, pointer or touch events, including releases, focus changes and pause or resume. Assert the resulting state. For longer scenarios use a deterministic input script through the same input layer. Log transitions, elapsed simulation time and the last accepted input. Save a short trace and screenshot at the first failed assertion.

Set a wall-clock deadline and a separate progress check. On a stall, verify focus, readiness, time advancement and whether the driver still sees a valid action. Reproduce with a shorter sequence and normal timing. When testing state logic with accelerated fixed steps, advance all dependent clocks consistently and label that run separately.

## Measure performance

Warm up assets and shaders. Record frame intervals, slow percentiles, long tasks and the worst reproducible spikes at a fixed workload. Compare a normal refresh-limited run with an uncapped throughput test only where supported. Change one rendering option at a time. Repeat the original scenario after a fix. Headless timing alone cannot establish performance on the target device.
