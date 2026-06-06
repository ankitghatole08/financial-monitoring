SELECT
    sender_id,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_volume,
    AVG(amount) AS avg_amount
FROM transactions
GROUP BY sender_id
ORDER BY total_volume DESC
LIMIT 20;