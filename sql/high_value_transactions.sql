SELECT
    transaction_id,
    sender_id,
    receiver_id,
    amount,
    timestamp
FROM transactions
WHERE amount >= 10000
ORDER BY amount DESC;