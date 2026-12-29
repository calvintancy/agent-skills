---
name: matlab-to-numpy-replication-port-traps
description: "Port a numerical workflow from MATLAB to NumPy or SciPy and isolate discrepancies in file loading, array semantics, linear algebra, solvers or random draws."
---

# Check MATLAB and NumPy equivalence

Freeze a small reference input and the expected results at intermediate steps. Record runtime versions, numeric types, solver options, sparse formats, random draws and library configuration. Reuse identical arrays when testing numerical code. Equal seed values across languages may produce different streams.

## Compare semantics

| Operation | Check |
|---|---|
| Import | Distinguish conventional MAT files from HDF5-backed files. Test dimension ordering, nested structures, complex values and sparse arrays. Use a trusted native export for unsupported objects. |
| Indexing | Translate one-based indexing and inclusive endpoints. MATLAB linear indexing follows column-major order. Use `ravel(order="F")` or `reshape(..., order="F")` deliberately. |
| Submatrices | For a Cartesian product of row and column indices use `a[np.ix_(rows, cols)]`. Two advanced index arrays can select paired elements instead. |
| Shapes | Preserve row and column axes through slicing, reductions and broadcasting. Transposing a one-dimensional NumPy vector leaves its shape unchanged. |
| Arithmetic | Distinguish matrix multiplication (`@`) from elementwise multiplication (`*`). For a complex conjugate transpose use `a.conj().T`. |
| Statistics | Specify the axis, handling of missing values and normalization. Check sample variance with `ddof=1` and define the singleton case explicitly. |
| Sparse arithmetic | Compare stored entries with implicit zeros before applying operations involving infinity, NaN or reciprocal values. Densification can change both results and memory use. |

## Localize numerical drift

1. Confirm that both programs solve the same mathematical problem. Record any differences in factorization, rank threshold, scaling, boundary behavior and operation order. Evaluate linear solves by residual and conditioning.
2. Inspect the options actually received by the solver, including stopping tests and iteration budgets. Check feasibility and objective values alongside exit codes. If several solutions are admissible, compare identified quantities.
3. Find the first diverging intermediate using the same shape, missing mask, values and ordering. Check a rectangular array, repeated indices, singleton dimensions and an ill-conditioned input.
4. Progress from hand-computed examples to saved intermediates and then a fresh run when available. Report each evidence source separately and retain a regression test at the first repaired discrepancy.
