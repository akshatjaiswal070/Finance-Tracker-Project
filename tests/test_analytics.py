import unittest
from src.analytics import *

class TestCategoryTotals(unittest.TestCase):
    def test_refunds_reduce_total(self):
        df = pd.DataFrame({"category": ["food", "food"], "signed_amount": [12, -2]})
        self.assertEqual(category_totals(df).net_expense.iloc[0], 10)

class TestDailyTotals(unittest.TestCase):
    def test_groups_dates(self):
        df = pd.DataFrame({"date": ["2026-01-01", "2026-01-01"], "signed_amount": [2, 3]})
        self.assertEqual(daily_totals(df).net_expense.tolist(), [5])

