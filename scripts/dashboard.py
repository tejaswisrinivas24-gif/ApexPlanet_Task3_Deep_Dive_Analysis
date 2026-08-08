import streamlit as st
import pandas as pd
from pathlib import Path

# ============================================================
# TASK 3 - DEEP-DIVE ANALYSIS & INTERACTIVE DASHBOARD
# ============================================================

# ------------------------------------------------------------
# 1. PAGE CONFIGURATION
# ------------------------------------------------------------

st.set_page_config(
    page_title="ApexPlanet Business Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

# ------------------------------------------------------------
# 2. PROJECT PATH
# ------------------------------------------------------------

BASE_PATH = Path(__file__).resolve().parent.parent

DATASET_PATH = (
    BASE_PATH
    / "dataset"
    / "ApexPlanet_DataAnalytics_Dataset.csv"
)

# ------------------------------------------------------------
# 3. LOAD DATA
# ------------------------------------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv(DATASET_PATH)

    # Convert date column
    data["Order_Date"] = pd.to_datetime(
        data["Order_Date"],
        errors="coerce"
    )

    return data


df = load_data()

# ------------------------------------------------------------
# 4. TITLE
# ------------------------------------------------------------

st.title("📊 ApexPlanet Business Intelligence Dashboard")

st.write(
    "Task 3: Deep-Dive Analysis & Interactive Dashboarding"
)

st.write(
    "This dashboard analyzes sales performance, customer behavior, "
    "and customer segments using interactive filters."
)

st.divider()

# ============================================================
# 5. SIDEBAR FILTERS
# ============================================================

st.sidebar.title("🔎 Dashboard Filters")

# Gender
gender_options = sorted(
    df["Gender"].dropna().unique().tolist()
)

selected_gender = st.sidebar.multiselect(
    "Gender",
    options=gender_options,
    default=gender_options
)

# Category
category_options = sorted(
    df["Category"].dropna().unique().tolist()
)

selected_category = st.sidebar.multiselect(
    "Category",
    options=category_options,
    default=category_options
)

# City
city_options = sorted(
    df["City"].dropna().unique().tolist()
)

selected_city = st.sidebar.multiselect(
    "City",
    options=city_options,
    default=city_options
)

# ------------------------------------------------------------
# Date filter
# ------------------------------------------------------------

valid_dates = df["Order_Date"].dropna()

if not valid_dates.empty:

    min_date = valid_dates.min().date()
    max_date = valid_dates.max().date()

    selected_dates = st.sidebar.date_input(
        "Order Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

else:
    selected_dates = None

# ============================================================
# 6. APPLY FILTERS
# ============================================================

filtered_df = df.copy()

if selected_gender:
    filtered_df = filtered_df[
        filtered_df["Gender"].isin(selected_gender)
    ]

if selected_category:
    filtered_df = filtered_df[
        filtered_df["Category"].isin(selected_category)
    ]

if selected_city:
    filtered_df = filtered_df[
        filtered_df["City"].isin(selected_city)
    ]

if selected_dates and len(selected_dates) == 2:

    start_date = pd.Timestamp(selected_dates[0])
    end_date = pd.Timestamp(selected_dates[1])

    filtered_df = filtered_df[
        (filtered_df["Order_Date"] >= start_date)
        & (filtered_df["Order_Date"] <= end_date)
    ]

# ============================================================
# 7. KPI CALCULATIONS
# ============================================================

total_sales = filtered_df["Total_Sales"].sum()

total_orders = filtered_df["Order_ID"].nunique()

total_customers = filtered_df["Customer_ID"].nunique()

total_quantity = filtered_df["Quantity"].sum()

average_order_value = (
    total_sales / total_orders
    if total_orders > 0
    else 0
)

# ============================================================
# 8. CORE KPIs
# ============================================================

st.header("📌 Core Business KPIs")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "Total Sales",
        f"{total_sales:,.2f}"
    )

with col2:
    st.metric(
        "Total Orders",
        f"{total_orders:,}"
    )

with col3:
    st.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

with col4:
    st.metric(
        "Average Order Value",
        f"{average_order_value:,.2f}"
    )

with col5:
    st.metric(
        "Total Quantity",
        f"{total_quantity:,}"
    )

st.divider()

# ============================================================
# 9. SALES ANALYSIS
# ============================================================

st.header("📈 Sales Performance Analysis")

col1, col2 = st.columns(2)

# ------------------------------------------------------------
# Sales by Category
# ------------------------------------------------------------

with col1:

    st.subheader("Sales by Category")

    category_sales = (
        filtered_df
        .groupby("Category")["Total_Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    if not category_sales.empty:
        st.bar_chart(category_sales)
    else:
        st.info("No category data available.")

# ------------------------------------------------------------
# Sales by City
# ------------------------------------------------------------

with col2:

    st.subheader("Sales by City")

    city_sales = (
        filtered_df
        .groupby("City")["Total_Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    if not city_sales.empty:
        st.bar_chart(city_sales)
    else:
        st.info("No city data available.")

# ============================================================
# 10. MONTHLY SALES TREND
# ============================================================

st.subheader("📅 Monthly Sales Trend")

monthly_sales = (
    filtered_df
    .dropna(subset=["Order_Date"])
    .assign(
        Month=lambda x: x["Order_Date"].dt.to_period("M").astype(str)
    )
    .groupby("Month")["Total_Sales"]
    .sum()
)

if not monthly_sales.empty:
    st.line_chart(monthly_sales)
else:
    st.info("No date information available.")

# ============================================================
# 11. DEEP-DIVE CUSTOMER SEGMENTATION
# ============================================================

st.header("👥 Deep-Dive Customer Segmentation")

st.write(
    "Customers are segmented into Low Value, Medium Value, "
    "and High Value groups based on their total sales."
)

customer_analysis = (
    filtered_df
    .groupby("Customer_ID")
    .agg(
        Total_Sales=("Total_Sales", "sum"),
        Total_Orders=("Order_ID", "nunique"),
        Total_Quantity=("Quantity", "sum")
    )
    .reset_index()
)

# ------------------------------------------------------------
# Create customer segments
# ------------------------------------------------------------

if len(customer_analysis) >= 3:

    try:

        customer_analysis["Customer_Segment"] = pd.qcut(
            customer_analysis["Total_Sales"],
            q=3,
            labels=[
                "Low Value",
                "Medium Value",
                "High Value"
            ],
            duplicates="drop"
        )

        # ----------------------------------------------------
        # Sales by Segment
        # ----------------------------------------------------

        segment_sales = (
            customer_analysis
            .groupby(
                "Customer_Segment",
                observed=False
            )["Total_Sales"]
            .sum()
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Sales by Customer Segment")

            st.bar_chart(segment_sales)

        # ----------------------------------------------------
        # Number of Customers by Segment
        # ----------------------------------------------------

        segment_customers = (
            customer_analysis
            .groupby(
                "Customer_Segment",
                observed=False
            )["Customer_ID"]
            .count()
        )

        with col2:

            st.subheader("Customers by Segment")

            st.bar_chart(segment_customers)

        # ----------------------------------------------------
        # Segment Summary
        # ----------------------------------------------------

        segment_summary = (
            customer_analysis
            .groupby(
                "Customer_Segment",
                observed=False
            )
            .agg(
                Customers=("Customer_ID", "count"),
                Total_Sales=("Total_Sales", "sum"),
                Total_Orders=("Total_Orders", "sum"),
                Total_Quantity=("Total_Quantity", "sum")
            )
            .reset_index()
        )

        st.subheader("Customer Segment Summary")

        st.dataframe(
            segment_summary,
            use_container_width=True
        )

        # ----------------------------------------------------
        # High Value Customer
        # ----------------------------------------------------

        high_value_customers = customer_analysis[
            customer_analysis["Customer_Segment"] == "High Value"
        ]

        if not high_value_customers.empty:

            st.subheader("⭐ High-Value Customers")

            high_value_customers = (
                high_value_customers
                .sort_values(
                    "Total_Sales",
                    ascending=False
                )
            )

            st.dataframe(
                high_value_customers.head(10),
                use_container_width=True
            )

    except ValueError:

        st.warning(
            "Customer segmentation could not be calculated "
            "for the selected filters."
        )

else:

    st.warning(
        "At least 3 customers are required for segmentation."
    )

# ============================================================
# 12. GENDER SALES ANALYSIS
# ============================================================

st.header("⚥ Sales by Gender")

gender_sales = (
    filtered_df
    .groupby("Gender")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

if not gender_sales.empty:
    st.bar_chart(gender_sales)

# ============================================================
# 13. PRODUCT ANALYSIS
# ============================================================

st.header("🛍️ Top Products by Sales")

product_sales = (
    filtered_df
    .groupby("Product")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

if not product_sales.empty:
    st.bar_chart(product_sales)

# ============================================================
# 14. FILTERED DATASET
# ============================================================

st.header("📋 Filtered Dataset")

st.write(
    f"Showing {len(filtered_df):,} records after applying filters."
)

st.dataframe(
    filtered_df.head(100),
    use_container_width=True
)

# ============================================================
# 15. DOWNLOAD FILTERED DATA
# ============================================================

csv_data = filtered_df.to_csv(index=False)

st.download_button(
    label="⬇️ Download Filtered Data",
    data=csv_data,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

# ============================================================
# 16. BUSINESS INSIGHTS
# ============================================================

st.header("💡 Business Insights")

if not filtered_df.empty:

    top_category = (
        filtered_df
        .groupby("Category")["Total_Sales"]
        .sum()
        .idxmax()
    )

    top_city = (
        filtered_df
        .groupby("City")["Total_Sales"]
        .sum()
        .idxmax()
    )

    top_product = (
        filtered_df
        .groupby("Product")["Total_Sales"]
        .sum()
        .idxmax()
    )

    st.write(
        f"• **Top-performing category:** {top_category}"
    )

    st.write(
        f"• **Top-performing city:** {top_city}"
    )

    st.write(
        f"• **Top-performing product:** {top_product}"
    )

    st.write(
        f"• **Total sales for the selected data:** "
        f"{total_sales:,.2f}"
    )

    st.write(
        f"• **Average order value:** "
        f"{average_order_value:,.2f}"
    )

else:

    st.info(
        "No data is available for the selected filters."
    )

# ============================================================
# 17. FOOTER
# ============================================================

st.divider()

st.caption(
    "ApexPlanet Internship - Task 3 | "
    "Deep-Dive Analysis & Interactive Dashboarding"
)