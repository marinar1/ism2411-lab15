# ISM2411 Lab 15 — Aggregate & Chart (Capstone Warm-up)
# Marina Rodriguez Teixeira
# Run with: python3 aggregate.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
df["revenue"] = df["unit_price"] * df["quantity_sold"]


# ============================================================
# Q1: Revenue by region
# Business question: Which region drives the most revenue?
# ============================================================
by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

top_region = by_region.iloc[0]["region"]
top_revenue = by_region.iloc[0]["revenue"]
avg_region = by_region["revenue"].mean()
pct_region = (top_revenue - avg_region) / avg_region * 100
print(f"Q1 finding: {top_region} drove ${top_revenue:,.0f} in revenue, which is {pct_region:.1f}% above the average region.")
# Finding: South is the top region, with $605,455 in total revenue.


# ============================================================
# Q2: Monthly revenue trend
# Business question: How does revenue change month by month?
# ============================================================
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#60a5fa", linewidth=2)
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

peak = monthly.loc[monthly["revenue"].idxmax()]
peak_name = pd.Timestamp(2025, int(peak["month"]), 1).month_name()
average = monthly["revenue"].mean()
pct_above = (peak["revenue"] - average) / average * 100
print(f"Q2 finding: {peak_name} is the peak month, with ${peak['revenue']:,.0f} in revenue, {pct_above:.1f}% above the monthly average.")
# Finding: December is the peak month, with $199,684 in revenue,
# which is 26.5% above the monthly average.


# ============================================================
# Q3: Order size distribution
# Business question: What does a typical order look like?
# Exercise 5 (Seaborn version): I replaced plt.hist() with sns.histplot().
# One difference: Seaborn adds a smooth curve (kde=True) that shows the
# shape of the distribution, with about the same amount of code.
# ============================================================
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, kde=True, color="#34d399")
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Median order: ${median_order:,.2f}")
print(f"Mean order:   ${mean_order:,.2f}")
# Finding: the distribution is right-skewed. The mean order ($409.32) is about
# 2.8 times the median ($144.99) because a few very large orders pull the mean
# up, so a business analyst should use the median as the typical order size.


# ============================================================
# Q4: My own business question
# Business question: Which product categories bring in the most revenue?
# A manager would use this to decide which products to stock and promote.
# Chart choice: a bar chart, because product categories are separate groups
# being compared, and sorting them from highest to lowest shows the leader right away.
# ============================================================
cat_revenue = df.groupby("product_category")["revenue"].sum().reset_index()
cat_revenue = cat_revenue.sort_values("revenue", ascending=False)

plt.figure(figsize=(10, 5))
plt.bar(cat_revenue["product_category"], cat_revenue["revenue"], color="#a78bfa")
plt.title("Total Revenue by Product Category", fontsize=14, fontweight="bold")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

top_category = cat_revenue.iloc[0]["product_category"]
top_cat_revenue = cat_revenue.iloc[0]["revenue"]
print(f"Q4 finding: {top_category} is the top product category, with ${top_cat_revenue:,.0f} in total revenue.")
# Finding: Electronics is the top product category, with $622,377 in revenue,
# about 1.5 times more than Furniture ($404,981), the second-best category.


# ============================================================
# Exercise 6: Multiple aggregations
# Business question: Which region has the most orders, and which has the
# highest average order value?
# ============================================================
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()
region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print(region_summary)

most_orders = region_summary.loc[region_summary["order_count"].idxmax(), "region"]
highest_avg = region_summary.loc[region_summary["avg_order_value"].idxmax(), "region"]
print(f"Most orders: {most_orders}")
print(f"Highest average order value: {highest_avg}")
# Answer: South has the most orders (1,465), and North has the highest
# average order value ($454.00 per order).


# ============================================================
# Reflection (Self-Assessment)
# ============================================================
# 1. Yes. Every chart has a title and labeled axes, and the bar charts are
#    sorted from highest to lowest, so the top region and category stand out
#    in a few seconds. The histogram takes longer to read, so the finding
#    under it explains the skew.
# 2. Q1: South drove $605,455 in revenue, which is 28.6% above the average region.
#    Q2: December drove $199,684 in revenue, which is 26.5% above the average month.
#    Q3: The typical (median) order is $144.99, while the mean is $409.32,
#        about 2.8 times higher, because a few very large orders pull it up.
# 3. The hardest part was remembering to call reset_index() before plotting
#    and to save each chart before plt.show(). The capstone uses the same steps.