
# =====================================================
# PROJECT: E-COMMERCE SALES & PROFITABILITY ANALYSIS
# FILE: data_preprocessing.py
# PURPOSE: Data Cleaning and Preprocessing
# =====================================================

# 1. Import libraries

import pandas as pd
import sqlite3
from pathlib import Path


# 2. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "ecommerce.db"

OUTPUT_DIR = BASE_DIR / "Data" / "Processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 3. Connect to SQLite database

conn = sqlite3.connect(DB_PATH)

query = """
SELECT *
FROM orders;
"""

orders_df = pd.read_sql_query(query, conn)

conn.close()

print("=" * 60)
print("DATA PREPROCESSING STARTED")
print("=" * 60)


# 4. Convert date columns into datetime format

orders_df["Order Date"] = pd.to_datetime(
    orders_df["Order Date"],
    errors="coerce"
)

orders_df["Ship Date"] = pd.to_datetime(
    orders_df["Ship Date"],
    errors="coerce"
)


# 5. Check missing values

print("\n1. CHECKING MISSING VALUES")

print(orders_df.isnull().sum().sum())

# No missing values were found during initial inspection.
# No missing values need to be filled or removed.


# 6. Check duplicate records

print("\n2. CHECKING DUPLICATE RECORDS")

duplicate_count = orders_df.duplicated().sum()

print("Duplicate Records:", duplicate_count)

# Remove exact duplicate rows if any are found.

orders_df = orders_df.drop_duplicates()


# 7. Check invalid date records

print("\n3. CHECKING INVALID DATES")

invalid_dates = orders_df[
    orders_df["Order Date"].isnull()
    | orders_df["Ship Date"].isnull()
]

print("Invalid Date Records:", len(invalid_dates))

# Remove records with invalid dates if any exist.

orders_df = orders_df.dropna(
    subset=["Order Date", "Ship Date"]
)


# 8. Check shipping date consistency

print("\n4. CHECKING SHIPPING DATE CONSISTENCY")

invalid_shipping = orders_df[
    orders_df["Ship Date"] < orders_df["Order Date"]
]

print("Invalid Shipping Records:", len(invalid_shipping))


# 9. Create shipping duration column

orders_df["Shipping Days"] = (
    orders_df["Ship Date"] - orders_df["Order Date"]
).dt.days

print("\nShipping Duration Column Created!")


# 10. Check numerical values

print("\n5. NUMERICAL DATA VALIDATION")

print("Invalid Sales:", (orders_df["Sales"] < 0).sum())

print("Invalid Quantity:", (orders_df["Quantity"] <= 0).sum())

print(
    "Invalid Discount:",
    ((orders_df["Discount"] < 0) |
     (orders_df["Discount"] > 1)).sum()
)


# 11. Create profit category

orders_df["Profit Category"] = orders_df["Profit"].apply(
    lambda x:
    "High Profit" if x > 100
    else "Low Profit" if x > 0
    else "No Profit" if x == 0
    else "Loss"
)

print("\nProfit Category Column Created!")


# 12. Create order year and month columns

orders_df["Order Year"] = orders_df["Order Date"].dt.year

orders_df["Order Month"] = orders_df["Order Date"].dt.month

orders_df["Order Month Name"] = (
    orders_df["Order Date"].dt.month_name()
)

print("\nDate-Based Columns Created!")


# 13. Save cleaned dataset

output_path = OUTPUT_DIR / "cleaned_orders.csv"

orders_df.to_csv(output_path, index=False)

print("\n6. CLEANED DATASET SAVED")

print("File Location:", output_path)


# 14. Final dataset information

print("\n7. FINAL DATASET INFORMATION")

print("Final Dataset Shape:", orders_df.shape)

print("\nFinal Missing Values:")
print(orders_df.isnull().sum().sum())

print("\nFinal Duplicate Records:")
print(orders_df.duplicated().sum())


# 15. Display final records

print("\nFirst 5 Cleaned Records:")

print(orders_df.head())


print("\n" + "=" * 60)
print("DATA PREPROCESSING COMPLETED SUCCESSFULLY!")
print("=" * 60)
