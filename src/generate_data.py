import csv, random
from datetime import date
from calendar import monthrange
from pathlib import Path

def generate(output="data/raw/expenses.csv",seed=137):
    rng=random.Random(seed)
    merchants=[("Supermarket groceries",180,850),("Cafe lunch",60,280),("Metro ticket",20,100),("Electricity bill",350,900),("Amazon shopping",200,1400),("Pharmacy medicine",90,650),("Course books",250,1100),("Movie tickets",150,450),("Mystery payment",40,180)]
    rows=[]
    for month in range(1,12):
        rows.append([f"RENT{month:02d}",f"2026-{month:02d}-01","Hostel rent",6500,"expense"])
        for i in range(25+month%4):
            desc,low,high=rng.choice(merchants)
            day=date(2026,month,rng.randint(1,monthrange(2026,month)[1]))
            rows.append([f"TXN{month:02d}{i:03d}",day.isoformat(),desc,round(rng.uniform(low,high),2),"expense"])
    rows += [["REF0001","2026-01-31","Amazon shopping refund",240,"refund"],["REF0002","2026-02-01","Cafe lunch refund",85,"refund"],["EDGE001","2026-02-28","Metro ticket",35,"expense"],["EDGE002","2026-03-01","Metro ticket",35,"expense"],["UNK0001","2026-11-30","Unknown merchant",145,"expense"]]
    p=Path(output);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f);w.writerow(["transaction_id","date","description","amount","entry_type"]);w.writerows(rows)
    return len(rows)
if __name__=="__main__": print(generate())
