# DCL-001 / Data Profiling Engine

> Understand the dataset before building the model.

**Package:** datacraft-lab<br>
**Version:** 0.1.0<br>
**Module:** datacraft.profiling<br>
**Validated environment:** Python 3.12.10

---

## 01 / Purpose

Data profiling provides an initial understanding of
a dataset before cleaning, visualisation, statistical
analysis, or machine learning.

The DataCraft profiling engine provides a consistent
interface for inspecting tabular datasets without
modifying the original DataFrame.

## 02 / Public API

### profile_dataframe

```python
profile_dataframe(data: pd.DataFrame) -> dict
```

Accepts a pandas DataFrame and returns a structured
profiling report.

| Parameter | Type | Description |
| :--- | :--- | :--- |
| data | pandas.DataFrame | Dataset to be analysed |

Raises TypeError for unsupported input types and
ValueError for duplicate column names.

### profile_csv

```python
profile_csv(path: str | Path, **read_csv_options) -> dict
```

Loads a CSV file using pandas and generates a
profiling report.

| Parameter | Description |
| :--- | :--- |
| path | Location of an existing CSV file |
| read_csv_options | Additional pandas read_csv arguments |

Raises FileNotFoundError when the specified file
does not exist. CSV parsing errors are propagated
from pandas.

## 03 / Report Structure

```text
report
|-- overview
|   |-- rows
|   |-- columns
|   `-- total_cells
|-- data_quality
|   |-- missing_cells
|   |-- missing_percentage
|   |-- duplicate_rows
|   `-- duplicate_percentage
`-- columns
    |-- name
    |-- dtype
    |-- missing_count
    |-- missing_percentage
    |-- unique_count
    `-- statistics or categories
```

Each numerical column includes valid count,
non-finite count, mean, median, sample standard
deviation, minimum, and maximum.

Other columns include unique counts and up to
five frequently occurring non-missing values.

## 04 / Measurement Definitions

| Measurement | Definition |
| :--- | :--- |
| Total cells | Number of rows multiplied by number of columns |
| Missing percentage | Missing cells divided by total cells, multiplied by 100 |
| Column missing percentage | Missing values divided by column length, multiplied by 100 |
| Duplicate percentage | Repeated rows divided by total rows, multiplied by 100 |
| Standard deviation | Sample standard deviation using pandas defaults |
| Valid numerical count | Number of finite, non-missing numerical observations |

Percentages are rounded to two decimal places.

When a percentage denominator is zero, the
engine returns 0.0.

Duplicate counts exclude the first occurrence
of each repeated row.

Positive and negative infinity are excluded from
numerical statistics and reported separately.

Unavailable numerical statistics are represented
by None, which becomes null during JSON serialisation.

## 05 / Usage Example

```python
import json

import pandas as pd

from datacraft import profile_dataframe

dataset = pd.DataFrame({
    "age": [21, 23, None, 21, 25],
    "score": [85, 92, 78, 85, None],
    "category": ["A", "B", "A", "A", "B"],
})

report = profile_dataframe(dataset)

print(json.dumps(report, indent=2, allow_nan=False))
```

### Verified example measurements

| Metric | Result |
| :--- | ---: |
| Rows | 5 |
| Columns | 3 |
| Missing cells | 2 |
| Missing percentage | 13.33% |
| Duplicate rows | 1 |
| Duplicate percentage | 20.00% |
| Mean age | 22.50 |
| Mean score | 85.00 |

These measurements were obtained during local
functional verification using synthetic data.

## 06 / CSV Configuration

Additional CSV reading options can be supplied
through keyword arguments.

```python
from datacraft import profile_csv

report = profile_csv(
    "dataset.csv",
    sep=",",
    encoding="utf-8",
)
```

The example requires an existing CSV file.

## 07 / Validation

The initial implementation was validated using
16 automated tests on Windows with Python 3.12.10.

The test suite covers standard inputs, numerical
edge cases, invalid inputs, CSV processing,
JSON serialisation, and input preservation.

See the [testing documentation](../tests/README.md)
for the validation methodology.

## 08 / Known Limitations

- The engine is intended for in-memory tabular datasets.
- Large datasets may require substantial memory.
- Nested or unhashable values are not explicitly supported.
- Categorical values are converted to strings in reports.
- Numerical statistics may lose precision for very large integers.
- Date and time columns do not have specialised temporal analysis.
- Missing values and infinite values are measured separately.
- Statistical outlier detection is not implemented.
- Correlation analysis and visualisation are future capabilities.
- Profiling does not establish whether a dataset is suitable
  for a particular machine learning task.

## 09 / Responsible Data Handling

Profiling reports can expose original categorical
values and potentially sensitive statistical summaries.

Use synthetic or appropriately authorised datasets
when sharing examples publicly.

Review all generated reports before publication.
The engine does not automatically anonymise data.

---

[Return to DataCraft Lab](../README.md)
