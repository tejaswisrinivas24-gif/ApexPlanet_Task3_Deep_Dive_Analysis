import pandas as pd
from pathlib import Path

# =====================================================
# TASK 3 - CORE KPI ANALYSIS
# =====================================================

# Project path
base_path = Path(__file__).resolve().parent.parent

# Dataset path
dataset_path = (
    base_path
    / "dataset"
    / "ApexPlanet_DataAnalytics_Dataset.csv"
)

# Load dataset
df = pd.read_csv(dataset_path)

print("=" * 60)
print("TASK 3 - CORE KPI ANALYSIS")
print("=" * 60)

# -----------------------------------------------------
# KPI 1: Total Sales
# -----------------------------------------------------

total_sales = df["Total_Sales"].sum()

# -----------------------------------------------------
# KPI 2: Total Orders
# -----------------------------------------------------

total_orders = df["Order_ID"].nunique()

# -----------------------------------------------------
# KPI 3: Average Order Value
# -----------------------------------------------------

average_order_value = total_sales / total_orders

# -----------------------------------------------------
# KPI 4: Total Customers
# -----------------------------------------------------

total_customers = df["Customer_ID"].nunique()

# -----------------------------------------------------
# KPI 5: Average Quantity per Order
# -----------------------------------------------------

total_quantity = df["Quantity"].sum()

average_quantity_per_order = total_quantity / total_orders

# -----------------------------------------------------
# Display KPIs
# -----------------------------------------------------

print(f"Total Sales: {total_sales:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Average Order Value: {average_order_value:,.2f}")
print(f"Total Customers: {total_customers:,}")
print(f"Average Quantity per Order: {average_quantity_per_order:,.2f}")

print("=" * 60)
print("KPI ANALYSIS COMPLETED")
print("=" * 60)