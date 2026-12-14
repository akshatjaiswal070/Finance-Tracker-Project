import os,csv
from datetime import date
from decimal import Decimal
import oracledb
def main():
    with oracledb.connect(user=os.environ["ORACLE_USER"],password=os.environ["ORACLE_PASSWORD"],dsn=os.environ["ORACLE_DSN"]) as conn:
        with conn.cursor() as cur:
            for table in ("expenses","monthly_budgets","categories"):
                cur.execute("DELETE FROM "+table)
            with open("data/clean/expenses_clean.csv",newline="") as f: rows=list(csv.DictReader(f))
            for category in sorted({r["category"] for r in rows}):
                cur.execute("INSERT INTO categories(category_name) VALUES (:1)",[category])
            cur.execute("SELECT category_name,category_id FROM categories")
            ids=dict(cur.fetchall())
            cur.executemany("INSERT INTO expenses(transaction_id,transaction_date,description,amount,entry_type,category_id) VALUES (:1,:2,:3,:4,:5,:6)",[(r["transaction_id"],date.fromisoformat(r["date"]),r["description"],Decimal(r["amount"]),r["entry_type"],ids[r["category"]]) for r in rows])
            with open("data/processed/monthly_budgets.csv",newline="") as f:
                cur.executemany("INSERT INTO monthly_budgets VALUES (:1,:2)",[(date.fromisoformat(r["month"]+"-01"),Decimal(r["budget_amount"])) for r in csv.DictReader(f)])
            cur.execute("SELECT TO_CHAR(spend_month,'YYYY-MM'),net_expense FROM v_monthly_spend ORDER BY spend_month")
            actual={m:Decimal(str(n)).quantize(Decimal(".01")) for m,n in cur}
            with open("data/processed/monthly_summary.csv",newline="") as f: expected={r["month"]:Decimal(r["net_expense"]) for r in csv.DictReader(f)}
            assert actual==expected,(actual,expected)
            with open("data/processed/oracle_monthly.csv","w",newline="") as f:
                w=csv.writer(f);w.writerow(["month","net_expense"]);w.writerows(actual.items())
            conn.commit()
            print("Oracle reconciliation passed")
if __name__=="__main__": main()
