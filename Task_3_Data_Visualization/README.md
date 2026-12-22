# Superstore Business Intelligence Dashboard

## Project Overview

This project transforms raw Superstore sales data into an interactive Business Intelligence Dashboard using Python, Streamlit, and Plotly.

The dashboard helps users understand sales performance, profitability, regional trends, product performance, and discount impact through interactive visualizations and automated business insights.

## Objectives

- Analyze overall sales and profit performance.
- Monitor key business performance indicators.
- Identify high-performing and loss-making product categories.
- Compare regional sales and profitability.
- Understand the relationship between discounts and profit.
- Generate business insights to support data-driven decisions.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Excel

## Dashboard Features

### 1. Key Performance Indicators
- Total Sales
- Total Profit
- Total Orders
- Profit Margin

### 2. Interactive Filters
- Order date range
- Region
- Product category
- Customer segment

### 3. Data Visualizations
- Monthly sales and profit trends
- Sales by product category
- Profit by product category
- Regional sales and profit comparison
- Sub-category profitability
- Discount versus profit analysis

### 4. Business Insights
The dashboard automatically identifies:
- Best-performing category
- Best-performing region
- Top profitable sub-category
- Weakest category and region
- Loss-making sub-categories
- Average discount levels

### 5. Data Export
Users can download the filtered dataset in CSV format.

## Dataset

The project uses the Sample Superstore dataset containing order, customer, product, sales, discount, and profit information.

Dataset dimensions:
- 10,194 records
- 21 columns

## Project Structure

```text
Task_3_Data_Visualization/
│
├── data/
│   └── sample_-_superstore.xls
│
├── reports/
│
├── visualizations/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Mannn2105/CodeAlpha_Tasks.git
```

### 2. Navigate to the Project

```bash
cd CodeAlpha_Tasks/Task_3_Data_Visualization
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser at:

```text
http://localhost:8501
```

## Key Business Value

This dashboard provides a consolidated view of business performance and helps identify areas requiring attention.

It supports better understanding of product profitability, regional performance, sales trends, and discount-related risks.

## Internship Information

**Organization:** CodeAlpha

**Task:** Data Visualization

**Project:** Superstore Business Intelligence Dashboard

## Author

Mann Shah

GitHub: https://github.com/Mannn2105
## Visualizations

### Monthly Sales Trend
![Monthly Sales Trend](visualizations/monthly_sales_trend.png)

### Sales by Category
![Sales by Category](visualizations/sales_by_category.png)

### Profit by Region
![Profit by Region](visualizations/profit_by_region.png)

### Discount vs Profit
![Discount vs Profit](visualizations/discount_vs_profit.png)

## Generated Reports

- category_report.csv
- region_report.csv
- subcategory_report.csv