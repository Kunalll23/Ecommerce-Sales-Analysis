
# =====================================================
# PROJECT: E-COMMERCE SALES & PROFITABILITY ANALYSIS
# FILE: business_insights.py
# PURPOSE: Generate Business Insights
# =====================================================

import pandas as pd
from pathlib import Path


# 1. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "Processed" / "cleaned_orders.csv"

OUTPUT_DIR = BASE_DIR / "Output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 2. Load dataset

df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("E-COMMERCE BUSINESS INSIGHTS")
print("=" * 60)


# 3. Overall business performance

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()

profit_margin = (total_profit / total_sales) * 100

print("\n1. OVERALL BUSINESS PERFORMANCE")

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Quantity Sold:", total_quantity)
print("Profit Margin:", round(profit_margin, 2), "%")


# 4. Category performance

category = df.groupby("Category").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
)

print("\n2. CATEGORY PERFORMANCE")

print(category.round(2))

print(
    "\nHighest Sales Category:",
    category["Sales"].idxmax()
)

print(
    "Highest Profit Category:",
    category["Profit"].idxmax()
)


# 5. Regional performance

region = df.groupby("Region").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
)

print("\n3. REGIONAL PERFORMANCE")

print(region.round(2))

print("Best Sales Region:", region["Sales"].idxmax())

print("Lowest Sales Region:", region["Sales"].idxmin())


# 6. Customer segment analysis

segment = df.groupby("Segment")["Sales"].sum()

segment_percentage = (
    segment / total_sales
) * 100

print("\n4. CUSTOMER SEGMENT ANALYSIS")

print(segment_percentage.round(2).astype(str) + "%")

print("Highest Contributing Segment:", segment.idxmax())


# 7. Product performance

product = df.groupby("Product Name").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
)

print("\n5. TOP 5 PRODUCTS BY SALES")

print(
    product.sort_values(
        "Sales", ascending=False
    ).head(5).round(2)
)

print("\n5 LOWEST PROFIT PRODUCTS")

print(
    product.sort_values(
        "Profit", ascending=True
    ).head(5).round(2)
)


# 8. Sub-category performance

subcategory = df.groupby("Sub-Category").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
)

print("\n6. SUB-CATEGORY PERFORMANCE")

print(
    subcategory.sort_values(
        "Profit", ascending=False
    ).round(2)
)

print(
    "\nMost Profitable Sub-Category:",
    subcategory["Profit"].idxmax()
)

print(
    "Least Profitable Sub-Category:",
    subcategory["Profit"].idxmin()
)


# 9. Discount analysis

df["Discount Group"] = df["Discount"].map(
    lambda x: f"{x:.0%}"
)

discount_analysis = df.groupby(
    "Discount Group"
).agg(
    Transactions=("Profit", "count"),
    Average_Profit=("Profit", "mean"),
    Total_Profit=("Profit", "sum")
)

print("\n7. DISCOUNT ANALYSIS")

print(discount_analysis.round(2))


# 10. Monthly sales analysis

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Year_Month"] = df["Order Date"].dt.to_period("M")

monthly = df.groupby("Year_Month")["Sales"].sum()

print("\n8. MONTHLY SALES PERFORMANCE")

print("Highest Sales Month:", monthly.idxmax())

print("Highest Monthly Sales:", round(monthly.max(), 2))

print("Lowest Sales Month:", monthly.idxmin())

print("Lowest Monthly Sales:", round(monthly.min(), 2))


# 11. Statistical analysis

print("\n9. SALES STATISTICS")

print("Average Sales:", round(df["Sales"].mean(), 2))

print("Median Sales:", round(df["Sales"].median(), 2))

print("Sales Standard Deviation:", round(df["Sales"].std(), 2))


# 12. Save business insights

report_path = OUTPUT_DIR / "business_insights.txt"

with open(report_path, "w", encoding="utf-8") as file:

    file.write("E-COMMERCE SALES AND PROFITABILITY ANALYSIS\n")
    file.write("=" * 55 + "\n\n")

    file.write(f"Total Sales: {total_sales:.2f}\n")
    file.write(f"Total Profit: {total_profit:.2f}\n")
    file.write(f"Total Orders: {total_orders}\n")
    file.write(f"Total Customers: {total_customers}\n")
    file.write(f"Profit Margin: {profit_margin:.2f}%\n\n")

    file.write("CATEGORY PERFORMANCE\n")
    file.write(category.round(2).to_string() + "\n\n")

    file.write("REGIONAL PERFORMANCE\n")
    file.write(region.round(2).to_string() + "\n\n")

    file.write("CUSTOMER SEGMENT CONTRIBUTION\n")
    file.write(segment_percentage.round(2).to_string() + "\n\n")

    file.write("TOP PRODUCTS\n")
    file.write(
        product.sort_values(
            "Sales", ascending=False
        ).head(10).round(2).to_string()
    )

    file.write("\n\nSUB-CATEGORY PERFORMANCE\n")
    file.write(subcategory.round(2).to_string())

    file.write("\n\nDISCOUNT ANALYSIS\n")
    file.write(discount_analysis.round(2).to_string())

    file.write("\n\nMONTHLY SALES\n")
    file.write(monthly.to_string())


print("\n" + "=" * 60)
print("BUSINESS INSIGHTS GENERATED SUCCESSFULLY!")
print("Report saved at:", report_path)
print("=" * 60)
