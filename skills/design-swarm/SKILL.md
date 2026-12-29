---
name: design-swarm
description: "Explore deliberately different visual or interaction designs with working prototypes in a local switcher. Use for creative alternatives before choosing a direction. Skip routine styling, workflow hardening and game balance."
---

# Design Swarm

Explore competing solutions to one design problem. Keep the purpose, audience, core content, constraints and most important action constant so the user can see what each idea buys. A named count or format takes priority. Keep the original project untouched during exploration. Integrate a direction only when requested.

For authorized Codex workers, use `gpt-6.3-astra` at `xhigh` for building variants and `max` for consequential accessibility decisions and final design review. Keep Claude assignments intact. Respect the active profile and report unavailable routes without silently switching.

## Generate useful differences

- Identify the conventional approaches and what they do well. Seek up to five alternatives that vary the information hierarchy, spatial organization or interaction model. Pick fewer when the alternatives would be cosmetic. A different color palette alone rarely constitutes a distinct solution.
- Give each direction a short name, a specific hypothesis and a tradeoff. For example, a reading queue might center on a reading order, a visual shelf, time available, a single next recommendation, or an author index. Give every prototype the same titles and the same task.
- Build disposable, working slices with comparable polish. Focus on the core interaction, one meaningful state change and recovery. Preserve required content, accessible controls, familiar safety conventions and the user's platform. Use only authorized assets and local fixtures. Keep network, accounts, publishing and real transactions out of previews.

## Compare in one place

Use a single local switcher with one active prototype. Keep the comparison controls visually separate. Make switching keyboard-accessible, show the current direction and let the user inspect narrow and wide layouts. State whether switching resets state. For native designs, use an equivalent preview if feasible. Identify static mockups and untested interactions explicitly.

For trusted, self-contained HTML variants, the optional [switcher builder](scripts/switcher.py) produces one portable HTML file. Use inline styles, scripts and data assets. The preview blocks network resources and runs each selection in a new sandboxed frame. It does not make untrusted content safe. Use the project development environment for designs requiring modules, routing or a backend.

```sh
python3 scripts/switcher.py "$run/compare.html" --option "Queue" "$run/queue.html" --option "Shelf" "$run/shelf.html"
```

Launch the result. Exercise the same task in every variant, check switching, overflow, keyboard focus and interaction at target widths. Compare completion, discoverability, readability and the cost of recovery. Separate measured observations from taste judgments. Return the switcher, explain the strongest idea in each direction and recommend what to refine. If asked to integrate, preserve useful ideas without combining incompatible navigation models. Verify the combined result in the real application and remove experiment-only dependencies from the product.

## Resource limits

Read the [shared limits](references/safety.md) before delegating or executing. On macOS resolve the [guard](scripts/guard.py) relative to this file. Run `python3 "$guard" check` before starting and wrap each heavy foreground job with `python3 "$guard" --seconds 120 run -- COMMAND ...`. Use one heavy job across all swarms, at most two lightweight preparatory workers, no nested workers and a single budget including repeats. Pilot one case. Stop on pressure or missing supervision, preserve progress and report incomplete checks. Continue safe lightweight work. Respect configured providers, model roles and effort.

On Linux and other hosts, use equivalent live resource supervision for heavy jobs. The bundled guard requires macOS. If supervision is unavailable, keep to static review and lightweight bounded checks and report the untested work.

## Credit

This skill is part of the swarm collection inspired by [Lauren Tan (@poteto)](https://github.com/poteto) and her work on [pstack](https://github.com/cursor/plugins/tree/main/pstack).
