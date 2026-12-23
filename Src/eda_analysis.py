
# =====================================================
# PROJECT: E-COMMERCE SALES & PROFITABILITY ANALYSIS
# FILE: eda_analysis.py
# PURPOSE: Exploratory Data Analysis (EDA)
# =====================================================


# 1. Import required libraries

import pandas as pd
import numpy as np
from pathlib import Path


# 2. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "Processed" / "cleaned_orders.csv"

OUTPUT_DIR = BASE_DIR / "Output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 3. Load cleaned dataset

orders_df = pd.read_csv(DATA_PATH)

orders_df["Order Date"] = pd.to_datetime(orders_df["Order Date"])

print("=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

print("\nDataset Shape:", orders_df.shape)


# =====================================================
# 4. SALES ANALYSIS
# =====================================================

print("\n1. SALES ANALYSIS")

total_sales = orders_df["Sales"].sum()

average_sales = orders_df["Sales"].mean()

highest_sale = orders_df["Sales"].max()

lowest_sale = orders_df["Sales"].min()

total_quantity = orders_df["Quantity"].sum()

total_orders = orders_df["Order ID"].nunique()

print("Total Sales:", round(total_sales, 2))

print("Average Sales:", round(average_sales, 2))

print("Highest Sale:", round(highest_sale, 2))

print("Lowest Sale:", round(lowest_sale, 2))

print("Total Quantity Sold:", total_quantity)

print("Unique Orders:", total_orders)


# =====================================================
# 5. PROFIT ANALYSIS
# =====================================================

print("\n2. PROFIT ANALYSIS")

total_profit = orders_df["Profit"].sum()

average_profit = orders_df["Profit"].mean()

highest_profit = orders_df["Profit"].max()

lowest_profit = orders_df["Profit"].min()

profit_margin = (total_profit / total_sales) * 100

loss_records = (orders_df["Profit"] < 0).sum()

profitable_records = (orders_df["Profit"] > 0).sum()

print("Total Profit:", round(total_profit, 2))

print("Average Profit:", round(average_profit, 2))

print("Highest Profit:", round(highest_profit, 2))

print("Lowest Profit:", round(lowest_profit, 2))

print("Overall Profit Margin:", round(profit_margin, 2), "%")

print("Loss-Making Transactions:", loss_records)

print("Profitable Transactions:", profitable_records)


# =====================================================
# 6. CATEGORY-WISE ANALYSIS
# =====================================================

print("\n3. CATEGORY-WISE ANALYSIS")

category_analysis = orders_df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
).reset_index()

category_analysis["Profit_Margin"] = (
    category_analysis["Total_Profit"]
    / category_analysis["Total_Sales"]
) * 100

category_analysis = category_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

print(category_analysis.round(2))

print("\nHighest Sales Category:")

print(category_analysis.iloc[0]["Category"])


# =====================================================
# 7. REGION-WISE ANALYSIS
# =====================================================

print("\n4. REGION-WISE ANALYSIS")

region_analysis = orders_df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
).reset_index()

region_analysis["Profit_Margin"] = (
    region_analysis["Total_Profit"]
    / region_analysis["Total_Sales"]
) * 100

region_analysis = region_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

print(region_analysis.round(2))

print("\nHighest Sales Region:")

print(region_analysis.iloc[0]["Region"])


# =====================================================
# 8. CUSTOMER SEGMENT ANALYSIS
# =====================================================

print("\n5. CUSTOMER SEGMENT ANALYSIS")

segment_analysis = orders_df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
).reset_index()

segment_analysis = segment_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

print(segment_analysis.round(2))


# =====================================================
# 9. PRODUCT ANALYSIS
# =====================================================

print("\n6. PRODUCT ANALYSIS")

product_analysis = orders_df.groupby(
    "Product Name"
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
).reset_index()


# Top 10 products by sales

top_products = product_analysis.sort_values(
    by="Total_Sales",
    ascending=False
).head(10)

print("\nTop 10 Products by Sales:")

print(top_products.round(2).to_string(index=False))


# Bottom 10 products by profit

bottom_products = product_analysis.sort_values(
    by="Total_Profit",
    ascending=True
).head(10)

print("\n10 Lowest Profit Products:")

print(bottom_products.round(2).to_string(index=False))


# =====================================================
# 10. MONTHLY SALES ANALYSIS
# =====================================================

print("\n7. MONTHLY SALES ANALYSIS")

orders_df["Year_Month"] = (
    orders_df["Order Date"].dt.to_period("M").astype(str)
)

monthly_analysis = orders_df.groupby(
    "Year_Month"
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).reset_index()

monthly_analysis = monthly_analysis.sort_values(
    by="Year_Month"
)

print(monthly_analysis.to_string(index=False))


# =====================================================
# 11. CUSTOMER ANALYSIS
# =====================================================

print("\n8. CUSTOMER ANALYSIS")

customer_analysis = orders_df.groupby(
    ["Customer ID", "Customer Name"]
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

top_customers = customer_analysis.sort_values(
    by="Total_Sales",
    ascending=False
).head(10)

print("\nTop 10 Customers by Sales:")

print(top_customers.round(2).to_string(index=False))


# =====================================================
# 12. SUB-CATEGORY ANALYSIS
# =====================================================

print("\n9. SUB-CATEGORY ANALYSIS")

subcategory_analysis = orders_df.groupby(
    "Sub-Category"
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
).reset_index()

subcategory_analysis = subcategory_analysis.sort_values(
    by="Total_Profit",
    ascending=False
)

print(subcategory_analysis.round(2).to_string(index=False))


# =====================================================
# 13. NUMPY CALCULATIONS
# =====================================================

print("\n10. NUMPY STATISTICAL ANALYSIS")

sales_array = orders_df["Sales"].to_numpy()

profit_array = orders_df["Profit"].to_numpy()

print("Sales Standard Deviation:", round(np.std(sales_array), 2))

print("Sales Median:", round(np.median(sales_array), 2))

print("Profit Standard Deviation:", round(np.std(profit_array), 2))

print("Profit Median:", round(np.median(profit_array), 2))


# =====================================================
# 14. SAVE ANALYSIS RESULTS
# =====================================================

print("\n11. SAVING ANALYSIS RESULTS")

category_analysis.to_csv(
    OUTPUT_DIR / "category_analysis.csv",
    index=False
)

region_analysis.to_csv(
    OUTPUT_DIR / "region_analysis.csv",
    index=False
)

segment_analysis.to_csv(
    OUTPUT_DIR / "segment_analysis.csv",
    index=False
)

top_products.to_csv(
    OUTPUT_DIR / "top_products.csv",
    index=False
)

bottom_products.to_csv(
    OUTPUT_DIR / "bottom_products.csv",
    index=False
)

monthly_analysis.to_csv(
    OUTPUT_DIR / "monthly_analysis.csv",
    index=False
)

top_customers.to_csv(
    OUTPUT_DIR / "top_customers.csv",
    index=False
)

subcategory_analysis.to_csv(
    OUTPUT_DIR / "subcategory_analysis.csv",
    index=False
)


# =====================================================
# 15. COMPLETION MESSAGE
# =====================================================

print("\n" + "=" * 60)

print("EXPLORATORY DATA ANALYSIS COMPLETED!")

print("Analysis results saved inside Output folder.")

print("=" * 60)
