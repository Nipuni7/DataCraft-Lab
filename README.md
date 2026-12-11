<p align="center">
  <img src="assets/branding/header.svg" alt="DataCraft Lab" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Version-0.1.0-0D9488?style=flat-square" alt="Version">
  <img src="https://img.shields.io/badge/License-MIT-2DD4BF?style=flat-square" alt="MIT License">
  <a href="https://github.com/Nipuni7/DataCraft-Lab/actions/workflows/ci.yml">
    <img src="https://github.com/Nipuni7/DataCraft-Lab/actions/workflows/ci.yml/badge.svg?branch=main" alt="DataCraft CI">
  </a>
</p>

<p align="center">
  <a href="#05--installation-and-quick-start">Get Started</a>
  &nbsp; / &nbsp;
  <a href="docs/profiling.md">Technical Documentation</a>
  &nbsp; / &nbsp;
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

---

## 01 / The Idea Behind the Lab

### From raw data to meaningful understanding.

DataCraft Lab is an independent, open-source workspace
for exploring data science, analytical methods, and
machine learning through practical experimentation.

The project is built around a simple idea: understanding
data requires more than applying algorithms. It requires
curiosity, careful investigation, reliable methods, and
the ability to communicate meaningful findings.

Each development milestone transforms these principles
into practical, reusable, and documented implementations.

## 02 / Areas of Exploration

| Research Area | Focus |
| :--- | :--- |
| Data Engineering | Data preparation, validation, and quality assessment |
| Exploratory Analytics | Patterns, distributions, relationships, and visualisation |
| Statistical Analysis | Statistical reasoning and evidence-based interpretation |
| Machine Learning | Predictive modelling and model evaluation |
| Reproducible Research | Documented experiments and repeatable workflows |

## 03 / Development Philosophy

**Explore.** Ask meaningful questions and investigate the data.

**Engineer.** Build reliable, structured, and reusable solutions.

**Understand.** Interpret results critically and communicate findings clearly.

## 04 / Featured Engineering Milestone

### DCL-001 - Data Profiling Engine

The first engineering milestone introduces a reusable
Python utility for understanding the structure,
statistical properties, and quality of tabular datasets.

Rather than repeatedly writing exploratory analysis code,
users can generate a structured dataset profile through
a consistent Python interface.

| Component | Current implementation |
| :--- | :--- |
| Package | `datacraft-lab` |
| Version | `0.1.0` |
| Input | pandas DataFrame or CSV file |
| Output | Structured Python dictionary |
| Serialisation | JSON-compatible reports |
| Local validation | 16 automated tests passed |

## 05 / Installation and Quick Start

### Requirements

Python 3.12 is the currently validated development version.

### Installation

Clone the repository and create an isolated environment.

```bash
git clone https://github.com/Nipuni7/DataCraft-Lab.git
cd DataCraft-Lab
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install the package:

```bash
python -m pip install .
```

### Profile a DataFrame

```python
import json

import pandas as pd

from datacraft import profile_dataframe

data = pd.DataFrame({
    "age": [21, 23, None, 21, 25],
    "score": [85, 92, 78, 85, None],
    "category": ["A", "B", "A", "A", "B"],
})

report = profile_dataframe(data)

print(json.dumps(report, indent=2, allow_nan=False))
```

### Example Results

The synthetic dataset above produces the following
dataset-level measurements.

| Measurement | Result |
| :--- | ---: |
| Total rows | 5 |
| Total columns | 3 |
| Total cells | 15 |
| Missing cells | 2 |
| Missing cell percentage | 13.33% |
| Duplicate rows | 1 |
| Duplicate row percentage | 20.00% |

### Profile a CSV File

```python
from datacraft import profile_csv

report = profile_csv("path/to/dataset.csv")

print(report["data_quality"])
```

Replace the example path with an existing CSV file.

### Export a JSON Report

```python
import json
from pathlib import Path

destination = Path("outputs/profile.json")
destination.parent.mkdir(parents=True, exist_ok=True)

destination.write_text(
    json.dumps(report, indent=2, allow_nan=False),
    encoding="utf-8",
)
```

Generated reports are excluded from version control
through the repository's privacy rules.

## 06 / Data Profiling Capabilities

| Capability | Description |
| :--- | :--- |
| Dataset overview | Row count, column count, and total cells |
| Schema inspection | Column names and data types |
| Missing values | Counts and percentages |
| Duplicate detection | Repeated rows and their percentage |
| Numerical analysis | Mean, median, sample standard deviation, minimum, and maximum |
| Non-finite values | Identification of positive and negative infinity in numerical columns |
| Categorical analysis | Unique values and five most frequent categories |
| Input preservation | Profiling without modifying the original DataFrame |
| Report serialisation | JSON-compatible output |

For API details, behaviour, and known limitations,
see the [profiling documentation](docs/profiling.md).

## 07 / Technical Environment

### Implemented

| Technology | Role |
| :--- | :--- |
| Python | Core implementation |
| pandas | Tabular data processing |
| NumPy | Numerical operations |
| Pytest | Automated software testing |
| Setuptools | Python package building |
| GitHub Actions | Continuous integration |

### Future exploration

Matplotlib, Jupyter, and scikit-learn will be introduced
as visualisation, experimentation, and machine learning
capabilities are developed.

## 08 / Repository Architecture

```text
DataCraft-Lab/
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|-- assets/
|   `-- branding/
|       `-- header.svg
|-- data/
|-- docs/
|   `-- profiling.md
|-- experiments/
|-- notebooks/
|-- src/
|   `-- datacraft/
|       |-- __init__.py
|       `-- profiling.py
|-- tests/
|   `-- test_profiling.py
|-- .gitattributes
|-- .gitignore
|-- CONTRIBUTING.md
|-- LICENSE
|-- pyproject.toml
|-- requirements.txt
|-- requirements-dev.txt
`-- README.md
```

## 09 / Testing and Continuous Integration

Install the development dependencies:

```bash
python -m pip install ".[dev]"
```

Run the automated test suite:

```bash
python -m pytest -v
```

The initial test suite contains 16 tests covering
core functionality, input validation, CSV processing,
numerical edge cases, and JSON serialisation.

All 16 tests passed during local validation on
Windows with Python 3.12.10.

The CI workflow is configured to run automated
validation on Windows and Ubuntu with Python 3.12.

See [GitHub Actions](https://github.com/Nipuni7/DataCraft-Lab/actions)
for current remote execution results.

## 10 / Development Roadmap

- [x] Initialise the open-source repository.
- [x] Establish the project visual identity.
- [x] Establish the project architecture.
- [x] Implement a reusable data profiling utility.
- [x] Build and validate the initial Python package.
- [x] Introduce automated unit tests.
- [x] Configure continuous integration.
- [ ] Develop documented analytical experiments.
- [ ] Introduce exploratory visualisation utilities.
- [ ] Expand machine learning capabilities.

## 11 / Research and Engineering Standards

DataCraft Lab aims to follow these principles:

- Clear and maintainable implementation.
- Transparent experimental methodology.
- Responsible handling of datasets.
- Reproducible analytical workflows.
- Meaningful version control and documentation.
- Honest reporting of results and limitations.

Profiling reports may contain original categorical
values and statistical summaries. Review reports before
sharing them publicly, especially when working with
personal or confidential datasets.

Contributions are welcome through the documented
[contribution guidelines](CONTRIBUTING.md).

## 12 / About the Author

**Nipuni Theekshana**

BSc (Hons) Data Science Undergraduate

Interested in data-driven problem solving, intelligent
systems, machine learning, and reproducible research.

[GitHub Profile](https://github.com/Nipuni7)

## 13 / License

This project is distributed under the
[MIT License](LICENSE).

---

<p align="center">
  <sub>DATACRAFT LAB / EST. 2026</sub>
</p>

<p align="center">
  <i>Curiosity begins the journey. Understanding gives it purpose.</i>
</p>
