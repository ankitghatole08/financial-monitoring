SELECT
    sender_id,
    DATE_TRUNC('hour', timestamp::timestamp) AS transfer_hour,
    COUNT(*) AS transfer_count
FROM transactions
GROUP BY
    sender_id,
    DATE_TRUNC('hour', timestamp::timestamp)
HAVING COUNT(*) > 50
ORDER BY transfer_count DESC;