-- Question: What is the 10-minute SLA compliance by cluster across delivered orders?
WITH cluster_stats AS (
    SELECT
        city,
        cluster,
        COUNT(*) AS delivered_orders,
        SUM(CASE WHEN delivery_minutes > 10.0 THEN 1 ELSE 0 END) AS late_orders,
        ROUND(100.0 * SUM(CASE WHEN delivery_minutes <= 10.0 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance_pct,
        1.0 * SUM(CASE WHEN delivery_minutes > 10.0 THEN 1 ELSE 0 END) / COUNT(*) AS late_rate
    FROM orders_clean
    WHERE status = 'delivered'
    GROUP BY city, cluster
)
SELECT
    city,
    cluster,
    delivered_orders,
    late_orders,
    compliance_pct,
    DENSE_RANK() OVER (PARTITION BY city ORDER BY late_rate DESC) AS worst_rank
FROM cluster_stats
ORDER BY city, worst_rank;
