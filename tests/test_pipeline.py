import pandas as pd
import pytest
from src.pipeline import categorise,clean_expenses,monthly_summary
def sample():
    return pd.DataFrame([["1","2026-01-31","Cafe lunch",100,"expense"],["2","2026-02-01","Cafe refund",30,"refund"],["3","2026-01-31","Mystery",50,"expense"]],columns=["transaction_id","date","description","amount","entry_type"])
def test_unknown(): assert categorise("Mystery")=="uncategorised"
def test_boundary():
    d,r=clean_expenses(sample())
    assert dict(zip(monthly_summary(d).month,monthly_summary(d).net_expense))=={"2026-01":150,"2026-02":-30}
def test_duplicate():
    d,r=clean_expenses(pd.concat([sample(),sample()]))
    assert len(d)==3 and r["duplicates_removed"]==3
def test_missing():
    with pytest.raises(ValueError): clean_expenses(sample().drop(columns="date"))
