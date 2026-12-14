# Power BI setup
Import generated expenses_clean.csv and monthly_budgets.csv. Relate a distinct month dimension to both tables. Measures: Net Spend = SUM(expenses_clean[signed_amount]); Budget = SUM(monthly_budgets[budget_amount]); Variance = [Budget] - [Net Spend]. Build monthly trend, category bar chart and KPI cards. Native PBIX has not been generated or tested.
