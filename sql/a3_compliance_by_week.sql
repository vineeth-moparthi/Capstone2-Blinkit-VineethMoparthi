-- Question: What is the 10-minute SLA compliance by week (weeks 1 to 4) across delivered orders?
SELECT
    CAST(STRFTIME('%W', order_ts) AS INTEGER) - 43 AS week_no,
    COUNT(*) AS delivered_orders,
    SUM(CASE WHEN delivery_minutes <= 10.0 THEN 1 ELSE 0 END) AS on_time_orders,
    ROUND(100.0 * SUM(CASE WHEN delivery_minutes <= 10.0 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance_pct
FROM orders_clean
WHERE status = 'delivered'
GROUP BY week_no
ORDER BY week_no;
