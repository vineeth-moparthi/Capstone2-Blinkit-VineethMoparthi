"""Part A1: Clean orders_raw.csv, merge dark_stores.csv, and print reconciliation."""

import pandas as pd


def clean_orders(raw_path="orders_raw.csv", stores_path="dark_stores.csv", out_path="orders_clean.csv"):
    """Apply A1 cleaning steps, save orders_clean.csv, and print the reconciliation table."""
    raw = pd.read_csv(raw_path)
    stores = pd.read_csv(stores_path)

    raw_rows = len(raw)

    # Step 1: Remove exact duplicate rows
    df = raw.drop_duplicates().copy()
    duplicates_removed = raw_rows - len(df)

    # Step 2: Remove test records (customer_id == 'test_01')
    before_test = len(df)
    df = df[df["customer_id"] != "test_01"].copy()
    test_removed = before_test - len(df)

    # Step 3: Replace messy city spellings and bring in cluster via merge on store_id
    df = df.drop(columns=["city"]).merge(stores, on="store_id", how="left")

    # Keep columns in a clean, logical order
    cols = [
        "order_id", "customer_id", "store_id", "city", "cluster",
        "order_ts", "category", "items", "order_value_inr",
        "distance_km", "delivery_minutes", "status",
    ]
    df = df[cols]

    # Save cleaned dataset
    df.to_csv(out_path, index=False)

    # Compute reconciliation counts
    clean_rows = len(df)
    cancelled_rows = int((df["status"] == "cancelled").sum())
    delivered_rows = int((df["status"] == "delivered").sum())

    reconciliation = pd.DataFrame([
        {"Step / Metric": "Raw rows", "Count": raw_rows},
        {"Step / Metric": "Exact duplicates removed", "Count": duplicates_removed},
        {"Step / Metric": "Test records removed (customer_id = test_01)", "Count": test_removed},
        {"Step / Metric": "Clean rows", "Count": clean_rows},
        {"Step / Metric": "Cancelled orders", "Count": cancelled_rows},
        {"Step / Metric": "Delivered orders", "Count": delivered_rows},
    ])

    print("=== A1: Data Cleaning Reconciliation ===")
    print(reconciliation.to_string(index=False))
    print(f"\nSaved {out_path} ({clean_rows} rows, {df['city'].nunique()} cities, {df['cluster'].nunique()} clusters)")
    return df


if __name__ == "__main__":
    clean_orders()
