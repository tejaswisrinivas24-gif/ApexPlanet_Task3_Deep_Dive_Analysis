import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# =====================================================
# TASK 3 - CUSTOMER SEGMENTATION ANALYSIS
# =====================================================

# Project paths
base_path = Path(__file__).resolve().parent.parent

dataset_path = (
    base_path
    / "dataset"
    / "ApexPlanet_DataAnalytics_Dataset.csv"
)

output_path = (
    base_path
    / "output"
    / "analysis"
)

output_path.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------
# Load dataset
# -----------------------------------------------------

df = pd.read_csv(dataset_path)

# -----------------------------------------------------
# Customer-level sales
# -----------------------------------------------------

customer_sales = (
    df.groupby("Customer_ID")
      .agg(
          Total_Sales=("Total_Sales", "sum"),
          Total_Orders=("Order_ID", "nunique"),
          Total_Quantity=("Quantity", "sum")
      )
      .reset_index()
)

# -----------------------------------------------------
# Customer Segmentation
# -----------------------------------------------------

customer_sales["Customer_Segment"] = pd.cut(
    customer_sales["Total_Sales"],
    bins=[
        -float("inf"),
        customer_sales["Total_Sales"].quantile(0.33),
        customer_sales["Total_Sales"].quantile(0.66),
        float("inf")
    ],
    labels=[
        "Low Value",
        "Medium Value",
        "High Value"
    ]
)

# -----------------------------------------------------
# Segment summary
# -----------------------------------------------------

segment_summary = (
    customer_sales
    .groupby("Customer_Segment", observed=False)
    .agg(
        Customers=("Customer_ID", "count"),
        Sales=("Total_Sales", "sum"),
        Orders=("Total_Orders", "sum"),
        Quantity=("Total_Quantity", "sum")
    )
    .reset_index()
)

print("=" * 60)
print("CUSTOMER SEGMENTATION ANALYSIS")
print("=" * 60)

print(segment_summary)

# -----------------------------------------------------
# Save segment summary
# -----------------------------------------------------

segment_summary.to_csv(
    output_path / "customer_segment_summary.csv",
    index=False
)

# -----------------------------------------------------
# Segment Sales Chart
# -----------------------------------------------------

plt.figure(figsize=(8, 5))

plt.bar(
    segment_summary["Customer_Segment"].astype(str),
    segment_summary["Sales"]
)

plt.title("Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    output_path / "sales_by_customer_segment.png"
)

plt.close()

print("\nCustomer segmentation completed successfully.")
print("Analysis files saved in output/analysis.")