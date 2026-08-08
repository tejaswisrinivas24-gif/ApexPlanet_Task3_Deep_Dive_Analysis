# ApexPlanet Task 3 - Deep-Dive Analysis Report

## 1. Project Objective

The objective of this project is to perform deeper business analysis on
the ApexPlanet Data Analytics dataset and develop an interactive dashboard
to support data-driven decision-making.

The analysis focuses on sales performance and customer purchasing behavior.

---

## 2. Dataset Overview

The dataset contains sales transaction information including:

- Order ID
- Order Date
- Customer ID
- Customer Name
- Age
- Gender
- City
- Product
- Category
- Quantity
- Unit Price
- Total Sales

The dataset was analyzed using Python, Pandas, and Streamlit.

---

## 3. Core KPIs

The dashboard provides the following key performance indicators:

### Total Sales

Formula:

Total Sales = Sum of Total_Sales

Purpose:

Measures the overall sales generated from the transactions.

### Total Orders

Formula:

Total Orders = Count of unique Order_ID

Purpose:

Measures the number of unique orders.

### Total Customers

Formula:

Total Customers = Count of unique Customer_ID

Purpose:

Measures the number of unique customers.

### Average Order Value

Formula:

Average Order Value = Total Sales / Total Orders

Purpose:

Measures the average sales value generated per order.

### Total Quantity

Formula:

Total Quantity = Sum of Quantity

Purpose:

Measures the total number of products sold.

---

## 4. Deep-Dive Analysis

### Customer Segmentation

Customer segmentation was selected as the deep-dive analysis because the
dataset contains customer-level information and sales transactions.

Customers were grouped using Customer_ID.

For each customer, the following metrics were calculated:

- Total Sales
- Total Orders
- Total Quantity

Customers were then divided into three groups:

- Low Value
- Medium Value
- High Value

The segmentation is based on the distribution of customer sales.

---

## 5. Business Questions

The analysis addresses the following questions:

1. Which customer segment generates the highest sales?
2. How many customers belong to each segment?
3. Which customers contribute strongly to overall sales?
4. How can customer purchasing behavior support business decisions?
5. Which customer groups should receive greater attention?

---

## 6. Sales Analysis

The interactive dashboard provides analysis of:

- Sales by Category
- Sales by City
- Monthly Sales Trend
- Sales by Gender
- Top Products by Sales

These views help identify important patterns in sales performance.

---

## 7. Customer Segmentation Findings

The dashboard provides a comparison between Low Value,
Medium Value, and High Value customers.

High-value customers represent customers with comparatively higher
total sales.

Medium-value customers represent customers with moderate purchasing
contribution.

Low-value customers represent customers with comparatively lower
purchasing contribution.

The exact values can be explored interactively using the dashboard
filters.

---

## 8. Business Recommendations

### High-Value Customers

- Focus on customer retention.
- Develop suitable loyalty strategies.
- Monitor purchasing patterns.
- Encourage repeat purchases.

### Medium-Value Customers

- Encourage repeat purchases.
- Use targeted promotional campaigns.
- Identify opportunities to increase order value.

### Low-Value Customers

- Understand their product preferences.
- Encourage more frequent purchases.
- Use appropriate promotional strategies.

---

## 9. Interactive Dashboard

The Streamlit dashboard provides:

- Five core KPIs
- Gender filter
- Category filter
- City filter
- Date range filter
- Sales by category
- Sales by city
- Monthly sales trend
- Customer segmentation
- High-value customer analysis
- Top product analysis
- Business insights
- Filtered dataset preview
- Filtered data download

The filters allow users to dynamically explore different parts of the
dataset.

---

## 10. Tools and Technologies

The project was developed using:

- Python
- Pandas
- Matplotlib
- Seaborn
- Streamlit
- VS Code
- Git and GitHub

---

## 11. Project Outcome

The project combines KPI analysis, customer segmentation, and an
interactive dashboard to provide a deeper understanding of sales and
customer behavior.

The dashboard allows business users to interact with the data and
explore important patterns for decision-making.

---

## 12. Conclusion

The analysis demonstrates how raw sales data can be transformed into
meaningful business insights through data analysis and interactive
visualization.

Customer segmentation provides an additional perspective beyond basic
sales reporting and helps identify different customer-value groups.

The interactive dashboard makes these insights easier to explore and
communicate.

---

## 13. Live Dashboard

The live dashboard link will be added after deployment.

**Live Dashboard:** https://apexplanettask3deepdiveanalysisgit-3dh98zecwbq7zbf2abzrrc.streamlit.app/

---

## 14. GitHub Repository

The complete source code, analysis files, dataset documentation, and
dashboard files will be maintained in the GitHub repository.

**GitHub Repository:** https://github.com/tejaswisrinivas24-gif/ApexPlanet_Task3_Deep_Dive_Analysis.git