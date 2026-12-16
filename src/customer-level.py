import pandas as pd

from sqlalchemy import text
from database import engine

query = """
SELECT
    customer_id,
    MAX(invoice_date) AS last_purchase_date,
    COUNT(DISTINCT invoice) AS frequency,
    SUM(revenue) AS monetary_value,
    SUM(quantity) AS total_quantity
FROM transactions
GROUP BY customer_id;
"""

customer_summary = pd.read_sql(
    text(query),
    engine
)

customer_summary.to_csv(
    "../data/processed/customer_summary.csv",
    index=False
)

print("Customer summary exported!")
print(customer_summary.head())