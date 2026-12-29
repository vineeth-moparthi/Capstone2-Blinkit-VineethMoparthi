"""Combined SLA diagnostic analysis covering Parts A2, A3, and B1–B5."""

import os
import sqlite3
import numpy as np
import pandas as pd


def load_data(clean_path="orders_clean.csv", db_path="qc.db"):
    """Load orders_clean.csv into SQLite and prepare the delivered-orders DataFrame."""
    df = pd.read_csv(clean_path)

    con = sqlite3.connect(db_path)
    df.to_sql("orders_clean", con, if_exists="replace", index=False)

    delivered = df[df["status"] == "delivered"].copy()
    delivered["on_time"] = delivered["delivery_minutes"] <= 10.0
    delivered["is_late"] = delivered["delivery_minutes"] > 10.0
    delivered["hour"] = pd.to_datetime(delivered["order_ts"]).dt.hour
    delivered["day_part"] = pd.cut(
        delivered["hour"],
        bins=[6, 10, 14, 18, 21, 23],
        labels=[
            "Morning (07-10)",
            "Midday (11-14)",
            "Afternoon (15-18)",
            "Evening (19-21)",
            "Night (22-23)",
        ],
    ).astype(str)
    delivered["is_evening"] = np.where(
        delivered["hour"].between(19, 21), "Evening (19-21)", "Other Hours"
    )
    print("delivered")
    print(delivered)
    return df, delivered, con


def run_sql_file(con, path):
    """Execute a SQL file against SQLite and return the result DataFrame."""
    with open(path, "r", encoding="utf-8") as f:
        return pd.read_sql_query(f.read(), con)


def run_a2(delivered):
    """Part A2: Compare <= 10.0 vs < 10.0 SLA boundary on delivered orders."""
    n = len(delivered)
    le_10 = int((delivered["delivery_minutes"] <= 10.0).sum())
    lt_10 = int((delivered["delivery_minutes"] < 10.0).sum())
    eq_10 = int((delivered["delivery_minutes"] == 10.0).sum())

    print("=== A2: SLA Compliance Boundary Check ===")
    print(f"Delivered orders:      {n:,}")
    print(f"On-time (<= 10.0 min): {le_10:,} ({le_10 / n * 100:.2f}%)")
    print(f"On-time (<  10.0 min): {lt_10:,} ({lt_10 / n * 100:.2f}%)")
    print(f"Exactly 10.0 minutes:  {eq_10:,} ({eq_10 / n * 100:.2f} pp difference)")


def run_a3(con, delivered):
    """Part A3: Baseline compliance in SQL and verification in pandas."""
    print("\n=== A3: SQL Overall Compliance ===")
    print(run_sql_file(con, "sql/a3_overall_compliance.sql").to_string(index=False))

    print("\n=== A3: SQL Compliance by City ===")
    print(run_sql_file(con, "sql/a3_compliance_by_city.sql").to_string(index=False))

    print("\n=== A3: SQL Compliance by Week ===")
    print(run_sql_file(con, "sql/a3_compliance_by_week.sql").to_string(index=False))

    pd_overall = pd.DataFrame([{
        "delivered_orders": len(delivered),
        "on_time_orders": int(delivered["on_time"].sum()),
        "compliance_pct": round(delivered["on_time"].mean() * 100, 2),
    }])
    pd_city = (
        delivered.groupby("city", as_index=False)
        .agg(
            delivered_orders=("order_id", "count"),
            on_time_orders=("on_time", "sum"),
            compliance_pct=("on_time", lambda s: round(s.mean() * 100, 2)),
        )
        .sort_values("compliance_pct")
    )

    print("\n=== A3: Pandas Overall Compliance ===")
    print(pd_overall.to_string(index=False))

    print("\n=== A3: Pandas Compliance by City ===")
    print(pd_city.to_string(index=False))


def run_b1_b2(con):
    """Parts B1 & B2: Day-part and dark-store cluster segmentation via SQL."""
    print("\n=== B1: SQL Compliance by Day-Part ===")
    print(run_sql_file(con, "sql/b1_dayparts.sql").to_string(index=False))

    print("\n=== B2: SQL Cluster Ranking by City ===")
    print(run_sql_file(con, "sql/b2_clusters.sql").to_string(index=False))


def run_b3(delivered):
    """Part B3: Category compliance and confounding splits for the two weakest categories."""
    cat = (
        delivered.groupby("category", as_index=False)
        .agg(
            delivered_orders=("order_id", "count"),
            late_orders=("is_late", "sum"),
            compliance_pct=("on_time", lambda s: round(s.mean() * 100, 2)),
        )
        .sort_values("compliance_pct")
    )
    print("\n=== B3: Compliance by Product Category ===")
    print(cat.to_string(index=False))

    weak_two = cat["category"].head(2).tolist()
    sub = delivered[delivered["category"].isin(weak_two)]

    print("\n=== B3: Weakest Two Categories Split by City (Compliance %) ===")
    print(
        sub.pivot_table(
            index="category",
            columns="city",
            values="on_time",
            aggfunc=lambda s: round(s.mean() * 100, 2),
        )
    )

    print("\n=== B3: Weakest Two Categories Split by Evening vs Other Hours (Compliance %) ===")
    print(
        sub.pivot_table(
            index="category",
            columns="is_evening",
            values="on_time",
            aggfunc=lambda s: round(s.mean() * 100, 2),
        )
    )


def run_b4(delivered):
    """Part B4: Rank top 3 bottleneck patterns by excess late orders across three families."""
    overall_late_rate = delivered["is_late"].mean()

    def top_segment(group_cols, family):
        g = delivered.groupby(group_cols, as_index=False).agg(
            orders=("order_id", "count"),
            late_orders=("is_late", "sum"),
            compliance_pct=("on_time", lambda s: round(s.mean() * 100, 2)),
        )
        g["excess_late_orders"] = (g["late_orders"] - g["orders"] * overall_late_rate).round(1)
        top = g.sort_values("excess_late_orders", ascending=False).iloc[0]
        label = " | ".join(str(top[c]) for c in group_cols)
        return {
            "family": family,
            "segment": label,
            "orders": int(top["orders"]),
            "late_orders": int(top["late_orders"]),
            "compliance_pct": top["compliance_pct"],
            "excess_late_orders": top["excess_late_orders"],
        }

    top3 = pd.DataFrame([
        top_segment(["day_part"], "Day-part"),
        top_segment(["cluster"], "Cluster"),
        top_segment(["city", "category"], "City x Category"),
    ]).sort_values("excess_late_orders", ascending=False)
    top3.insert(0, "rank", range(1, len(top3) + 1))

    print("\n=== B4: Top 3 Bottleneck Patterns (Excess Late Orders) ===")
    print(top3.to_string(index=False))


def _ci_row(label, seg_series, comp_series):
    """Compute mean gap, standard error, and 95% confidence interval."""
    gap = seg_series.mean() - comp_series.mean()
    se = np.sqrt(seg_series.var(ddof=1) / len(seg_series) + comp_series.var(ddof=1) / len(comp_series))
    ci_low = gap - 1.96 * se
    ci_high = gap + 1.96 * se
    return {
        "comparison": label,
        "mean_seg": round(seg_series.mean(), 2),
        "mean_comp": round(comp_series.mean(), 2),
        "gap_min": round(gap, 2),
        "se": round(se, 3),
        "ci_95": f"[{ci_low:.2f}, {ci_high:.2f}]",
        "includes_zero": "Yes" if ci_low <= 0 <= ci_high else "No",
    }


def run_b5(delivered):
    """Part B5: 95% confidence interval evidence checks for B4 patterns and Ice Cream & Frozen."""
    rows = [
        _ci_row(
            "Evening (19-21) vs Other Day-parts",
            delivered.loc[delivered["day_part"] == "Evening (19-21)", "delivery_minutes"],
            delivered.loc[delivered["day_part"] != "Evening (19-21)", "delivery_minutes"],
        ),
        _ci_row(
            "Whitefield vs Other Clusters",
            delivered.loc[delivered["cluster"] == "Whitefield", "delivery_minutes"],
            delivered.loc[delivered["cluster"] != "Whitefield", "delivery_minutes"],
        ),
        _ci_row(
            "Mumbai F&V vs Other Mumbai Categories",
            delivered.loc[
                (delivered["city"] == "Mumbai") & (delivered["category"] == "Fruits & Vegetables"),
                "delivery_minutes",
            ],
            delivered.loc[
                (delivered["city"] == "Mumbai") & (delivered["category"] != "Fruits & Vegetables"),
                "delivery_minutes",
            ],
        ),
        _ci_row(
            "Ice Cream & Frozen vs Grocery (All Hours)",
            delivered.loc[delivered["category"] == "Ice Cream & Frozen", "delivery_minutes"],
            delivered.loc[delivered["category"] == "Grocery & Staples", "delivery_minutes"],
        ),
        _ci_row(
            "Ice Cream & Frozen vs Grocery (Outside Evening)",
            delivered.loc[
                (delivered["category"] == "Ice Cream & Frozen") & (delivered["is_evening"] != "Evening (19-21)"),
                "delivery_minutes",
            ],
            delivered.loc[
                (delivered["category"] == "Grocery & Staples") & (delivered["is_evening"] != "Evening (19-21)"),
                "delivery_minutes",
            ],
        ),
    ]

    print("\n=== B5: 95% Confidence Interval Evidence Checks ===")
    print(pd.DataFrame(rows).to_string(index=False))


def run_e3(con):
    if os.path.exists("sql/e3_x3_trend.sql"):
          print("\n=== E3 (X3): Weekly Evening Share & Compliance ===")
          print(run_sql_file(con, "sql/e3_x3_trend.sql").to_string(index=False))


def main():
    """Run all Part A (A2, A3) and Part B (B1–B5) diagnostics."""
    _, delivered, con = load_data()
    try:
        run_a2(delivered)
        run_a3(con, delivered)
        if os.path.exists("sql/b1_dayparts.sql") and os.path.exists("sql/b2_clusters.sql"):
            run_b1_b2(con)
        else:
            print("\n[Note] Save sql/b1_dayparts.sql and sql/b2_clusters.sql to run B1 and B2.")
        run_b3(delivered)
        run_b4(delivered)
        run_b5(delivered)

    finally:
        con.close()


if __name__ == "__main__":
    main()
