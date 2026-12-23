
import pandas as pd
import sqlite3
from pathlib import Path 

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
DB_PATH = BASE_DIR / "database" / "ecommerce.db"

# Dataset locations
DATA_DIR = BASE_DIR / "data" / "raw"

# Create database connection
conn = sqlite3.connect(DB_PATH)

# Read CSV files
orders = pd.read_csv(DATA_DIR / "orders.csv")
people = pd.read_csv(DATA_DIR / "people.csv")
returns = pd.read_csv(DATA_DIR / "returns.csv")

# Import data into SQLite tables
orders.to_sql("orders", conn, if_exists="replace", index=False)
people.to_sql("people", conn, if_exists="replace", index=False)
returns.to_sql("returns", conn, if_exists="replace", index=False)

print("Database created successfully!")

print("Orders records:", len(orders))
print("People records:", len(people))
print("Returns records:", len(returns))

conn.close()
