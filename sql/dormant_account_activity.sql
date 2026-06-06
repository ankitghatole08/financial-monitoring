WITH recent_activity AS
(
    SELECT
        sender_id,
        MAX(timestamp::timestamp) AS last_txn
    FROM transactions
    GROUP BY sender_id
)
SELECT
    t.sender_id,
    t.transaction_id,
    t.amount,
    t.timestamp
FROM transactions t
JOIN recent_activity r
ON t.sender_id = r.sender_id
WHERE
    t.amount > 50000
AND
    r.last_txn <
    NOW() - INTERVAL '180 days';