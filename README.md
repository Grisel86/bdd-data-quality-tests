# 🧪 BDD Data Quality Tests

> Automated data quality validation using BDD (Behavior-Driven Development) with Python, Behave, and Gherkin.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Behave](https://img.shields.io/badge/Behave-BDD-green)
![Gherkin](https://img.shields.io/badge/Gherkin-Feature%20Files-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Overview

This project demonstrates how to apply **Behavior-Driven Development (BDD)** methodology to **data quality validation**, a critical practice in Data Engineering and Data Governance.

Using Gherkin syntax to define data quality rules in plain language, and Behave to execute them as automated tests, this project validates:

- CSV file structure and schema integrity
- Null value detection and threshold compliance
- Duplicate record identification
- Data type validation
- API response validation (REST)
- Value range and business rule checks

## Why BDD for Data Quality?

In modern DataLake environments, data quality checks need to be:
- **Readable** by non-technical stakeholders (Data Governance, Business Analysts)
- **Automated** and integrated into CI/CD pipelines
- **Traceable** with clear pass/fail reporting

BDD bridges this gap by writing tests in natural language (Gherkin) that execute as real validations.

---

## Project Structure

```
bdd-data-quality-tests/
├── README.md
├── requirements.txt
├── .gitignore
├── behave.ini
├── features/
│   ├── csv_quality.feature        # CSV data quality scenarios
│   ├── api_validation.feature     # REST API validation scenarios
│   ├── business_rules.feature     # Business rule checks
│   ├── environment.py             # Behave hooks (setup/teardown)
│   └── steps/
│       ├── csv_steps.py           # Step definitions for CSV tests
│       ├── api_steps.py           # Step definitions for API tests
│       └── business_steps.py      # Step definitions for business rules
└── data/
    └── sample_dengue.csv          # Sample dataset for testing
```

---

## How to Run

### 1. Clone and install

```bash
git clone https://github.com/Grisel86/bdd-data-quality-tests.git
cd bdd-data-quality-tests
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run all tests

```bash
behave
```

### 3. Run specific feature

```bash
behave features/csv_quality.feature
```

### 4. Generate report

```bash
behave --format json -o reports/results.json
```

---

## Tech Stack

- **Python 3.10+**
- **Behave** — BDD test runner for Python
- **Gherkin** — Human-readable test specification language
- **Pandas** — Data manipulation and validation
- **Requests** — REST API testing

---

## Author

**Fabiana Grisel Gonzalez**
Data Quality Engineer | Data Science Student @ UNDEC

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Fabiana%20Grisel%20González-0077B5?logo=linkedin)](https://www.linkedin.com/in/fabiana-grisel-gonzalez)
[![GitHub](https://img.shields.io/badge/GitHub-Grisel86-181717?logo=github)](https://github.com/Grisel86)

---

## License

MIT License
