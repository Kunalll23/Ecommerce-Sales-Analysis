
# Import required libraries
import pandas as pd
import sqlite3
from pathlib import Path

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
DB_PATH = BASE_DIR / "Database" / "ecommerce.db"

# Connect Python with SQLite database
conn = sqlite3.connect(DB_PATH)

print("Database connected successfully!")

# Retrieve all orders using SQL
query = """
SELECT *
FROM orders;
"""

# Store SQL results in a Pandas DataFrame
orders_df = pd.read_sql_query(query, conn)

# Display basic information
print("\nFirst 5 records:")
print(orders_df.head())

print("\nDataset shape:")
print(orders_df.shape)

print("\nColumn information:")
print(orders_df.info())

# Close database connection
conn.close()

print("\nDatabase connection closed!")
