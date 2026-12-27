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

class TestBudgetStatus(unittest.TestCase):
    def test_boundary(self):
        result = budget_status(pd.DataFrame({"net_expense": [10, 11]}), 10)
        self.assertEqual(result.status.tolist(), ["OK", "BREACH"])
        with self.assertRaises(ValueError):
            budget_status(result, -1)

class TestRefundTotals(unittest.TestCase):
    def test_only_refunds(self):
        df = pd.DataFrame({"month": ["2026-01"] * 2, "entry_type": ["expense", "refund"], "amount": [10, 4]})
        self.assertEqual(refund_totals(df).refunds.tolist(), [4])

class TestExpenseFiltering(unittest.TestCase):
    def test_empty_selection(self):
        df = pd.DataFrame({"month": ["2026-01"], "category": ["food"]})
        self.assertTrue(filter_expenses(df, categories=[]).empty)
        self.assertEqual(len(filter_expenses(df)), 1)

class TestLargestExpenses(unittest.TestCase):
    def test_excludes_refunds(self):
        df = pd.DataFrame({"entry_type": ["refund", "expense"], "amount": [20, 5]})
        self.assertEqual(largest_expenses(df).amount.tolist(), [5])

class TestSpendingShares(unittest.TestCase):
    def test_zero_total(self):
        df = pd.DataFrame({"category": ["food"], "signed_amount": [0]})
        self.assertEqual(spending_shares(df).share_pct.tolist(), [0])

class TestRollingDailySpend(unittest.TestCase):
    def test_fills_missing_days(self):
        df = pd.DataFrame({"date": ["2026-01-01", "2026-01-03"], "signed_amount": [5, 7]})
        self.assertEqual(rolling_daily_spend(df, 2).rolling_spend.tolist(), [5, 5, 7])

class TestMonthlyChanges(unittest.TestCase):
    def test_sorted_difference(self):
        df = pd.DataFrame({"month": ["2026-02", "2026-01"], "net_expense": [8, 5]})
        self.assertEqual(monthly_changes(df).change.iloc[-1], 3)

class TestBudgetUtilisation(unittest.TestCase):
    def test_percentage(self):
        df = pd.DataFrame({"net_expense": [25]})
        self.assertEqual(budget_utilisation(df, 100).utilisation_pct.iloc[0], 25)
        with self.assertRaises(ValueError):
            budget_utilisation(df, 0)

