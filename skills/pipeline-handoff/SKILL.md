---
name: pipeline-handoff
description: "Use on explicit request to make a multistep analysis reproducible, verify its outputs and prepare a concise handoff."
---

# Hand off a reproducible pipeline

## Establish the result

Identify the question, the deliverable, the acceptance check and who can access the inputs. Record assumptions that could change the result. For sensitive work, keep raw inputs and intermediate artifacts in approved storage. A rerun recipe can describe where to supply inputs without disclosing them.

## Build a dependable run

1. Work in an isolated output directory. Record the code revision, runtime, dependency lock, input fingerprints, parameters and random seed when applicable. Use paths relative to a configurable root.
2. Separate acquisition, transformation, analysis and presentation. At each boundary check schema, units, keys, coverage and missingness. Report losses at joins and filters. Fail visibly on invalid inputs.
3. Make each stage safe to rerun. Write to a temporary destination, check the result and promote it only after success. Reuse a checkpoint only when its inputs, settings and code still match.
4. Start with a small fixture whose answer can be checked by hand. Run the full permitted job, then reproduce one headline value independently from an earlier stage. Distinguish these checks from inspection of existing outputs.
5. If authorized to delegate, use the [worker brief](worker.md). Resolve disagreements using the earliest stage that differs.

## Deliver

Give the result in ordinary language with units, uncertainty and material limitations. Link the exact artifact and the command that regenerates it. Identify skipped checks, unresolved assumptions and required access. Check the exported files for embedded metadata and private details before sharing. Keep publication a separate authorized action.


## Credit

[Lauren Tan (@poteto)](https://github.com/poteto) created [pstack](https://github.com/cursor/plugins/tree/main/pstack). [Open Pstack](https://github.com/ericlitman/open-pstack) is a separate port.
