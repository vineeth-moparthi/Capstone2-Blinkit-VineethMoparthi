## D1. First-Read Prompt

**Task:** Perform a first-read diagnostic of `orders_raw.csv` to assess data quality and baseline 10-minute delivery SLA performance.

**Context:** Columns and types are `order_id` (string), `customer_id` (string), `store_id` (string), `city` (string), `order_ts` (timestamp), `category` (string), `items` (int), `order_value_inr` (int, INR), `distance_km` (float), `delivery_minutes` (float, blank when cancelled), and `status` (string: `'delivered'` or `'cancelled'`). An order is on time when `status == 'delivered'` and `delivery_minutes <= 10.0`.

**Constraints:** Use only the listed columns. Compute every figure with executable Python/pandas code. List assumptions explicitly instead of guessing. State clearly whenever a requested number cannot be computed from this file.

**Format:** Output five sections: (1) row count, column count, and `order_ts` date range; (2) per-column profile (type, nulls, distinct values, min/max); (3) data quality issues (duplicates, test rows, spelling variants); (4) three headline numbers (delivered count, mean `delivery_minutes`, SLA compliance %) with the exact code used; (5) questions for the data owner.
