import pandas as pd

from sqlalchemy import (
    BigInteger,
    Integer,
    Numeric,
    Text,
    String,
    DateTime
)

from database import engine


# Load cleaned CSV
df = pd.read_csv(
    "../data/processed/cleaned_transactions.csv"
)


# Rename columns to match PostgreSQL table
df = df.rename(columns={
    "Invoice": "invoice",
    "StockCode": "stock_code",
    "Description": "description",
    "Quantity": "quantity",
    "InvoiceDate": "invoice_date",
    "Price": "price",
    "Customer ID": "customer_id",
    "Country": "country",
    "Revenue": "revenue"
})


# Convert data types
df["invoice_date"] = pd.to_datetime(
    df["invoice_date"]
)

df["customer_id"] = df["customer_id"].astype("int64")

df["quantity"] = df["quantity"].astype("int64")


# Load records into PostgreSQL
df.to_sql(
    name="transactions",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=10000,
    dtype={
        "invoice": String(20),
        "stock_code": String(50),
        "description": Text(),
        "quantity": Integer(),
        "invoice_date": DateTime(),
        "price": Numeric(12, 4),
        "customer_id": BigInteger(),
        "country": String(100),
        "revenue": Numeric(14, 4)
    }
)


print("Data imported successfully!")
print("Total records:", len(df))
