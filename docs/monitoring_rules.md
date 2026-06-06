# Monitoring Rules

## Rule 1 - High Value Transaction

Threshold:
10000 EUR

Purpose:
Identify large monetary movements.

---

## Rule 2 - Structuring

Threshold:
5+ transactions between 9000 and 9999.99 EUR.

Purpose:
Detect reporting threshold avoidance.

---

## Rule 3 - High Velocity Transfers

Threshold:
50+ transfers per hour.

Purpose:
Detect abnormal transaction bursts.

---

## Rule 4 - Dormant Account Activity

Threshold:
180 inactive days followed by large transfer.

Purpose:
Detect account takeover or money laundering patterns.

# Rule Engine

Rules are stored externally in YAML.

Advantages:

- Easy maintenance
- Auditable changes
- No code modification required
- Supports future rule expansion

Current Rules:

1. High Value Transaction
2. Structuring
3. High Velocity Transfer
4. Very High Value Transaction