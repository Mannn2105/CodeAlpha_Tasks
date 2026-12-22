
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import spearmanr

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "sample_-_superstore.xls"
OUTPUT_DIR = BASE_DIR / "visualizations"
REPORT_DIR = BASE_DIR / "reports"

OUTPUT_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

# Load dataset
df = pd.read_excel(DATA_PATH, sheet_name="Orders")
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("\n========== DATASET OVERVIEW ==========")
print("Dataset shape:", df.shape)
print("\nColumn information:")
print(df.dtypes)
print("\nFirst five records:")
print(df.head())

# Data quality checks
print("\n========== DATA QUALITY ==========")
print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())
print("Unique customers:", df["Customer ID"].nunique())
print("Unique orders:", df["Order ID"].nunique())

# Descriptive statistics
print("\n========== DESCRIPTIVE STATISTICS ==========")
print(df[["Sales", "Quantity", "Discount", "Profit"]].describe())

# Overall business performance
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
profit_margin = (total_profit / total_sales) * 100

print("\n========== BUSINESS PERFORMANCE ==========")
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Profit Margin: {profit_margin:.2f}%")

# Category analysis
category_data = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Transactions=("Order ID", "count")
).reset_index()

category_data["Profit_Margin"] = (
    category_data["Total_Profit"] / category_data["Total_Sales"] * 100
)

print("\n========== CATEGORY ANALYSIS ==========")
print(category_data.round(2).to_string(index=False))
category_data.to_csv(REPORT_DIR / "category_analysis.csv", index=False)

# Sub-category analysis
subcategory_data = df.groupby("Sub-Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).sort_values("Total_Profit").reset_index()

print("\n========== SUB-CATEGORY ANALYSIS ==========")
print(subcategory_data.round(2).to_string(index=False))
subcategory_data.to_csv(REPORT_DIR / "subcategory_analysis.csv", index=False)

# Regional analysis
region_data = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Transactions=("Order ID", "count")
).reset_index()

region_data["Profit_Margin"] = (
    region_data["Total_Profit"] / region_data["Total_Sales"] * 100
)

print("\n========== REGIONAL ANALYSIS ==========")
print(region_data.round(2).to_string(index=False))
region_data.to_csv(REPORT_DIR / "region_analysis.csv", index=False)

# Discount analysis
discount_data = df.groupby("Discount").agg(
    Average_Profit=("Profit", "mean"),
    Loss_Records=("Profit", lambda x: (x < 0).sum()),
    Transactions=("Profit", "count")
).reset_index()

discount_data["Loss_Percentage"] = (
    discount_data["Loss_Records"] / discount_data["Transactions"] * 100
)

print("\n========== DISCOUNT ANALYSIS ==========")
print(discount_data.round(2).to_string(index=False))
discount_data.to_csv(REPORT_DIR / "discount_analysis.csv", index=False)

# Hypothesis test: Discount and Profit relationship
correlation, p_value = spearmanr(df["Discount"], df["Profit"])

print("\n========== HYPOTHESIS TEST ==========")
print(f"Spearman Correlation: {correlation:.4f}")
print(f"P-value: {p_value:.4e}")

if p_value < 0.05:
    print("Result: Statistically significant relationship.")
else:
    print("Result: No statistically significant relationship.")

# Monthly sales analysis
monthly_data = (
    df.set_index("Order Date")
    .resample("MS")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
)

monthly_data.to_csv(REPORT_DIR / "monthly_analysis.csv", index=False)

# Chart 1: Sales by category
plt.figure(figsize=(9, 5))
sns.barplot(data=category_data, x="Category", y="Total_Sales")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "sales_by_category.png", dpi=300)
plt.close()

# Chart 2: Profit by region
plt.figure(figsize=(9, 5))
sns.barplot(data=region_data, x="Region", y="Total_Profit")
plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "profit_by_region.png", dpi=300)
plt.close()

# Chart 3: Discount vs Profit
plot_data = df.sample(n=min(3000, len(df)), random_state=42)

plt.figure(figsize=(9, 5))
plt.scatter(
    plot_data["Discount"],
    plot_data["Profit"],
    alpha=0.4,
    s=10
)
plt.title("Relationship Between Discount and Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "discount_vs_profit.png", dpi=150)
plt.close()

# Chart 4: Monthly sales trend
plt.figure(figsize=(12, 5))
plt.plot(monthly_data["Order Date"], monthly_data["Total_Sales"])
plt.title("Monthly Sales Trend")
plt.xlabel("Order Date")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_sales_trend.png", dpi=300)
plt.close()

# Chart 5: Profit distribution
plt.figure(figsize=(9, 5))
sns.histplot(data=df, x="Profit", bins=50, kde=True)
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "profit_distribution.png", dpi=300)
plt.close()

print("\n========== ANALYSIS COMPLETED ==========")
print("Charts saved in:", OUTPUT_DIR)
print("Reports saved in:", REPORT_DIR)
