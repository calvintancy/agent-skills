---
name: python-dual-import-root-duplicate-classes
description: "Use when two classes appear identical but isinstance, registration, exception handling or identity checks disagree."
---

# Find duplicate Python module imports

Python caches imports by fully qualified module name. A source file loaded as both `package.typeset` and `typeset` can create two class objects. Reloading a module can also leave references to the old class.

Check the failing process directly. Compare `type(value) is Expected`, both classes' `__module__` and `__qualname__`, and the resolved files of the corresponding `sys.modules` entries. Inspect module aliases locally.

```python
from collections import defaultdict
from pathlib import Path
import sys

origins = defaultdict(list)
for name, mod in list(sys.modules.items()):
    source = getattr(mod, "__file__", None)
    if source:
        origins[Path(source).resolve()].append((name, id(mod)))
duplicates = {k: v for k, v in origins.items() if len({i for _, i in v}) > 1}
```

Restrict the result to the relevant package. Inspect path modifications, test configuration and launch commands. Prefer one package root and consistent package imports. Use `python -m package.entrypoint` when appropriate. Keep shared classes out of a module that also runs as `__main__`.

Restart in a clean process and exercise the original failing path. Verify identity and behavior across command-line and test entry points. Avoid weakening type checks to hide duplicate imports.
