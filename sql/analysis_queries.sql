-- Total transactions

SELECT
    COUNT(*) AS total_transaction_lines
FROM transactions;

-- Total unique customers

SELECT
    ROUND(SUM(revenue), 2) AS total_revenue
FROM transactions;

-- Total revenue

SELECT
    ROUND(SUM(revenue), 2) AS total_revenue
FROM transactions;

-- Top 10 customers by revenue

SELECT
    customer_id,
    ROUND(SUM(revenue), 2) AS total_revenue,
    COUNT(DISTINCT invoice) AS total_orders
FROM transactions
GROUP BY customer_id
ORDER BY total_revenue DESC
LIMIT 10;

-- Customer purchase frequency
SELECT
    customer_id,
    COUNT(DISTINCT invoice) AS purchase_frequency
FROM transactions
GROUP BY customer_id
ORDER BY purchase_frequency DESC
LIMIT 10;

-- Top 10 products by revenue

SELECT
    stock_code,
    MAX(description) AS product_name,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM transactions
GROUP BY stock_code
ORDER BY total_revenue DESC
LIMIT 10;

-- Country-wise revenue

SELECT
    country,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM transactions
GROUP BY country
ORDER BY total_revenue DESC;

--Monthly revenue trends

SELECT
    DATE_TRUNC('month', invoice_date) AS month,
    ROUND(SUM(revenue), 2) AS monthly_revenue
FROM transactions
GROUP BY DATE_TRUNC('month', invoice_date)
ORDER BY month;

-- Average order value

WITH invoice_totals AS (

    SELECT
        customer_id,
        invoice,
        SUM(revenue) AS invoice_revenue

    FROM transactions

    GROUP BY customer_id, invoice
)

SELECT
    ROUND(AVG(invoice_revenue), 2)
        AS average_order_value
FROM invoice_totals;

-- Customer purchase summary
SELECT
    customer_id,

    MAX(invoice_date) AS last_purchase_date,

    COUNT(DISTINCT invoice) AS frequency,

    ROUND(SUM(revenue), 2) AS monetary_value,

    ROUND(AVG(price), 2) AS average_unit_price,

    SUM(quantity) AS total_quantity

FROM transactions

GROUP BY customer_id

ORDER BY monetary_value DESC;


/* Advanced SQL practice*/

-- A. CASE WHEN – Customer value classification

WITH customer_revenue AS (

    SELECT
        customer_id,
        SUM(revenue) AS total_revenue

    FROM transactions

    GROUP BY customer_id
)

SELECT
    customer_id,
    ROUND(total_revenue, 2) AS total_revenue,

    CASE
        WHEN total_revenue >= 10000
            THEN 'High Value'

        WHEN total_revenue >= 2000
            THEN 'Medium Value'

        ELSE 'Low Value'
    END AS customer_category

FROM customer_revenue

ORDER BY total_revenue DESC;

-- B. Window functions – Customer revenue ranking
WITH customer_revenue AS (

    SELECT
        customer_id,
        SUM(revenue) AS total_revenue

    FROM transactions

    GROUP BY customer_id
)

SELECT
    customer_id,

    ROUND(total_revenue, 2) AS total_revenue,

    RANK() OVER (
        ORDER BY total_revenue DESC
    ) AS revenue_rank

FROM customer_revenue;

-- C. CTE – Top 5% revenue customers

WITH customer_revenue AS (

    SELECT
        customer_id,
        SUM(revenue) AS total_revenue

    FROM transactions

    GROUP BY customer_id
),

ranked_customers AS (

    SELECT
        customer_id,
        total_revenue,

        NTILE(20) OVER (
            ORDER BY total_revenue DESC
        ) AS revenue_group

    FROM customer_revenue
)

SELECT
    customer_id,
    ROUND(total_revenue, 2) AS total_revenue

FROM ranked_customers

WHERE revenue_group = 1

ORDER BY total_revenue DESC;

/*Final Stage 3 validation*/
/*

--Check total rows:
SELECT COUNT(*) FROM transactions;

--Check unique customers:
SELECT COUNT(DISTINCT customer_id)
FROM transactions;


--Check duplicate transaction lines:
SELECT
    invoice,
    stock_code,
    quantity,
    price,
    invoice_date,
    COUNT(*) AS duplicate_count
FROM transactions
GROUP BY
    invoice,
    stock_code,
    quantity,
    price,
    invoice_date
HAVING COUNT(*) > 1;

--Check invalid records:
SELECT COUNT(*)
FROM transactions
WHERE
    quantity <= 0
    OR price <= 0
    OR revenue <= 0
    OR customer_id IS NULL;

*/