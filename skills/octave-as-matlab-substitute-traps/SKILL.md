---
name: octave-as-matlab-substitute-traps
description: "Evaluate whether GNU Octave can run a MATLAB workflow faithfully. Use when parsing, class behavior, numeric options or file interchange could alter a replication."
---

# Check a MATLAB workflow under GNU Octave

Run the smallest callable stage first. Record Octave and package versions, search path and the implementation selected by `which` for every critical function. Preserve the source and document compatibility edits separately.

## Test the boundaries

- **Text import.** Supply a fixture with a header, missing values, repeated delimiters and a trailing field. Assert column counts, types, delimiter handling, row alignment and real versus complex values. Reject a parse that silently changes the layout.
- **Objects and methods.** Test whether an object is copied or shared by mutating a disposable instance. Inspect property and method discovery before depending on reflection. Confirm defaults, overrides and changes made inside helper functions.
- **Rounding and indexing.** Test positive and negative half-way values, decimal scaling and endpoint behavior. Inspect shapes after implicit expansion or indexing. Keep display precision separate from stored values.
- **Optimization.** Identify the actual solver backend behind a compatibility function. Verify option support, bounds, starting values, derivatives and stopping rules. Compare feasibility, objective, residuals and termination reason.
- **Interchange.** Round-trip a small file with known shapes and values. Check precision, NaN, infinity and empty dimensions. Prefer a mutually supported binary format when text serialization loses required information.
- **File operations.** Test paths containing spaces and verify the actual destination after each move. Check return status and error text, including any helper process invoked by the runtime.

Compare with captured MATLAB intermediates when authorized and available. Otherwise use hand-derived fixtures and label native equivalence unverified. Report which stages ran unchanged, which needed compatibility changes and where behavior diverged.
