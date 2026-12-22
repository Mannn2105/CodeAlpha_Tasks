
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project paths
BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "sample_-_superstore.xls"
VISUAL_DIR = BASE_DIR / "visualizations"
REPORT_DIR = BASE_DIR / "reports"

VISUAL_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_excel(DATA_PATH, sheet_name="Orders")
df["Order Date"] = pd.to_datetime(df["Order Date"])

sns.set_theme(style="whitegrid")

# 1. Monthly Sales Trend
monthly = (
    df.set_index("Order Date")
    .resample("MS")
    .agg({"Sales": "sum", "Profit": "sum"})
    .reset_index()
)

plt.figure(figsize=(12, 6))
sns.lineplot(data=monthly, x="Order Date", y="Sales", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Order Date")
plt.ylabel("Sales ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "monthly_sales_trend.png", dpi=200)
plt.close()

# 2. Sales by Category
category = (
    df.groupby("Category", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)

plt.figure(figsize=(9, 5))
sns.barplot(data=category, x="Category", y="Sales")
plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Sales ($)")
plt.tight_layout()
plt.savefig(VISUAL_DIR / "sales_by_category.png", dpi=200)
plt.close()

# 3. Profit by Region
region = (
    df.groupby("Region", as_index=False)["Profit"]
    .sum()
    .sort_values("Profit", ascending=False)
)

plt.figure(figsize=(9, 5))
sns.barplot(data=region, x="Region", y="Profit")
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit ($)")
plt.tight_layout()
plt.savefig(VISUAL_DIR / "profit_by_region.png", dpi=200)
plt.close()

# 4. Discount vs Profit
sample = df.sample(n=min(3000, len(df)), random_state=42)

plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=sample,
    x="Discount",
    y="Profit",
    hue="Category",
    alpha=0.6
)
plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit ($)")
plt.tight_layout()
plt.savefig(VISUAL_DIR / "discount_vs_profit.png", dpi=200)
plt.close()

# 5. Export summary reports
category_report = (
    df.groupby("Category")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    )
    .reset_index()
)

region_report = (
    df.groupby("Region")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    )
    .reset_index()
)

subcategory_report = (
    df.groupby("Sub-Category")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
    .sort_values("Total_Profit")
)

category_report.to_csv(REPORT_DIR / "category_report.csv", index=False)
region_report.to_csv(REPORT_DIR / "region_report.csv", index=False)
subcategory_report.to_csv(REPORT_DIR / "subcategory_report.csv", index=False)

print("VISUAL REPORT GENERATION COMPLETED")
print("Charts saved:", VISUAL_DIR)
print("Reports saved:", REPORT_DIR)
print("Total chart files: 4")
print("Total report files: 3")
