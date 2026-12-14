"""Prepare a public read-only demo from synthetic project data."""
import csv
import json
from pathlib import Path
from src.generate_data import generate
from src.pipeline import run
generate()
report=run()
root=Path("_site")
(root/"data").mkdir(parents=True,exist_ok=True)
with open("data/processed/monthly_summary.csv",newline="",encoding="utf-8") as f:
    months=list(csv.DictReader(f))
with open("data/processed/category_summary.csv",newline="",encoding="utf-8") as f:
    categories=list(csv.DictReader(f))
with open("data/processed/monthly_budgets.csv",newline="",encoding="utf-8") as f:
    budgets={r["month"]:float(r["budget_amount"]) for r in csv.DictReader(f)}
with open("data/clean/expenses_clean.csv",newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
payload={"months":[{"month":r["month"],"net":float(r["net_expense"]),"budget":budgets[r["month"]]} for r in months],"categories":[{"category":r["category"],"net":float(r["signed_amount"])} for r in categories],"transactions":rows,"quality":report}
(root/"data"/"dashboard.json").write_text(json.dumps(payload,ensure_ascii=False,allow_nan=False),encoding="utf-8")
(root/"index.html").write_text(Path("dashboard/index.html").read_text(encoding="utf-8"),encoding="utf-8")
print("Created public read-only HTML dashboard")
