# Source Architecture

The source directory contains reusable Python
implementations developed within DataCraft Lab.

## Package structure

```text
src/
`-- datacraft/
    |-- __init__.py
    `-- profiling.py
```

| Module | Responsibility |
| :--- | :--- |
| __init__.py | Public package interface and version |
| profiling.py | Dataset profiling and data quality analysis |

The project follows a src-layout package structure
to separate reusable implementation from tests,
experiments, and documentation.

Public functions are exposed through the
datacraft package interface.

```python
from datacraft import profile_dataframe, profile_csv
```

See the [API documentation](../docs/profiling.md)
for implementation behaviour and limitations.
