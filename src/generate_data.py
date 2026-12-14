import csv, random
from datetime import date,timedelta
from pathlib import Path
def generate(output="data/raw/expenses.csv",seed=42):
    rng=random.Random(seed)
    merchants=["Supermarket groceries","Cafe lunch","Metro ticket","Electricity bill","Amazon shopping","Pharmacy medicine","Course books","Movie tickets","Hostel rent","Mystery payment"]
    rows=[]
    for i in range(1,301):
        day=date(2026,1,1)+timedelta(days=rng.randrange(334))
        desc=merchants[rng.randrange(len(merchants))]
        amount=round(rng.uniform(40,1800),2)
        rows.append([f"TXN{i:04d}",day.isoformat(),desc,5500 if "rent" in desc else amount,"expense"])
    rows += [["REF0001","2026-01-31","Amazon shopping refund",300,"refund"],["REF0002","2026-02-01","Cafe lunch refund",125,"refund"],["EDGE001","2026-02-28","Metro ticket",25,"expense"],["EDGE002","2026-03-01","Metro ticket",25,"expense"],["UNK0001","2026-11-30","Unknown merchant",99,"expense"]]
    p=Path(output); p.parent.mkdir(parents=True,exist_ok=True)
    with p.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f);w.writerow(["transaction_id","date","description","amount","entry_type"]);w.writerows(rows)
    return len(rows)
if __name__=="__main__": print(generate())
