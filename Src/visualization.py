
# ============================================================
# PROJECT: E-COMMERCE SALES & PROFITABILITY ANALYSIS
# FILE: visualization.py
# PURPOSE: Professional Business Visualizations
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# 1. Project paths

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "Processed" / "cleaned_orders.csv"

OUTPUT_DIR = BASE_DIR / "Output" / "Charts"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 2. Load dataset

df = pd.read_csv(DATA_PATH)

df["Order Date"] = pd.to_datetime(df["Order Date"])

print("Dataset loaded successfully!")


# ============================================================
# 3. CATEGORY-WISE SALES
# ============================================================

category = df.groupby("Category")["Sales"].sum().sort_values()

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(category.index, category.values)

ax.set_title("Category-wise Sales Performance", fontsize=15)
ax.set_xlabel("Total Sales ($)")
ax.set_ylabel("Category")

ax.bar_label(bars, fmt="%.0f", padding=4)

ax.grid(axis="x", alpha=0.3)
fig.tight_layout()

fig.savefig(OUTPUT_DIR / "01_category_sales.png", dpi=300)
plt.close(fig)


# ============================================================
# 4. CATEGORY-WISE PROFIT
# ============================================================

category_profit = df.groupby("Category")["Profit"].sum().sort_values()

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(category_profit.index, category_profit.values)

ax.set_title("Category-wise Profit Performance", fontsize=15)
ax.set_xlabel("Total Profit ($)")
ax.set_ylabel("Category")

ax.bar_label(bars, fmt="%.0f", padding=4)

ax.axvline(0, linewidth=1)
ax.grid(axis="x", alpha=0.3)

fig.tight_layout()

fig.savefig(OUTPUT_DIR / "02_category_profit.png", dpi=300)
plt.close(fig)


# ============================================================
# 5. REGION-WISE SALES
# ============================================================

region = df.groupby("Region")["Sales"].sum().sort_values()

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(region.index, region.values)

ax.set_title("Region-wise Sales Performance", fontsize=15)
ax.set_xlabel("Total Sales ($)")

ax.bar_label(bars, fmt="%.0f", padding=4)

ax.grid(axis="x", alpha=0.3)
fig.tight_layout()

fig.savefig(OUTPUT_DIR / "03_region_sales.png", dpi=300)
plt.close(fig)


# ============================================================
# 6. MONTHLY SALES TREND
# ============================================================

df["Year_Month"] = df["Order Date"].dt.to_period("M")

monthly = df.groupby("Year_Month")["Sales"].sum()

fig, ax = plt.subplots(figsize=(14, 6))

ax.plot(
    monthly.index.astype(str),
    monthly.values,
    marker="o",
    linewidth=2
)

ax.set_title("Monthly Sales Trend", fontsize=15)
ax.set_xlabel("Year and Month")
ax.set_ylabel("Total Sales ($)")

ax.tick_params(axis="x", rotation=90)

ax.grid(alpha=0.3)
fig.tight_layout()

fig.savefig(OUTPUT_DIR / "04_monthly_sales.png", dpi=300)
plt.close(fig)


# ============================================================
# 7. TOP 10 PRODUCTS
# ============================================================

products = df.groupby("Product Name")["Sales"].sum()

top_products = products.nlargest(10).sort_values()

fig, ax = plt.subplots(figsize=(12, 7))

bars = ax.barh(top_products.index, top_products.values)

ax.set_title("Top 10 Products by Sales", fontsize=15)
ax.set_xlabel("Total Sales ($)")

ax.bar_label(bars, fmt="%.0f", padding=4)

ax.grid(axis="x", alpha=0.3)
fig.tight_layout()

fig.savefig(OUTPUT_DIR / "05_top_products.png", dpi=300)
plt.close(fig)


# ============================================================
# 8. CUSTOMER SEGMENT DISTRIBUTION
# ============================================================

segment = df.groupby("Segment")["Sales"].sum()

fig, ax = plt.subplots(figsize=(9, 7))

ax.pie(
    segment.values,
    labels=segment.index,
    autopct="%1.1f%%",
    startangle=90
)

ax.set_title("Customer Segment Sales Contribution", fontsize=15)

fig.tight_layout()

fig.savefig(OUTPUT_DIR / "06_customer_segments.png", dpi=300)
plt.close(fig)


# ============================================================
# 9. SUB-CATEGORY PROFIT
# ============================================================

subcategory = df.groupby("Sub-Category")["Profit"].sum().sort_values()

fig, ax = plt.subplots(figsize=(12, 8))

bars = ax.barh(subcategory.index, subcategory.values)

ax.set_title("Sub-category-wise Profitability", fontsize=15)
ax.set_xlabel("Total Profit ($)")

ax.axvline(0, linewidth=1)

ax.bar_label(bars, fmt="%.0f", padding=4)

ax.grid(axis="x", alpha=0.3)
fig.tight_layout()

fig.savefig(OUTPUT_DIR / "07_subcategory_profit.png", dpi=300)
plt.close(fig)


# ============================================================
# 10. SALES DISTRIBUTION
# ============================================================

fig, ax = plt.subplots(figsize=(10, 6))

ax.hist(
    df["Sales"],
    bins=30,
    edgecolor="black"
)

ax.set_xscale("symlog", linthresh=10)

ax.set_title("Sales Distribution", fontsize=15)
ax.set_xlabel("Sales Amount ($)")
ax.set_ylabel("Frequency")

ax.grid(axis="y", alpha=0.3)
fig.tight_layout()

fig.savefig(OUTPUT_DIR / "08_sales_distribution.png", dpi=300)
plt.close(fig)


# ============================================================
# 11. DISCOUNT VS PROFIT
# ============================================================

discount_profit = df.groupby("Discount").agg(
    Average_Profit=("Profit", "mean"),
    Total_Profit=("Profit", "sum")
)

fig, ax = plt.subplots(figsize=(10, 6))

ax.scatter(
    df["Discount"],
    df["Profit"],
    alpha=0.4
)

ax.set_title("Discount vs Profit Analysis", fontsize=15)
ax.set_xlabel("Discount")
ax.set_ylabel("Profit ($)")

ax.axhline(0, linewidth=1)

ax.grid(alpha=0.3)
fig.tight_layout()

fig.savefig(OUTPUT_DIR / "09_discount_vs_profit.png", dpi=300)
plt.close(fig)


# ============================================================
# 12. COMPLETION
# ============================================================

print("\n" + "=" * 60)
print("ALL PROFESSIONAL CHARTS GENERATED SUCCESSFULLY!")
print("Charts saved at:", OUTPUT_DIR)
print("=" * 60)


