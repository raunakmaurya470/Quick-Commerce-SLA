-- A3: Overall, by-city, and weekly SLA compliance
SELECT COUNT(*) AS delivered,
       ROUND(100.0 * AVG(CASE WHEN delivery_minutes <= 10 THEN 1.0 ELSE 0.0 END), 2) AS compliance_pct
FROM orders_clean WHERE status = 'delivered';

SELECT city, COUNT(*) AS delivered,
       ROUND(100.0 * AVG(CASE WHEN delivery_minutes <= 10 THEN 1.0 ELSE 0.0 END), 2) AS compliance_pct
FROM orders_clean WHERE status = 'delivered'
GROUP BY city;

SELECT CAST(STRFTIME('%W', order_ts) AS INTEGER) - 43 AS week,
       COUNT(*) AS delivered,
       ROUND(100.0 * AVG(CASE WHEN delivery_minutes <= 10 THEN 1.0 ELSE 0.0 END), 2) AS compliance_pct
FROM orders_clean WHERE status = 'delivered'
GROUP BY week ORDER BY week;
```[cite: 10]
