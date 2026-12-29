"""Execute sql/e3_x3_trend.sql against orders_clean.csv using SQLite."""

import sqlite3
import pandas as pd


def main(clean_path="orders_clean.csv", db_path="qc.db", sql_path="sql/e3_x3_trend.sql"):
    df = pd.read_csv(clean_path)

    with sqlite3.connect(db_path) as con:
        df.to_sql("orders_clean", con, if_exists="replace", index=False)
        with open(sql_path, "r", encoding="utf-8") as f:
            result = pd.read_sql_query(f.read(), con)

    print("=== E3 (X3): Weekly Evening Share & SLA Compliance Trend (SQL) ===")
    print(result.to_string(index=False))


if __name__ == "__main__":
    main()
