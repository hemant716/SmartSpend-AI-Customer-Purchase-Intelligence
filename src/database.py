
import os
from sqlalchemy import create_engine, URL

# Database connection details
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER", "postgres"),
    password=os.environ["DB_PASSWORD"],
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME", "smartspend")
)

# Create database engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

print("Database engine created successfully!")
