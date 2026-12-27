import unittest
from src.analytics import *

class TestCategoryTotals(unittest.TestCase):
    def test_refunds_reduce_total(self):
        df = pd.DataFrame({"category": ["food", "food"], "signed_amount": [12, -2]})
        self.assertEqual(category_totals(df).net_expense.iloc[0], 10)

