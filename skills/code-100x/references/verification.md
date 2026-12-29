# Regression tests and invariants

## Bugs

Inventory the available history for the requested project or date range. Include reachable local branches and tags, relevant diffs, renames, reverts, regressions in tests, release notes and authorized issue records. Commit subjects alone miss silent fixes. Deduplicate cherry-picks and group related commits by actual defect. Record shallow history, missing sources and ambiguous candidates. Without history, use available regression evidence and label new hypotheses separately.

For each distinct fix, retain a trace from its commit or issue to the violated rule, trigger, test and result. One general property can cover several fixes if it detects each failure. Keep minimal reproductions alongside generated cases.

- State a rule independent of the current implementation. Use an independently derived answer, reference implementation, metamorphic relation or state-machine model. For example, advancing time past an expiry must never make the expired item visible again without new input.
- Use the project's testing stack. Generate boundary cases, valid and invalid inputs, event sequences and relevant interleavings. Control clocks, random seeds and external effects. Use deterministic generators and shrinking or minimization when a library is unavailable. Preserve the seed and smallest failing case. Include known triggers explicitly.
- Demonstrate sensitivity on an isolated pre-fix version when feasible, then rerun on the corrected version. Never overwrite the working tree to replay history. If necessary, use a targeted mutation in scratch space and label it as such. Keep an honest record of untested regressions and properties that pass on a known faulty version.
- Where a useful property cannot yet be expressed, retain the strongest available regression test and explain the gap. Report distinct fixes covered, evidenced before/after failures, already covered fixes, and unresolved cases without double-counting.

## Prove

Map entry points, state transitions and trust boundaries. Infer candidate rules from preconditions, assertions, schemas, caller expectations, resource ownership and recovery paths. Consider identity, ordering, time, concurrency, cancellation, retries, persistence, permissions and numeric limits. Reconcile conflicting evidence with the intended contract before changing behavior.

For each candidate, write a precise claim with its domain, assumptions, relevant code and observable consequence. Separate required behavior from an accidental pattern. Try to falsify it with adversarial inputs and short transition sequences. Check assumptions are satisfiable and the relevant states reachable.

Use appropriate available proof tools or a rigorous checkable mathematical derivation. For inductive safety claims, prove the initial state and preservation under every permitted transition, including failures. For progress claims, state fairness and termination assumptions. Tie any abstraction to the implementation and identify gaps such as machine arithmetic or unseen interleavings. Keep runnable proof artifacts and replay commands when applicable.

Classify each result precisely.

- **Proved** — state the exact theorem, assumptions and proof method. Identify whether it covers the implementation or only a model. Formal proof requires a complete derivation or checked certificate with no unproved obligations.
- **Refuted** — give the minimized witness, expected and observed behavior, and reproduction. Distinguish a model trace from a reproduced program failure. Preserve the counterexample as a regression test in implementation mode.
- **Bounded or tested** — specify explored bounds, cases or seeds. Exhaustion of an explicitly finite domain proves only the claim over that domain.
- **Open** — name the missing assumption, proof obligation, inaccessible path or tool limit. Timeouts and passing random tests leave an unbounded claim open.

Recheck the claims against the final code. Keep the original counterexamples and show their final disposition. Limit completeness claims to the examined scope.
