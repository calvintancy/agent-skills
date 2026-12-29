---
name: pandas-3-str-dtype-scan-false-negative
description: "Use when a pandas 3 text scan silently skips strings or a conversion truncates labels and merges distinct groups."
---

# Verify text column coverage in pandas

A scan restricted to `object` can skip dedicated string dtypes. Include both, and inspect categorical and mixed columns when they are in scope. Use a fixture with a known match in each supported representation.

```python
from pandas.api.types import is_object_dtype, is_string_dtype
import pandas as pd

def text_candidates(frame):
    for name, series in frame.items():
        dtype = series.dtype
        if (is_string_dtype(dtype) or is_object_dtype(dtype)
                or isinstance(dtype, pd.CategoricalDtype)):
            yield name, series
```

Decide how to handle bytes, numbers and nested objects explicitly. Use nullable strings for text operations, with a deliberate missing-value policy. Record files read, columns examined, non-null counts and exclusions. Fail a required scan if it examined nothing. Avoid exposing matched content in shared logs.

For conversion to NumPy, inspect the resulting dtype and width. A fixed-width string array can silently truncate long values. Where variable lengths matter, try `series.to_numpy(dtype=object)` and confirm missing-value semantics. Compare lengths, unique counts and a round trip of representative labels before using converted keys.
