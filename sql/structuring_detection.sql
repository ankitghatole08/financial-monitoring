SELECT
    sender_id,
    COUNT(*) AS suspicious_txns,
    SUM(amount) AS total_amount
FROM transactions
WHERE amount BETWEEN 9000 AND 9999.99
GROUP BY sender_id
HAVING COUNT(*) >= 5
ORDER BY total_amount DESC;