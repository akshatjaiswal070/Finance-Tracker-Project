# Personal Expense Tracker and Budget Dashboard

**ABES Engineering College · 2nd Year B.Tech CSE · Project 9 · Banking and Finance**

Python expense categorisation, monthly reconciliation, Oracle SQL and PL/SQL budget checks, and Streamlit dashboard. Synthetic sample data.

## Setup
```powershell
pip install -r requirements.txt
python -m src.generate_data
python -m src.pipeline
python -m pytest -q
streamlit run src/dashboard.py
```

## Deliverables
Python pipeline, sample CSV, monthly summaries, SQL scripts, tests, dashboard and Power BI build guidance.

## Limitations
Native Power BI PBIX, live Oracle verification and public deployment remain pending.
