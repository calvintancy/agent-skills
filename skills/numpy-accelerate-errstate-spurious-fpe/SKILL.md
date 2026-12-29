---
name: numpy-accelerate-errstate-spurious-fpe
description: "Diagnose unexpected NumPy floating-point warnings or exceptions during matrix operations on Apple Accelerate. Compare numerical results and alternate execution paths before changing error handling."
---

# Diagnose a floating-point warning in NumPy

Treat a warning as an unresolved numerical issue until the operation and its output have been checked. Record the warning category, failing operation, NumPy version, architecture, `np.show_config()` output, dtype, shapes, strides and thread settings.

1. Isolate the smallest failing expression with a deterministic input. Preserve array order and view layout. Check inputs for nonfinite values, extreme magnitudes, unsafe casts and domain problems. Verify expected output scale before running the operation.
2. Run the expression under `np.errstate(all="raise")`. Repeat on identical inputs with warnings recorded so the result can be inspected. Keep a diagnostic copy of the exception and any changes in downstream control flow.
3. Check finiteness and compare against a small independent computation. For a matrix product, use explicit dot products with higher-precision accumulation where practical. For a solve, check a scaled residual and conditioning. Finite output alone cannot establish accuracy.
4. Vary one element at a time, such as contiguous layout, array size or BLAS backend. Compare both the warning and the numerical error. Record which backend was actually loaded in each process.
5. If the result is verified and the diagnostic is isolated to one implementation, prefer a tested alternate calculation. When a local exception to the warning policy is warranted, scope it to the verified operation and warning category. Keep checks for nonfinite output and unacceptable residuals.

Include one deliberately invalid fixture to confirm genuine errors still surface. Report the observed behavior, independent comparison, numerical bound, scope of the workaround and whether backend attribution remains uncertain.
