# Capstone2-Blinkit-VineethMoparthi

## A1. Data Cleaning & Reconciliation

### Reconciliation Output (`clean.py`)
```text
=== A1: Data Cleaning Reconciliation ===
                               Step / Metric  Count
                                    Raw rows  20702
                    Exact duplicates removed    240
Test records removed (customer_id = test_01)     30
                                  Clean rows  20432
                            Cancelled orders    660
                            Delivered orders  19772

Saved orders_clean.csv (20432 rows, 2 cities, 8 clusters)
```

### Checkpoint Summary Table

| Step | Count |
| :--- | --: |
| Raw rows | 20,702 |
| Duplicates removed | 240 |
| Test records removed | 30 |
| **Clean rows** | **20,432** |
| Cancelled | 660 |
| Delivered | 19,772 |

### What Would Go Wrong If Each Step Were Skipped

* **Remove exact duplicate rows (`240` rows):** Total order volume and GMV would be double-counted (`20,672` orders instead of `20,432`, inflating GMV by ₹90,790), while silently overweighting the duplicated orders in compliance rates and averages.
* **Remove test records (`30` rows):** Thirty synthetic `1.0`-minute orders from `test_01` at store `S01` (`city = "test"`) would lower store `S01`’s mean delivery time (`7.55` min instead of `7.70` min), create a phantom `"test"` city group, and slightly overstate overall SLA compliance.
* **Replace `city` and attach `cluster` via `dark_stores.csv` merge on `store_id`:** City-level rollups would split across six spelling variants (`Mumbai`, `mumbai`, `Mumbai `, `Bengaluru`, `Bangalore`, `bengaluru`) instead of two canonical cities, and cluster-level SLA diagnostics (such as isolating Whitefield) would be impossible.
