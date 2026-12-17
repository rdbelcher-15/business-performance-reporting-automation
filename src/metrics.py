import pandas as pd


def load_sales(path="data/sales.csv"):
    df = pd.read_csv(path, parse_dates=["date"])
    df["revenue"] = df["units"] * df["unit_price"]
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df


def calculate_metrics(df):
    return {
        "total_revenue": float(df["revenue"].sum()),
        "total_units": int(df["units"].sum()),
        "transaction_count": int(len(df)),
        "avg_transaction_value": float(df["revenue"].mean()),
        "revenue_by_month": df.groupby("month")["revenue"].sum().to_dict(),
        "revenue_by_region": df.groupby("region")["revenue"].sum().to_dict(),
        "revenue_by_category": df.groupby("category")["revenue"].sum().to_dict(),
        "top_products": (
            df.groupby("product")["revenue"].sum()
            .sort_values(ascending=False)
            .head(3)
            .to_dict()
        ),
    }