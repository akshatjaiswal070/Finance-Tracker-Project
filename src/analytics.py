import pandas as pd


def category_totals(df):
    return df.groupby("category", as_index=False).signed_amount.sum().rename(columns={"signed_amount": "net_expense"}).round(2)


def daily_totals(df):
    return df.groupby("date", as_index=False).signed_amount.sum().rename(columns={"signed_amount": "net_expense"}).round(2)

