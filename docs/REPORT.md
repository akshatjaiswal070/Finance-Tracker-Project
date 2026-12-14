# Personal Expense Tracker and Budget Dashboard
ABES Engineering College | Project 9 | Banking and Finance

## Objective
Categorise synthetic transactions, measure monthly net expenditure and detect budget breaches.

## Architecture
CSV generator → Python cleaning and categorisation → clean CSV and monthly aggregates → Oracle reconciliation and Streamlit/Power BI reporting.

## Data model
Categories (1) to expenses (many) via category_id. Monthly budgets are keyed by month. Refunds subtract from gross expenditure. Month intervals are half-open.

## Validation
Tests cover unknown categories, duplicates, month boundaries and missing columns. Oracle loader compares monthly aggregates against Python. Live Oracle and native Power BI evidence are pending.

## Limitations
Synthetic data cannot establish real spending patterns. Keyword classification can misclassify merchants. Streamlit is a supplementary dashboard, not a replacement for the required native Power BI report.
