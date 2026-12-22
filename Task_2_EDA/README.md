
# Task 2 - Exploratory Data Analysis (EDA)

## Project Overview

This project performs Exploratory Data Analysis (EDA) on the Sample Superstore dataset to understand sales performance, profitability, customer segments, regional trends, and the relationship between discounts and profit.

The objective is to identify meaningful business insights, detect potential data quality issues, and support data-driven decision-making through statistical analysis and visualizations.

## Dataset Information

- Dataset: Sample Superstore
- Source: Tableau Sample Superstore dataset
- Records: 10,194
- Columns: 21
- Analysis Sheet: Orders

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Jupyter Notebook

## Project Structure

```text
Task_2_EDA/
│
├── data/
│   └── sample_-_superstore.xls
│
├── notebooks/
│
├── visualizations/
│   ├── sales_by_category.png
│   ├── profit_by_region.png
│   ├── discount_vs_profit.png
│   ├── monthly_sales_trend.png
│   └── profit_distribution.png
│
├── reports/
│   ├── category_analysis.csv
│   ├── subcategory_analysis.csv
│   ├── region_analysis.csv
│   ├── discount_analysis.csv
│   └── monthly_analysis.csv
│
├── eda.py
└── README.md
```

## Analysis Performed

### 1. Data Exploration
- Inspected dataset structure and dimensions.
- Examined column names and data types.
- Reviewed descriptive statistics.
- Identified unique customers and orders.

### 2. Data Quality Assessment
- Checked missing values.
- Checked duplicate records.
- Reviewed numerical values and business metrics.
- Examined data consistency.

### 3. Business Analysis
- Sales and profit analysis.
- Category and subcategory performance.
- Regional performance comparison.
- Discount impact analysis.
- Monthly sales trends.

### 4. Statistical Analysis

Spearman rank correlation was used to examine the relationship between discounts and profit.

- Correlation coefficient: -0.5415
- Statistical significance: p < 0.05

The results indicate a moderate negative association between discount levels and profit.

## Key Findings

1. Total sales were approximately $2.33 million.
2. Total profit was approximately $292,296.81.
3. Overall profit margin was 12.56%.
4. Technology generated the highest sales and total profit among the three categories.
5. Furniture had a relatively low profit margin of 2.61%.
6. Tables was the most loss-making subcategory.
7. The West region recorded the highest total profit.
8. The Central region had the lowest profit margin.
9. Higher discount levels were generally associated with lower profitability.

## Business Recommendations

- Review discount policies to reduce unnecessary profit losses.
- Investigate loss-making subcategories, especially Tables.
- Improve profitability in the Furniture category.
- Review regional strategies for the Central region.
- Monitor sales and profit trends regularly.

## Visualizations

The project generates five visualizations:

1. Sales by Category
2. Profit by Region
3. Discount vs Profit
4. Monthly Sales Trend
5. Profit Distribution

All generated charts are available in the `visualizations` directory.

## How to Run the Project

1. Clone or download this repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Run the analysis:

```bash
python eda.py
```

The analysis results, charts, and CSV reports will be generated automatically.

## Conclusion

This project demonstrates practical skills in data exploration, statistical analysis, data quality assessment, business insight generation, and data visualization using Python.

It highlights how exploratory data analysis can help identify profitability challenges and support informed business decisions.

---

**Internship:** CodeAlpha Data Analytics Internship

**Task:** Task 2 - Exploratory Data Analysis
