"""Run project DDL, load CSV and test Oracle PL/SQL against Python totals."""
import csv
import json
import os
from datetime import date
from decimal import Decimal
from pathlib import Path

import oracledb

from src.load_oracle import main as load_oracle

def statements(path):
    content=Path(path).read_text(encoding="utf-8")
    return [x.strip() for x in content.split(";") if x.strip()]

def main():
    with oracledb.connect(user=os.environ["ORACLE_USER"],password=os.environ["ORACLE_PASSWORD"],dsn=os.environ["ORACLE_DSN"]) as connection:
        with connection.cursor() as cursor:
            for path in ("sql/01_schema.sql","sql/02_views_queries.sql"):
                for statement in statements(path):
                    if statement.upper().startswith("SELECT "):
                        continue
                    cursor.execute(statement)
            procedure=Path("sql/03_budget_check.sql").read_text(encoding="utf-8").strip().removesuffix("/").strip()
            cursor.execute(procedure)
        connection.commit()
    load_oracle()
    results=[]
    with oracledb.connect(user=os.environ["ORACLE_USER"],password=os.environ["ORACLE_PASSWORD"],dsn=os.environ["ORACLE_DSN"]) as connection:
        with connection.cursor() as cursor:
            with open("data/processed/monthly_summary.csv",newline="",encoding="utf-8") as f:
                expected={r["month"]:Decimal(r["net_expense"]) for r in csv.DictReader(f)}
            for month in [f"2026-{m:02d}" for m in range(1,13)]:
                cur_date=date.fromisoformat(month+"-01")
                status=cursor.var(oracledb.DB_TYPE_VARCHAR)
                spend=cursor.var(oracledb.DB_TYPE_NUMBER)
                budget=cursor.var(oracledb.DB_TYPE_NUMBER)
                cursor.callproc("check_monthly_budget",[cur_date,status,spend,budget])
                got=Decimal(str(spend.getvalue())).quantize(Decimal("0.01"))
                want=expected.get(month,Decimal("0.00")).quantize(Decimal("0.01"))
                assert got==want,(month,got,want)
                assert Decimal(str(budget.getvalue()))==Decimal("15000")
                want_status="BREACH" if want>Decimal("15000") else "OK"
                assert status.getvalue()==want_status,(month,status.getvalue(),want_status)
                results.append({"month":month,"python_net":str(want),"oracle_net":str(got),"budget":"15000","status":status.getvalue(),"match":True})
            cursor.execute("SELECT COUNT(*) FROM expenses")
            assert cursor.fetchone()[0]==305
            cursor.execute("SELECT COUNT(*) FROM categories WHERE category_name='uncategorised'")
            assert cursor.fetchone()[0]==1
    Path("reports").mkdir(exist_ok=True)
    Path("reports/oracle_verified.json").write_text(json.dumps({"verified_months":12,"transaction_rows":305,"rows":results},indent=2),encoding="utf-8")
    print("PASS: 12/12 Oracle vs Python totals and budget procedure checks")

if __name__=="__main__":
    main()
