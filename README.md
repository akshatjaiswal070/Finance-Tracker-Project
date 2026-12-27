<div align="center">

# Personal Expense Tracker & Budget Dashboard

**Turn everyday transactions into actionable spending insights.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Analytics-150458?logo=pandas)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Oracle](https://img.shields.io/badge/Oracle-SQL%20%2F%20PLSQL-F80000)
![Power BI](https://img.shields.io/badge/Power%20BI-DAX-F2C811)
[![Python validation](https://github.com/akshatjaiswal070/Finance-Tracker-Project/actions/workflows/tests.yml/badge.svg)](https://github.com/akshatjaiswal070/Finance-Tracker-Project/actions/workflows/tests.yml)

ABES Engineering College · B.Tech CSE · Project 09 · Banking & Finance

</div>

## Overview

A personal finance analytics project that transforms synthetic expense records into categorised transactions, monthly spending summaries and budget breach alerts. The project combines Python data processing, an interactive Streamlit dashboard, Oracle database scripts and Power BI reporting guidance.

## Key features

- Reproducible generator with 305 synthetic INR transactions.
- Merchant-description keyword categorisation with an uncategorised fallback.
- Duplicate and invalid-record filtering.
- Refund-aware net expenditure and calendar-month aggregation.
- Interactive month and category filters, budget comparison, KPI cards and CSV export.
- Oracle relational schema, PL/SQL budget check and reconciliation loader.
- Automated Python validation through GitHub Actions.

## Architecture

```mermaid
flowchart LR
 A[Synthetic CSV] --> B[Python cleaning and categorisation]
 B --> C[Clean transaction CSV]
 C --> D[Monthly and category summaries]
 C --> E[Streamlit dashboard]
 C --> F[Oracle loader]
 F --> G[SQL views and PL/SQL]
 D --> H[Power BI reporting setup]
```

## Quick start

Requires Python 3.11 or a compatible Python version.

```bash
git clone https://github.com/akshatjaiswal070/Finance-Tracker-Project.git
cd Finance-Tracker-Project
python -m pip install -r requirements.txt
python -m src.generate_data
python -m src.pipeline
python -m pytest -q
streamlit run src/dashboard.py
```

Open the local address printed by Streamlit (normally http://localhost:8501). No Oracle installation is required for this local dashboard.

## Financial metrics

| KPI | Definition |
| --- | --- |
| Gross expenditure | Sum of expense entries |
| Refunds | Sum of refund entries |
| Net expenditure | Gross expenditure minus refunds |
| Remaining budget | Budget minus net expenditure |
| Budget utilisation | Net expenditure divided by budget |
| Budget breach | Net expenditure exceeds monthly budget |

## Repository structure

```text
Finance-Tracker-Project/
├── src/
│   ├── generate_data.py
│   ├── pipeline.py
│   ├── dashboard.py
│   └── load_oracle.py
├── sql/
│   ├── 01_schema.sql
│   ├── 02_views_queries.sql
│   └── 03_budget_check.sql
├── powerbi/
│   ├── README.md
│   └── measures.dax
├── docs/
│   ├── project.md
│   ├── REPORT.md
│   └── ORACLE_SETUP.md
├── tests/test_pipeline.py
├── .github/workflows/tests.yml
├── requirements.txt
├── requirements-oracle.txt
└── render.yaml
```

The pipeline generates the `data/raw`, `data/clean` and `data/processed` directories.

## Oracle integration

The relational model uses categories, expenses and monthly budgets. The budget procedure returns the monthly spend, budget and breach status. Follow the [Oracle setup guide](docs/ORACLE_SETUP.md) using a dedicated project schema. The loader replaces project-table data and checks monthly totals against Python before committing.

## Power BI

The [report setup guide](powerbi/README.md) and [DAX measures](powerbi/measures.dax) provide the basis for monthly trends, spending by category and budget KPIs. A native PBIX/PBIP report is not yet included.

## Validation and delivery status

| Component | Status |
| --- | --- |
| Python generation, pipeline and automated tests | Passed in [GitHub Actions](https://github.com/akshatjaiswal070/Finance-Tracker-Project/actions/runs/49339399557) |
| Streamlit dashboard | Implemented; browser validation not recorded |
| Oracle schema, procedure and loader | Implemented; live execution pending |
| Power BI measures and setup | Included; native report pending |
| Public hosting | Render blueprint included; deployment pending |

## Documentation

- [Project overview](docs/project.md)
- [Project report draft](docs/REPORT.md)
- [Oracle integration guide](docs/ORACLE_SETUP.md)
- [Power BI setup](powerbi/README.md)

---

All financial records are synthetic and intended for educational use. No real financial data or credentials are required for the sample dashboard.

<div align="center">

**Project 09 · Personal Finance Analytics**

</div>


## Expense analytics

The dashboard uses `src/analytics.py` for filtered totals, budget status and the
largest expenses. The module also provides daily totals, refund totals, spending
shares, rolling spend, monthly changes and budget utilisation.

Run the test suite with `python -m pytest` after installing requirements.
