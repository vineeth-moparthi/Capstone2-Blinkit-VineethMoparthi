"""Part D3: Reusable SLA cleaning, reconciliation, and summary pipeline."""

import pandas as pd

RAW_FILE = "orders_raw.csv"
STORES_FILE = "dark_stores.csv"


def clean(raw, stores):
    """Remove exact duplicates, drop test records, and standardize city/cluster via dark_stores."""
    df = raw.drop_duplicates().copy()
    df = df[df["customer_id"] != "test_01"].copy()
    df = df.drop(columns=["city"]).merge(stores, on="store_id", how="left")
    cols = [
        "order_id", "customer_id", "store_id", "city", "cluster",
        "order_ts", "category", "items", "order_value_inr",
        "distance_km", "delivery_minutes", "status",
    ]
    return df[cols]


def check(raw, clean_df):
    """Print the A1 reconciliation table comparing raw and cleaned order counts."""
    raw_rows = len(raw)
    duplicates_removed = int(raw.duplicated().sum())
    deduped = raw.drop_duplicates()
    test_removed = int((deduped["customer_id"] == "test_01").sum())
    clean_rows = len(clean_df)
    cancelled_rows = int((clean_df["status"] == "cancelled").sum())
    delivered_rows = int((clean_df["status"] == "delivered").sum())

    recon = pd.DataFrame([
        {"Metric": "Raw rows", "Count": raw_rows},
        {"Metric": "Exact duplicates removed", "Count": duplicates_removed},
        {"Metric": "Test records removed (customer_id = test_01)", "Count": test_removed},
        {"Metric": "Clean rows", "Count": clean_rows},
        {"Metric": "Cancelled orders", "Count": cancelled_rows},
        {"Metric": "Delivered orders", "Count": delivered_rows},
    ])
    print("=== Pipeline Check: Reconciliation (A1) ===")
    print(recon.to_string(index=False))


def summarize(clean_df):
    """Print overall compliance, compliance by city (A3), and the worst cluster."""
    delivered = clean_df[clean_df["status"] == "delivered"].copy()
    delivered["on_time"] = delivered["delivery_minutes"] <= 10.0

    overall_n = len(delivered)
    overall_on_time = int(delivered["on_time"].sum())
    overall_pct = round(delivered["on_time"].mean() * 100, 2)

    print("\n=== Pipeline Summary: Overall Compliance (A3) ===")
    print(
        pd.DataFrame([{
            "delivered_orders": overall_n,
            "on_time_orders": overall_on_time,
            "compliance_pct": overall_pct,
        }]).to_string(index=False)
    )

    by_city = (
        delivered.groupby("city", as_index=False)
        .agg(
            delivered_orders=("order_id", "count"),
            on_time_orders=("on_time", "sum"),
            compliance_pct=("on_time", lambda s: round(s.mean() * 100, 2)),
        )
        .sort_values("compliance_pct")
    )
    print("\n=== Pipeline Summary: Compliance by City (A3) ===")
    print(by_city.to_string(index=False))

    by_cluster = (
        delivered.groupby(["city", "cluster"], as_index=False)
        .agg(
            delivered_orders=("order_id", "count"),
            late_orders=("on_time", lambda s: int((~s).sum())),
            compliance_pct=("on_time", lambda s: round(s.mean() * 100, 2)),
        )
        .sort_values("compliance_pct")
    )
    worst = by_cluster.iloc[[0]]
    print("\n=== Pipeline Summary: Worst Cluster ===")
    print(worst.to_string(index=False))


if __name__ == "__main__":
    raw_df = pd.read_csv(RAW_FILE)
    stores_df = pd.read_csv(STORES_FILE)
    clean_df = clean(raw_df, stores_df)
    check(raw_df, clean_df)
    summarize(clean_df)
