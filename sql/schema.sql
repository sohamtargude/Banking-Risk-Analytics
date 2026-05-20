-- =====================================
-- TOTAL TRANSACTIONS
-- =====================================

SELECT
    COUNT(*) AS total_transactions
FROM fact_transactions;


-- =====================================
-- TOTAL FRAUD CASES
-- =====================================

SELECT
    COUNT(*) AS total_fraud_cases
FROM fact_transactions
WHERE "isFraud" = 1;


-- =====================================
-- FRAUD RATE %
-- =====================================

SELECT
ROUND(
    (SUM("isFraud")::numeric / COUNT(*)) * 100,
    2
) AS fraud_rate_percentage
FROM fact_transactions;


-- =====================================
-- TOTAL TRANSACTION VOLUME
-- =====================================

SELECT
ROUND(SUM(amount)::numeric, 2)
AS total_transaction_volume
FROM fact_transactions;


-- =====================================
-- AVERAGE TRANSACTION AMOUNT
-- =====================================

SELECT
ROUND(AVG(amount)::numeric, 2)
AS average_transaction_amount
FROM fact_transactions;


-- =====================================
-- TOP TRANSACTION TYPES
-- =====================================

SELECT
    type,
    COUNT(*) AS transaction_count
FROM fact_transactions
GROUP BY type
ORDER BY transaction_count DESC;


-- =====================================
-- FRAUD BY TRANSACTION TYPE
-- =====================================

SELECT
    type,
    COUNT(*) AS fraud_cases
FROM fact_transactions
WHERE "isFraud" = 1
GROUP BY type
ORDER BY fraud_cases DESC;


-- =====================================
-- TOP FRAUD ACCOUNTS
-- =====================================

SELECT
    "nameOrig",
    COUNT(*) AS fraud_count
FROM fact_transactions
WHERE "isFraud" = 1
GROUP BY "nameOrig"
ORDER BY fraud_count DESC
LIMIT 10;


-- =====================================
-- LARGEST FRAUD TRANSACTIONS
-- =====================================

SELECT
    "nameOrig",
    amount,
    type
FROM fact_transactions
WHERE "isFraud" = 1
ORDER BY amount DESC
LIMIT 10;