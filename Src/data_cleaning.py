

# 1. Import required libraries

import pandas as pd
import sqlite3
from pathlib import Path


# 2. Connect to SQLite database

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "ecommerce.db"

conn = sqlite3.connect(DB_PATH)

# Retrieve orders data from SQLite

query = """
SELECT *
FROM orders;
"""

orders_df = pd.read_sql_query(query, conn)

conn.close()

print("=" * 60)
print("E-COMMERCE DATA CLEANING AND INSPECTION")
print("=" * 60)


# 3. Display dataset information

print("\n1. DATASET INFORMATION")

print("Dataset Shape:", orders_df.shape)

print("\nFirst 5 Records:")
print(orders_df.head())

print("\nLast 5 Records:")
print(orders_df.tail())

print("\nComplete Dataset Information:")
orders_df.info()


# 4. Check missing values

print("\n2. MISSING VALUES")

print(orders_df.isnull().sum())

total_missing = orders_df.isnull().sum().sum()

print("\nTotal Missing Values:", total_missing)


# 5. Check duplicate records

print("\n3. DUPLICATE RECORDS")

duplicate_count = orders_df.duplicated().sum()

print("Total Duplicate Rows:", duplicate_count)


# 6. Check column data types

print("\n4. COLUMN DATA TYPES")

print(orders_df.dtypes)


# 7. Statistical summary

print("\n5. STATISTICAL SUMMARY")

print(orders_df.describe())


# 8. Check unique values

print("\n6. UNIQUE VALUES")

print("\nCategories:")
print(orders_df["Category"].unique())

print("\nRegions:")
print(orders_df["Region"].unique())

print("\nCustomer Segments:")
print(orders_df["Segment"].unique())

print("\nShipping Modes:")
print(orders_df["Ship Mode"].unique())


# 9. Convert date columns into datetime format

print("\n7. DATE VALIDATION")

orders_df["Order Date"] = pd.to_datetime(
    orders_df["Order Date"],
    errors="coerce"
)

orders_df["Ship Date"] = pd.to_datetime(
    orders_df["Ship Date"],
    errors="coerce"
)

print("\nDate Column Data Types:")
print(orders_df[["Order Date", "Ship Date"]].dtypes)

print("\nInvalid Order Dates:")
print(orders_df["Order Date"].isnull().sum())

print("\nInvalid Ship Dates:")
print(orders_df["Ship Date"].isnull().sum())


# 10. Final inspection

print("\n8. FINAL DATASET INSPECTION")

print("Dataset Shape:", orders_df.shape)

print("\nFinal Missing Values:")
print(orders_df.isnull().sum())

print("\nFinal Data Types:")
print(orders_df.dtypes)


# 11. Completion message

print("\n" + "=" * 60)
print("DATA INSPECTION COMPLETED SUCCESSFULLY!")
print("=" * 60)
