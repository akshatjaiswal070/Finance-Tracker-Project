"""Export reproducible Python-month reconciliation and optional Oracle proof."""
import csv
import json
from decimal import Decimal
from pathlib import Path

def read(path, key="net_expense"):
    with Path(path).open(newline="",encoding="utf-8") as f:
        return {r["month"]:Decimal(r[key]).quantize(Decimal("0.01")) for r in csv.DictReader(f)}

def main():
    expected=read("data/processed/monthly_summary.csv")
    source=read("data/clean/expenses_clean.csv","signed_amount") if False else None
    oracle=read("data/processed/oracle_monthly.csv") if Path("data/processed/oracle_monthly.csv").exists() else None
    out=[]
    for month in sorted(expected):
        value=expected[month]
        row={"month":month,"python_net":str(value),"oracle_net":str(oracle[month]) if oracle is not None and month in oracle else "NOT_RUN","oracle_status":"PASS" if oracle is not None and oracle.get(month)==value else ("MISSING" if oracle is not None else "NOT_RUN")}
        out.append(row)
    if oracle is not None and (set(oracle)!=set(expected) or not all(r["oracle_status"]=="PASS" for r in out)):
        raise AssertionError("Oracle monthly totals failed reconciliation")
    Path("reports").mkdir(exist_ok=True)
    with Path("reports/reconciliation.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
    print(json.dumps({"python_months":len(expected),"oracle_verified":oracle is not None,"rows":out},indent=2))

if __name__=="__main__": main()
