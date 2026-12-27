import pandas as pd


def category_totals(df):
    return df.groupby("category", as_index=False).signed_amount.sum().rename(columns={"signed_amount": "net_expense"}).round(2)


def daily_totals(df):
    return df.groupby("date", as_index=False).signed_amount.sum().rename(columns={"signed_amount": "net_expense"}).round(2)


def budget_status(summary, budget):
    if budget < 0:
        raise ValueError("Budget must be non-negative")
    result = summary.copy()
    result["budget"] = budget
    result["remaining"] = (budget - result["net_expense"]).round(2)
    result["status"] = result.remaining.lt(0).map({True: "BREACH", False: "OK"})
    return result


def refund_totals(df):
    return df.loc[df.entry_type.eq("refund")].groupby("month", as_index=False).amount.sum().rename(columns={"amount": "refunds"}).round(2)


def filter_expenses(df, months=None, categories=None):
    result = df
    if months is not None:
        result = result.loc[result.month.isin(months)]
    if categories is not None:
        result = result.loc[result.category.isin(categories)]
    return result.copy()


def largest_expenses(df, limit=5):
    if limit < 0:
        raise ValueError("Limit must be non-negative")
    return df.loc[df.entry_type.eq("expense")].nlargest(limit, "amount")


def spending_shares(df):
    result = category_totals(df)
    positive = result.net_expense.clip(lower=0)
    total = positive.sum()
    result["share_pct"] = (positive / total * 100).round(2) if total else 0.0
    return result


def rolling_daily_spend(df, days=7):
    if days < 1:
        raise ValueError("Days must be positive")
    result = daily_totals(df)
    if result.empty:
        return result.assign(rolling_spend=pd.Series(dtype=float))
    series = result.set_index(pd.to_datetime(result.date)).net_expense
    series = series.resample("D").sum().rolling(days, min_periods=1).sum()
    return series.rename("rolling_spend").rename_axis("date").reset_index()


def monthly_changes(df):
    result = df.sort_values("month").copy()
    result["change"] = result.net_expense.diff().round(2)
    return result


def budget_utilisation(summary, budget):
    if budget <= 0:
        raise ValueError("Budget must be positive")
    result = summary.copy()
    result["utilisation_pct"] = (result.net_expense / budget * 100).round(2)
    return result

