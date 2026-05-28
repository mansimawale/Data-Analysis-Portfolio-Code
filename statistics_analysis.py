import pandas as pd

def basic_statistics(df):

    print("\nMEAN")
    print(df.mean(numeric_only=True))

    print("\nMEDIAN")
    print(df.median(numeric_only=True))

    print("\nCORRELATION")
    print(df.corr(numeric_only=True))

def sales_trend(df):

    trend = df.groupby("Date")["Sales"].sum()

    return trend

def top_products(df):

    products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

    return products
