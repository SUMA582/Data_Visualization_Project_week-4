# Data_Visualization_Project_week-4

1. Introduction
   
The purpose of this project is to analyze e-commerce sales data and identify sales
patterns across products and months. The project emphasizes the importance of data
visualization for decision-making in business environments.This project performs end-to-end
data analysis on an e-commerce sales dataset.
It includes:
loading data
cleaning data
performing analysis
creating visualizations
generating insights

2. Objectives

• To clean and preprocess sales data

• To compute monthly and product-wise sales

• To visualize sales performance

• To summarize key observations and insights,

Understand sales trends
Identify best-selling categories
Visualize monthly revenue patterns
Practice Python data analysis workflow

4. Dataset Description

The dataset contains 100 rows and multiple columns including:
date, product, quantity, price, customer_id, region, total_sale/total_sales.

📂 Project Structure

main.py
README.md
requirements.txt
data/
visualizations/
report/

6. Methodology

The following steps were performed:

• Importing pandas and matplotlib

• Reading CSV dataset

• Removing missing and duplicate entries

• Converting date field into datetime

• Creating month column

• Grouping data for aggregation

• Creating bar, line and pie charts


Python Code:
import pandas as pd
import matplotlib.pyplot as plt
# -----------------------------
 1. Load Dataset
# -----------------------------
try:
df = pd.read_csv("data/sales_data.csv")
df.columns = df.columns.str.replace(" ", "_").str.lower()
print("Dataset loaded successfully")
print(df.columns.to_list())
except FileNotFoundError:
print("Error: Dataset not found")
exit()
# -----------------------------
 2. Data Exploration
# -----------------------------
print("\nFirst 5 rows:")
print(df.head())
print("\nDataset Info:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())
# -----------------------------
 3. Data Cleaning
# -----------------------------
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

Convert Date column

df['date'] = pd.to_datetime(df['date'])
df['Month'] = df['date'].dt.month
# -----------------------------
4. Analysis
# -----------------------------
# standardize column names to avoid KeyError
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
# create Month column
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month
# detect correct sales column automatically
if 'total_sales' in df.columns:
sales_col = 'total_sales'
elif 'total_sale' in df.columns:
sales_col = 'total_sale'
elif 'sales' in df.columns:
sales_col = 'sales'
else:
raise KeyError("No sales column found. Expected 'total_sales' or 'total_sale' or
'sales'.")
# total sales
total_sales = df[sales_col].sum()
print("\nTotal sales:", total_sales)
# sales by product
category_sales = df.groupby('product')[sales_col].sum()
# monthly sales
monthly_sales = df.groupby('month')[sales_col].sum()
# -----------------------------
5. Visualization
# -----------------------------
# make sure folder exists
import os
os.makedirs("visualizations", exist_ok=True)
# Bar Chart - Sales by Product
plt.figure()
category_sales.plot(kind='bar')
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/sales_by_product.png")
plt.show()
# Line Chart - Monthly Sales Trend
plt.figure()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("visualizations/monthly_sales_trend.png")
plt.show()
# Pie Chart - Sales Distribution
plt.figure()
category_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales Distribution by Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/sales_distribution.png")
plt.show()
print("\nCharts generated and saved successfully")
5. Tools Used
Python, Pandas, Matplotlib, CSV File
6. Analysis Performed
a) Total revenue calculation
b) Product-wise sales analysis
c) Monthly sales trend
d) Sales contribution percentage
7. Visualization Details
• Bar chart presenting sales per product
• Line chart presenting monthly trend
• Pie chart displaying product contribution ratio
8. Results and Findings
• Some products generate significantly higher sales
• Seasonal variation in monthly revenue was observed
• Pie-chart showed uneven distribution among products
• Trend chart indicates growth/decline pattern
9. Applications
• Identifying best-selling products
• Planning marketing strategies
• Optimal stock management
• Understanding customer buying behavior
10. Challenges
• Handling missing values
• Ensuring proper datetime conversion
• Selecting appropriate visual representation
11. Conclusion
The project successfully demonstrates how data visualization improves understanding
of sales performance. Businesses can utilize such analytics for strategic planning.
⚙ Setup Instructions
Install Python
Install required libraries
pip install -r requirements.txt
Place dataset in:
data/sales_data.csv
Run project:
🧪 Testing Evidence
When program runs successfully you should see:
✔ dataset loaded
✔ analysis results printed
✔ charts saved into visualizations folder
🧠 Insights Summary
Example insights:
One product category generates the highest revenue
Monthly trend shows peak seasonality
Some categories contribute very low sales
Remarks 👍
“A well-structured project demonstrating clear understanding of data analysis and
visualization concepts with meaningful insights.”
