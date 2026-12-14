import json
from pathlib import Path
import pandas as pd
CATEGORIES={"groceries":["grocery","supermarket","vegetables","milk"],"food":["restaurant","cafe","pizza","lunch"],"transport":["metro","uber","ola","fuel","bus"],"utilities":["electricity","internet","water bill"],"shopping":["amazon","shopping","clothes"],"healthcare":["pharmacy","medicine","doctor"],"education":["books","course","tuition"],"entertainment":["movie","netflix","concert"],"rent":["rent","hostel"]}
def categorise(description):
    return next((c for c,terms in CATEGORIES.items() if any(t in str(description).lower() for t in terms)),"uncategorised")
def clean_expenses(raw):
    required={"transaction_id","date","description","amount","entry_type"}
    if required-set(raw.columns): raise ValueError("Missing required columns")
    df=raw.drop_duplicates("transaction_id").copy()
    report={"input_rows":len(raw),"duplicates_removed":len(raw)-len(df)}
    df["date"]=pd.to_datetime(df.date,format="%Y-%m-%d",errors="coerce")
    df["amount"]=pd.to_numeric(df.amount,errors="coerce")
    df["entry_type"]=df.entry_type.astype(str).str.strip().str.lower()
    valid=df.date.notna() & df.amount.gt(0) & df.amount.lt(float("inf")) & df.entry_type.isin(["expense","refund"]) & df.transaction_id.notna()
    report["invalid_rows_removed"]=int((~valid).sum())
    df=df.loc[valid].copy()
    df["category"]=df.description.map(categorise)
    df["signed_amount"]=df.amount.where(df.entry_type.eq("expense"),-df.amount)
    df["month"]=df.date.dt.strftime("%Y-%m")
    df["date"]=df.date.dt.strftime("%Y-%m-%d")
    report.update(output_rows=len(df),uncategorised_rows=int(df.category.eq("uncategorised").sum()),net_expense=round(float(df.signed_amount.sum()),2))
    return df,report
def monthly_summary(df):
    return df.groupby("month",as_index=False).signed_amount.sum().rename(columns={"signed_amount":"net_expense"}).round(2)
def run(raw_path="data/raw/expenses.csv",clean_dir="data/clean",processed_dir="data/processed"):
    c,p=Path(clean_dir),Path(processed_dir)
    c.mkdir(parents=True,exist_ok=True);p.mkdir(parents=True,exist_ok=True)
    df,r=clean_expenses(pd.read_csv(raw_path))
    df.to_csv(c/"expenses_clean.csv",index=False)
    m=monthly_summary(df);m.to_csv(p/"monthly_summary.csv",index=False)
    df.groupby("category",as_index=False).signed_amount.sum().round(2).to_csv(p/"category_summary.csv",index=False)
    pd.DataFrame({"month":[f"2026-{i:02d}" for i in range(1,13)],"budget_amount":15000}).to_csv(p/"monthly_budgets.csv",index=False)
    r["monthly_reconciliation_pass"]=bool(abs(m.net_expense.sum()-df.signed_amount.sum())<0.005)
    (p/"data_quality.json").write_text(json.dumps(r,indent=2))
    return r
if __name__=="__main__": print(run())
