# ApexPlanet Task 3 – Deep-Dive Analysis & Interactive Dashboard

##  Project Overview

This project is completed as part of the **ApexPlanet Software Pvt. Ltd. Internship – Task 3**.

The objective of this task is to perform a deep-dive analysis of sales and customer data, define important business KPIs, perform customer segmentation, and build an interactive dashboard for business decision-making.

The project uses Python, Pandas, Matplotlib, Seaborn, and Streamlit.

---

##  Objective

The main objectives of this project are:

- Define 3–5 important business KPIs.
- Perform deep-dive analysis on customer and sales data.
- Segment customers based on their purchasing behavior.
- Identify important sales and customer patterns.
- Build an interactive dashboard.
- Provide business insights and recommendations.
- Deploy the dashboard as a live web application.

---

##  Dataset

The project uses the following dataset:

`ApexPlanet_DataAnalytics_Dataset.csv`

The dataset contains sales transaction and customer information.

### Important Columns

- `Order_ID`
- `Order_Date`
- `Customer_ID`
- `Customer_Name`
- `Age`
- `Gender`
- `City`
- `Product`
- `Category`
- `Quantity`
- `Unit_Price`
- `Total_Sales`

---

#  Core KPIs

## 1. Total Sales

**Formula:**

`Total Sales = Sum of Total_Sales`

**Business Purpose:**

Measures the overall revenue generated from sales transactions.

---

## 2. Total Orders

**Formula:**

`Total Orders = Count of Unique Order_ID`

**Business Purpose:**

Measures the total number of unique orders.

---

## 3. Total Customers

**Formula:**

`Total Customers = Count of Unique Customer_ID`

**Business Purpose:**

Measures the number of unique customers contributing to the business.

---

## 4. Average Order Value

**Formula:**

`Average Order Value = Total Sales / Total Orders`

**Business Purpose:**

Measures the average revenue generated per order.

---

## 5. Total Quantity

**Formula:**

`Total Quantity = Sum of Quantity`

**Business Purpose:**

Measures the total number of products sold.

---

#  Deep-Dive Analysis

## Customer Segmentation

Customer segmentation was selected as the main deep-dive analysis.

Customers were grouped using `Customer_ID` and analyzed based on:

- Total Sales
- Total Orders
- Total Quantity

Customers were divided into:

- **High Value**
- **Medium Value**
- **Low Value**

This segmentation helps understand differences in customer contribution and purchasing behavior.

---

#  Business Questions

The analysis focuses on the following business questions:

1. Which customer segment contributes the most sales?
2. How many customers belong to each segment?
3. Which customers have higher purchasing value?
4. Which product categories generate higher sales?
5. How do sales change over time?
6. Which cities contribute significantly to sales?
7. How can customer segmentation support business decisions?

---

#  Interactive Dashboard

An interactive dashboard was developed using **Streamlit**.

### Dashboard Features

- Total Sales KPI
- Total Orders KPI
- Total Customers KPI
- Average Order Value KPI
- Total Quantity KPI
- Gender filtering
- Category filtering
- City filtering
- Date filtering
- Sales by Category
- Sales by City
- Monthly Sales Trend
- Customer Segmentation
- High-Value Customer Analysis
- Product Analysis
- Business Insights
- Filtered Dataset Preview
- Download Filtered Data

The dashboard allows users to interactively explore the dataset using different filters.

---

#  Live Dashboard

The Task 3 dashboard has been deployed using **Streamlit Community Cloud**.

**Live Dashboard:**
https://apexplanettask3deepdiveanalysisgit-3dh98zecwbq7zbf2abzrrc.streamlit.app/

The live dashboard allows users to interact with the KPIs, filters, charts, customer segmentation, and business insights.

---

#  Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Streamlit
- Git
- GitHub
- Visual Studio Code

---

#  Project Structure

```text
ApexPlanet_Task3_Deep_Dive_Analysis
│
├── dataset
│   └── ApexPlanet_DataAnalytics_Dataset.csv
│
├── output
│   ├── analysis
│   │   ├── customer_segment_summary.csv
│   │   ├── KPI_Definitions.md
│   │   └── sales_by_customer_segment.png
│   │
│   └── reports
│       └── deep_dive_report.md
│
├── scripts
│   ├── customer_segmentation.py
│   ├── dashboard.py
│   └── kpi_analysis.py
│
├── README.md
├── requirements.txt
└── .gitignore