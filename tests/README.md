# Testing and Validation

Automated testing is used to verify the behaviour
of reusable DataCraft Lab implementations.

## Test suite

The initial profiling test suite contains 16 tests.

| Area | Validation |
| :--- | :--- |
| Dataset structure | Dimensions and cell counts |
| Data quality | Missing values and duplicate records |
| Numerical analysis | Descriptive statistics and infinite values |
| Categorical analysis | Unique values and category frequencies |
| Edge cases | Empty datasets and single observations |
| Input validation | Invalid inputs and duplicate column names |
| CSV processing | Existing and missing CSV files |
| Reliability | Input preservation and JSON serialisation |

## Execute tests

From the repository root, install development dependencies:

```bash
python -m pip install ".[dev]"
```

Run the complete suite:

```bash
python -m pytest -v
```

## Local validation record

| Component | Result |
| :--- | :--- |
| Operating system | Windows |
| Python | 3.12.10 |
| pandas | 3.1.2 |
| NumPy | 2.5.5 |
| Pytest | 9.2.0 |
| Passed tests | 16 |
| Failed tests | 0 |

## Continuous integration

GitHub Actions is configured to execute automated
validation on Windows and Ubuntu using Python 3.12.

Current remote results are available through
[GitHub Actions](https://github.com/Nipuni7/DataCraft-Lab/actions).

## Testing principles

Tests use synthetic datasets and temporary files
rather than confidential or personal datasets.

Passing the existing test suite demonstrates
successful validation of the tested scenarios.
It does not establish complete code coverage
or guarantee correctness for every possible input.
