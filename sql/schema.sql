
CREATE TABLE transactions (

    transaction_id BIGINT
        GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    invoice VARCHAR(20) NOT NULL,

    stock_code VARCHAR(50) NOT NULL,

    description TEXT,

    quantity INTEGER NOT NULL,

    invoice_date TIMESTAMP NOT NULL,

    price NUMERIC(12,4) NOT NULL,

    customer_id BIGINT NOT NULL,

    country VARCHAR(100),

    revenue NUMERIC(14,4) NOT NULL

);

SELECT *
FROM transactions
LIMIT 5;

SELECT COUNT(*) AS total_records
FROM transactions;

SELECT *
FROM transactions
LIMIT 10;

-- Customer lookup
CREATE INDEX idx_transactions_customer
ON transactions(customer_id);

-- Invoice lookup
CREATE INDEX idx_transactions_invoice
ON transactions(invoice);

-- Date lookup
CREATE INDEX idx_transactions_date
ON transactions(invoice_date);

-- Product lookup
CREATE INDEX idx_transactions_stock
ON transactions(stock_code);
