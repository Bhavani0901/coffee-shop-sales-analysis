# ============================================================
# PROJECT: COFFEE SHOP SALES ANALYSIS
# DATASET: Coffee Shop Sales.xlsx
# PERIOD: JANUARY 2023 - JUNE 2023
# ============================================================

# 1. IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
import matplotlib.ticker as mticker

plt.style.use("ggplot")
sns.set_theme(style="whitegrid")


# 2. PROJECT PATHS

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "Coffee Shop Sales.xlsx"

CHARTS_DIR = BASE_DIR / "outputs" / "charts"
REPORTS_DIR = BASE_DIR / "outputs" / "reports"

CHARTS_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)


# 3. LOAD DATASET

df = pd.read_excel(DATA_PATH)

print("\n========== DATASET LOADED ==========")
print(df.head())

# 3. DATASET UNDERSTANDING
print("\n========== DATASET INFORMATION ==========")
df.info()

print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

print("\n========== DATASET SHAPE ==========")
print(df.shape)

print("\n========== UNIQUE VALUES ==========")
print(df.nunique())

# 4. DATA QUALITY CHECK
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DUPLICATE ROWS ==========")
print(df.duplicated().sum())

print("\n========== DUPLICATE TRANSACTION IDs ==========")
print(df["transaction_id"].duplicated().sum())

# 5. DATA CLEANING AND FEATURE ENGINEERING
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"]
)

df["transaction_time"] = pd.to_datetime(
    df["transaction_time"].astype(str),
    format="%H:%M:%S"
).dt.time

# Calculate revenue for each recorded transaction row
df["revenue"] = (
    df["transaction_qty"] * df["unit_price"]
)

# Extract date and time features
df["month"] = df["transaction_date"].dt.month_name()
df["day"] = df["transaction_date"].dt.day_name()
df["hour"] = pd.to_datetime(
    df["transaction_time"].astype(str),
    format="%H:%M:%S"
).dt.hour

print("\n========== PREPROCESSED DATA ==========")
print(df.head())

# 6. EXPLORATORY DATA ANALYSIS
total_records = len(df)
total_products = df["product_type"].nunique()
total_categories = df["product_category"].nunique()
total_stores = df["store_location"].nunique()
total_quantity = df["transaction_qty"].sum()
total_revenue = df["revenue"].sum()
average_revenue = df["revenue"].mean()

print("\n========== BUSINESS OVERVIEW ==========")
print("Total Records:", total_records)
print("Total Product Types:", total_products)
print("Total Categories:", total_categories)
print("Total Stores:", total_stores)
print("Total Quantity Sold:", total_quantity)
print("Total Revenue: $", round(total_revenue, 2))
print("Average Revenue per Record: $", round(average_revenue, 2))

# 7. PRODUCT ANALYSIS
print("\n========== PRODUCT CATEGORY COUNT ==========")
print(df["product_category"].value_counts())

print("\n========== PRODUCT TYPE COUNT ==========")
print(df["product_type"].value_counts())
print("\n========== TOP 10 PRODUCT DETAILS ==========")
print(df["product_detail"].value_counts().head(10))

# Quantity sold by product type
product_quantity = (
    df.groupby("product_type")["transaction_qty"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== PRODUCT QUANTITY ANALYSIS ==========")
print(product_quantity)

# Revenue by product type
product_revenue = (
    df.groupby("product_type")["revenue"]
    .sum()
    .sort_values(ascending=False)
)
print("\n========== PRODUCT REVENUE ANALYSIS ==========")
print(product_revenue)

# 8. REVENUE ANALYSIS
highest_revenue = df["revenue"].max()
lowest_revenue = df["revenue"].min()
category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)
store_revenue = (
    df.groupby("store_location")["revenue"]
    .sum()
    .sort_values(ascending=False)
)
top_5_products = product_revenue.head(5)
print("\n========== REVENUE ANALYSIS ==========")
print("Total Revenue: $", round(total_revenue, 2))
print("Average Revenue per Record: $", round(average_revenue, 2))
print("Highest Revenue per Record: $", round(highest_revenue, 2))
print("Lowest Revenue per Record: $", round(lowest_revenue, 2))

print("\nRevenue by Category:")
print(category_revenue)

print("\nRevenue by Store:")
print(store_revenue)

print("\nTop 5 Products by Revenue:")
print(top_5_products)

# 9. TIME-BASED ANALYSIS
month_order = [
    "January", "February", "March",
    "April", "May", "June"
]
day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]
monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(month_order)
)
daily_revenue = (
    df.groupby("day")["revenue"]
    .sum()
    .reindex(day_order)
)
hourly_revenue = (
    df.groupby("hour")["revenue"]
    .sum()
    .sort_index()
)
hourly_transactions = (
    df["hour"].value_counts().sort_index()
)

print("\n========== MONTHLY REVENUE ==========")
print(monthly_revenue)

print("\n========== DAILY REVENUE ==========")
print(daily_revenue)

print("\n========== HOURLY REVENUE ==========")
print(hourly_revenue)

# 10. STORE PERFORMANCE ANALYSIS
store_analysis = df.groupby("store_location").agg(
    Total_Revenue=("revenue", "sum"),
    Total_Quantity=("transaction_qty", "sum"),
    Total_Records=("transaction_id", "count"),
    Average_Revenue=("revenue", "mean")
)
store_analysis = store_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)
print("\n========== STORE PERFORMANCE ==========")
print(store_analysis)

# 11. CATEGORY PERFORMANCE ANALYSIS
category_analysis = df.groupby("product_category").agg(
    Total_Revenue=("revenue", "sum"),
    Total_Quantity=("transaction_qty", "sum"),
    Total_Records=("transaction_id", "count"),
    Average_Unit_Price=("unit_price", "mean")
)
category_analysis = category_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n========== CATEGORY PERFORMANCE ==========")
print(category_analysis)

# 12. DATA VISUALIZATION
# A. Monthly Revenue Trend
import matplotlib.ticker as mticker

fig, ax = plt.subplots(figsize=(12, 6))

# Plot monthly revenue
ax.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    linewidth=2.5,
    markersize=8,
    label="Monthly Revenue"
)

# Identify the highest revenue month
max_index = monthly_revenue.values.argmax()
max_month = monthly_revenue.index[max_index]
max_revenue = monthly_revenue.iloc[max_index]

# Highlight the highest revenue point
ax.scatter(
    max_month,
    max_revenue,
    color="red",
    s=120,
    zorder=5,
    label="Highest Revenue"
)

# Add revenue labels
for month, revenue in monthly_revenue.items():
    ax.annotate(
        f"${revenue:,.0f}",
        (month, revenue),
        xytext=(0, 12),
        textcoords="offset points",
        ha="center",
        fontsize=9
    )

# Format Y-axis as currency
ax.yaxis.set_major_formatter(
    mticker.StrMethodFormatter("${x:,.0f}")
)

# Chart title and labels
ax.set_title(
    "Monthly Revenue Trend - Coffee Shop Sales",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Month", fontsize=11)
ax.set_ylabel("Revenue ($)", fontsize=11)

# Improve appearance
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
plt.xticks(rotation=30)

plt.tight_layout()

# Save chart
plt.savefig(
    CHARTS_DIR / "monthly_revenue_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

print("Monthly revenue chart saved successfully!")
print("Highest Revenue Month:", max_month)
print("Highest Monthly Revenue: $", round(max_revenue, 2))


# B. Revenue by Product Category

# B. REVENUE BY PRODUCT CATEGORY

fig, ax = plt.subplots(figsize=(12, 7))

# Sort revenue in ascending order
sorted_category_revenue = category_revenue.sort_values()

# Create horizontal bar chart
bars = ax.barh(
    sorted_category_revenue.index,
    sorted_category_revenue.values
)

# Add revenue labels
for bar in bars:
    width = bar.get_width()

    ax.annotate(
        f"${width:,.0f}",
        xy=(width, bar.get_y() + bar.get_height() / 2),
        xytext=(6, 0),
        textcoords="offset points",
        va="center",
        fontsize=9
    )

# Format X-axis as currency
ax.xaxis.set_major_formatter(
    mticker.StrMethodFormatter("${x:,.0f}")
)

# Chart title and labels
ax.set_title(
    "Revenue by Product Category",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Total Revenue ($)")
ax.set_ylabel("Product Category")

# Add grid
ax.grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig(
    CHARTS_DIR / "revenue_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

print("Category revenue chart saved successfully!")


# C. Top 5 Products by Revenue

fig, ax = plt.subplots(figsize=(11, 6))

sorted_top_products = top_5_products.sort_values()

bars = ax.barh(
    sorted_top_products.index,
    sorted_top_products.values
)

# Add data labels
for bar in bars:
    width = bar.get_width()

    ax.annotate(
        f"${width:,.0f}",
        xy=(width, bar.get_y() + bar.get_height() / 2),
        xytext=(6, 0),
        textcoords="offset points",
        va="center",
        fontsize=10
    )

ax.xaxis.set_major_formatter(
    mticker.StrMethodFormatter("${x:,.0f}")
)

ax.set_xlim(right=sorted_top_products.max() * 1.2)

ax.set_title(
    "Top 5 Products by Revenue",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Revenue ($)")
ax.set_ylabel("Product Type")

ax.grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "top_5_products_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

# D. Revenue by Hour
# D. REVENUE BY HOUR

fig, ax = plt.subplots(figsize=(12, 6))

bars = ax.bar(
    hourly_revenue.index,
    hourly_revenue.values
)

# Add data labels
for bar in bars:
    height = bar.get_height()

    ax.annotate(
        f"${height:,.0f}",
        (bar.get_x() + bar.get_width() / 2, height),
        xytext=(0, 5),
        textcoords="offset points",
        ha="center",
        fontsize=8,
        rotation=45
    )

# Currency formatting
ax.yaxis.set_major_formatter(
    mticker.StrMethodFormatter("${x:,.0f}")
)

ax.set_ylim(top=hourly_revenue.max() * 1.18)

ax.set_title(
    "Hourly Revenue Analysis",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Hour of the Day")
ax.set_ylabel("Revenue ($)")

ax.set_xticks(hourly_revenue.index)

ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "hourly_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

# E. Store-wise Revenue
# E. STORE-WISE REVENUE COMPARISON

fig, ax = plt.subplots(figsize=(10, 6))

sorted_store_revenue = store_revenue.sort_values(
    ascending=False
)

bars = ax.bar(
    sorted_store_revenue.index,
    sorted_store_revenue.values
)

# Add data labels
ax.bar_label(
    bars,
    labels=[
        f"${value:,.0f}"
        for value in sorted_store_revenue.values
    ],
    padding=5,
    fontsize=10
)

ax.yaxis.set_major_formatter(
    mticker.StrMethodFormatter("${x:,.0f}")
)

ax.set_ylim(top=sorted_store_revenue.max() * 1.15)

ax.set_title(
    "Revenue Comparison Across Stores",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Store Location")
ax.set_ylabel("Total Revenue ($)")

ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "store_revenue_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)
# F. REVENUE DISTRIBUTION
# F. REVENUE DISTRIBUTION

fig, ax = plt.subplots(figsize=(11, 6))

sns.histplot(
    data=df,
    x="revenue",
    bins=30,
    ax=ax
)

ax.set_yscale("log")

ax.set_title(
    "Distribution of Revenue per Transaction Record",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Revenue ($)")
ax.set_ylabel("Frequency (Log Scale)")

ax.xaxis.set_major_formatter(
    mticker.StrMethodFormatter("${x:,.0f}")
)

ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "revenue_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

# 13. FINAL BUSINESS INSIGHTS
# ==========================================
# SECTION 13: BUSINESS INSIGHTS
# ==========================================

print("\n========== BUSINESS INSIGHTS ==========")

# 1. Overall revenue
total_revenue = df["revenue"].sum()

# 2. Best performing month
best_month = monthly_revenue.idxmax()
best_month_revenue = monthly_revenue.max()

# 3. Lowest performing month
lowest_month = monthly_revenue.idxmin()
lowest_month_revenue = monthly_revenue.min()

# 4. Best performing product category
best_category = category_revenue.idxmax()
best_category_revenue = category_revenue.max()

# 5. Best performing product
best_product = top_5_products.idxmax()
best_product_revenue = top_5_products.max()

# 6. Peak revenue hour
peak_hour = hourly_revenue.idxmax()
peak_hour_revenue = hourly_revenue.max()

# 7. Best performing store
best_store = store_revenue.idxmax()
best_store_revenue = store_revenue.max()

# Display findings
print(f"Total Revenue: ${total_revenue:,.2f}")

print(
    f"Best Revenue Month: {best_month} "
    f"(${best_month_revenue:,.2f})"
)

print(
    f"Lowest Revenue Month: {lowest_month} "
    f"(${lowest_month_revenue:,.2f})"
)

print(
    f"Top Product Category: {best_category} "
    f"(${best_category_revenue:,.2f})"
)

print(
    f"Top Product: {best_product} "
    f"(${best_product_revenue:,.2f})"
)

print(
    f"Peak Revenue Hour: {peak_hour}:00 "
    f"(${peak_hour_revenue:,.2f})"
)

print(
    f"Top Store: {best_store} "
    f"(${best_store_revenue:,.2f})"
)

# 14. EXPORT ANALYSIS RESULTS

# ==========================================
# SECTION 14: GENERATE PROJECT REPORT
# ==========================================

report_path = REPORTS_DIR / "Coffee_Shop_Sales_Report.txt"

with open(report_path, "w", encoding="utf-8") as file:

    file.write("COFFEE SHOP SALES ANALYSIS\n")
    file.write("=" * 45 + "\n\n")

    file.write("PROJECT OVERVIEW\n")
    file.write("-" * 45 + "\n")
    file.write("Dataset: Coffee Shop Sales\n")
    file.write("Analysis Period: January 2023 - June 2023\n")
    file.write(f"Total Records: {len(df):,}\n")
    file.write(f"Total Revenue: ${total_revenue:,.2f}\n\n")

    file.write("KEY BUSINESS FINDINGS\n")
    file.write("-" * 45 + "\n")

    file.write(
        f"Best Revenue Month: {best_month} "
        f"(${best_month_revenue:,.2f})\n"
    )

    file.write(
        f"Lowest Revenue Month: {lowest_month} "
        f"(${lowest_month_revenue:,.2f})\n"
    )

    file.write(
        f"Top Product Category: {best_category} "
        f"(${best_category_revenue:,.2f})\n"
    )

    file.write(
        f"Top Product: {best_product} "
        f"(${best_product_revenue:,.2f})\n"
    )

    file.write(
        f"Peak Revenue Hour: {peak_hour}:00 "
        f"(${peak_hour_revenue:,.2f})\n"
    )

    file.write(
        f"Top Store: {best_store} "
        f"(${best_store_revenue:,.2f})\n\n"
    )

    file.write("TOP 5 PRODUCTS BY REVENUE\n")
    file.write("-" * 45 + "\n")

    for product, revenue in top_5_products.items():
        file.write(f"{product}: ${revenue:,.2f}\n")

    file.write("\nBUSINESS RECOMMENDATIONS\n")
    file.write("-" * 45 + "\n")

    file.write(
        "1. Investigate the factors contributing to "
        "the strongest monthly sales.\n"
    )

    file.write(
        "2. Maintain adequate inventory for high-revenue "
        "product categories.\n"
    )

    file.write(
        "3. Align staffing and product preparation "
        "with peak sales hours.\n"
    )

    file.write(
        "4. Investigate low-performing periods and "
        "store locations to identify improvement opportunities.\n"
    )

print("\nProject report generated successfully!")
print("Report location:", report_path)

