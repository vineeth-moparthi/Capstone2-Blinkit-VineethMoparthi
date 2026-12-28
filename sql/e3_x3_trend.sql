-- Question: Does the week 1 to week 4 SLA compliance drop come from a rising Evening order share, falling Evening compliance, or both?
WITH tagged AS (
    SELECT
        CAST(STRFTIME('%W', order_ts) AS INTEGER) - 43 AS week_no,
        CASE WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) BETWEEN 19 AND 21 THEN 1 ELSE 0 END AS is_evening,
        CASE WHEN delivery_minutes <= 10.0 THEN 1 ELSE 0 END AS on_time
    FROM orders_clean
    WHERE status = 'delivered'
)
SELECT
    week_no,
    COUNT(*) AS delivered_orders,
    SUM(is_evening) AS evening_orders,
    ROUND(100.0 * SUM(is_evening) / COUNT(*), 2) AS evening_share_pct,
    ROUND(100.0 * SUM(CASE WHEN is_evening = 1 THEN on_time ELSE 0 END) / SUM(is_evening), 2) AS evening_compliance_pct,
    ROUND(100.0 * SUM(CASE WHEN is_evening = 0 THEN on_time ELSE 0 END) / SUM(CASE WHEN is_evening = 0 THEN 1 ELSE 0 END), 2) AS non_evening_compliance_pct,
    ROUND(100.0 * SUM(on_time) / COUNT(*), 2) AS overall_compliance_pct
FROM tagged
GROUP BY week_no
ORDER BY week_no;
