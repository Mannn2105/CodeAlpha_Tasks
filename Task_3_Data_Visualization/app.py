
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Superstore Business Intelligence",
    page_icon="📊",
    layout="wide"
)

DATA_PATH = Path(__file__).parent / "data" / "sample_-_superstore.xls"

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    df = pd.read_excel(DATA_PATH, sheet_name="Orders")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)
    return df


try:
    df = load_data()
except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()

# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("Superstore Business Intelligence Dashboard")
st.caption("Sales performance, profitability and business insights")

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

selected_regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    options=sorted(df["Segment"].unique()),
    default=sorted(df["Segment"].unique())
)

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered_df = df[
    (df["Order Date"].dt.date >= start_date)
    & (df["Order Date"].dt.date <= end_date)
    & (df["Region"].isin(selected_regions))
    & (df["Category"].isin(selected_categories))
    & (df["Segment"].isin(selected_segments))
].copy()

if filtered_df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# --------------------------------------------------
# KPI METRICS
# --------------------------------------------------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

profit_margin = (
    total_profit / total_sales * 100 if total_sales else 0
)

st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Profit Margin", f"{profit_margin:.2f}%")

st.divider()

# --------------------------------------------------
# SALES AND PROFIT TREND
# --------------------------------------------------

st.subheader("Sales and Profit Trends")

monthly_data = (
    filtered_df.groupby("Year-Month", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .sort_values("Year-Month")
)

monthly_long = monthly_data.melt(
    id_vars="Year-Month",
    value_vars=["Sales", "Profit"],
    var_name="Metric",
    value_name="Amount"
)

fig_trend = px.line(
    monthly_long,
    x="Year-Month",
    y="Amount",
    color="Metric",
    markers=True,
    title="Monthly Sales and Profit"
)

fig_trend.update_layout(
    xaxis_title="Month",
    yaxis_title="Amount ($)",
    hovermode="x unified"
)

st.plotly_chart(fig_trend, use_container_width=True)

# --------------------------------------------------
# CATEGORY PERFORMANCE
# --------------------------------------------------

st.subheader("Category Performance")

category_data = (
    filtered_df.groupby("Category", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

col1, col2 = st.columns(2)

with col1:
    fig_category = px.bar(
        category_data,
        x="Category",
        y="Sales",
        color="Category",
        title="Sales by Category",
        text_auto=".2s"
    )
    st.plotly_chart(fig_category, use_container_width=True)

with col2:
    fig_profit = px.bar(
        category_data,
        x="Category",
        y="Profit",
        color="Category",
        title="Profit by Category",
        text_auto=".2s"
    )
    st.plotly_chart(fig_profit, use_container_width=True)

# --------------------------------------------------
# REGIONAL PERFORMANCE
# --------------------------------------------------

st.subheader("Regional Performance")

region_data = (
    filtered_df.groupby("Region", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

fig_region = px.bar(
    region_data,
    x="Region",
    y=["Sales", "Profit"],
    barmode="group",
    title="Sales and Profit by Region"
)

st.plotly_chart(fig_region, use_container_width=True)

# --------------------------------------------------
# SUB-CATEGORY PROFITABILITY
# --------------------------------------------------

st.subheader("Sub-Category Profitability")

subcategory_data = (
    filtered_df.groupby("Sub-Category", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .sort_values("Profit")
)

fig_subcategory = px.bar(
    subcategory_data,
    x="Profit",
    y="Sub-Category",
    orientation="h",
    color="Profit",
    color_continuous_scale="RdYlGn",
    title="Profit by Sub-Category"
)

st.plotly_chart(fig_subcategory, use_container_width=True)

# --------------------------------------------------
# DISCOUNT ANALYSIS
# --------------------------------------------------

st.subheader("Discount vs Profit Analysis")

fig_discount = px.scatter(
    filtered_df.sample(
        n=min(3000, len(filtered_df)),
        random_state=42
    ),
    x="Discount",
    y="Profit",
    color="Category",
    size="Sales",
    hover_data=["Sub-Category", "Region"],
    title="Relationship Between Discount and Profit"
)

st.plotly_chart(fig_discount, use_container_width=True)

# --------------------------------------------------
# DATA TABLE
# --------------------------------------------------


# --------------------------------------------------
# AUTOMATED BUSINESS INSIGHTS
# --------------------------------------------------

st.divider()
st.subheader("Business Insights & Recommendations")

category_profit = (
    filtered_df.groupby("Category")["Profit"].sum()
)

region_profit = (
    filtered_df.groupby("Region")["Profit"].sum()
)

subcategory_profit = (
    filtered_df.groupby("Sub-Category")["Profit"].sum()
)

discount_profit = (
    filtered_df.groupby("Discount")["Profit"].mean()
)

best_category = category_profit.idxmax()
worst_category = category_profit.idxmin()

best_region = region_profit.idxmax()
worst_region = region_profit.idxmin()

best_subcategory = subcategory_profit.idxmax()
worst_subcategory = subcategory_profit.idxmin()

avg_discount = filtered_df["Discount"].mean()

insight_col1, insight_col2 = st.columns(2)

with insight_col1:
    st.markdown("#### Performance Highlights")

    st.success(
        f"**Top Category:** {best_category} "
        f"generated ${category_profit.max():,.2f} profit."
    )

    st.success(
        f"**Best Region:** {best_region} "
        f"generated ${region_profit.max():,.2f} profit."
    )

    st.info(
        f"**Top Sub-Category:** {best_subcategory} "
        f"generated ${subcategory_profit.max():,.2f} profit."
    )

with insight_col2:
    st.markdown("#### Areas Requiring Attention")

    st.warning(
        f"**Weakest Category:** {worst_category} "
        f"generated ${category_profit.min():,.2f} profit."
    )

    st.warning(
        f"**Weakest Region:** {worst_region} "
        f"generated ${region_profit.min():,.2f} profit."
    )

    if subcategory_profit.min() < 0:
        st.error(
            f"**Loss-Making Sub-Category:** {worst_subcategory} "
            f"recorded ${subcategory_profit.min():,.2f} profit."
        )
    else:
        st.success("All sub-categories are profitable in this selection.")

st.info(
    f"**Average Discount:** {avg_discount:.1%}. "
    "Review high-discount transactions to understand their impact "
    "on profitability."
)

st.markdown(
    "**Business Recommendation:** Review discount policies, "
    "investigate loss-making product categories, and focus on "
    "regions and products delivering stronger profitability."
)

st.subheader("Detailed Business Data")

st.dataframe(
    filtered_df[
        [
            "Order Date",
            "Order ID",
            "Region",
            "Category",
            "Sub-Category",
            "Sales",
            "Discount",
            "Profit"
        ]
    ],
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# DOWNLOAD FILTERED DATA
# --------------------------------------------------

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data as CSV",
    data=csv_data,
    file_name="superstore_filtered_data.csv",
    mime="text/csv"
)

st.divider()

st.caption("CodeAlpha Internship | Task 3: Data Visualization")
